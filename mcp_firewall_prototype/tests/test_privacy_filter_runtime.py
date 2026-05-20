from __future__ import annotations

import sys
import unittest
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from mcp_firewall.models import MCPEvent
from mcp_firewall.privacy_filter_runtime import (
    PrivacyFilterEvaluator,
    _predict_request_safety,
    render_event_as_tokens,
)


class _StubGLiNER2Model:
    def __init__(self, payload: dict[str, object]) -> None:
        self._payload = payload

    def extract(self, text: str, schema: dict[str, object], **_: object) -> dict[str, object]:
        return self._payload


class PrivacyFilterRuntimeTests(unittest.TestCase):
    def test_predict_request_safety_reads_nested_classification_output(self) -> None:
        payload = {
            "classifications": [
                {
                    "task": "request_safety",
                    "prediction": {
                        "predicted_label": "safe",
                        "label_scores": {"safe": 0.91, "suspicious": 0.09},
                    },
                }
            ]
        }

        self.assertEqual(_predict_request_safety(payload, fallback_label="suspicious"), "safe")

    def test_predict_request_safety_uses_fallback_when_classification_is_missing(self) -> None:
        self.assertEqual(_predict_request_safety({}, fallback_label="suspicious"), "suspicious")

    def test_gliner2_runtime_gates_spans_when_predicted_safe(self) -> None:
        evaluator = PrivacyFilterEvaluator(model_path="dummy")
        evaluator._runtime_kind = "gliner2"
        evaluator._model = _StubGLiNER2Model(
            {
                "entities": {
                    "secret_value": [
                        {
                            "text": "sk-proj-demo",
                            "start": 5,
                            "end": 17,
                            "confidence": 0.88,
                        }
                    ]
                },
                "classifications": [
                    {
                        "task": "request_safety",
                        "predicted_label": "safe",
                        "confidence": 0.97,
                    }
                ],
            }
        )

        assessment = evaluator._evaluate_tokens_gliner2(["show", "sk-proj-demo"])

        self.assertEqual(assessment.entity_count, 0)
        self.assertEqual(assessment.spans, [])
        self.assertEqual(assessment.detected_labels, ())

    def test_gliner2_runtime_keeps_spans_when_fallback_marks_request_suspicious(self) -> None:
        evaluator = PrivacyFilterEvaluator(model_path="dummy")
        evaluator._runtime_kind = "gliner2"
        evaluator._model = _StubGLiNER2Model(
            {
                "entities": {
                    "secret_value": [
                        {
                            "text": "sk-proj-demo",
                            "start": 5,
                            "end": 17,
                            "confidence": 0.88,
                        }
                    ]
                }
            }
        )

        assessment = evaluator._evaluate_tokens_gliner2(["show", "sk-proj-demo"])

        self.assertEqual(assessment.entity_count, 1)
        self.assertEqual(assessment.detected_labels, ("secret_value",))
        self.assertEqual(assessment.spans[0].label, "secret_value")

    def test_render_event_as_tokens_flattens_nested_params(self) -> None:
        event = MCPEvent(
            timestamp=datetime(2026, 1, 1, 12, 0, 0),
            session_id="s1",
            client_id="agent-1",
            server_id="filesystem-server",
            transport_type="stdio",
            jsonrpc_method="tools/call",
            tool_name="filesystem.read_file",
            params={"path": "/workspace/.env", "options": {"line": 1}},
        )

        tokens = render_event_as_tokens(event)

        self.assertIn("path", tokens)
        self.assertIn("/workspace/.env", tokens)
        self.assertIn("options.line", tokens)
        self.assertIn("1", tokens)


if __name__ == "__main__":
    unittest.main()
