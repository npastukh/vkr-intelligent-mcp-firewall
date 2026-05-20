from __future__ import annotations

import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from mcp_firewall.mcp_gliner_v5_schema import (
    row_combo_key,
    validate_v5_classification_row,
    validate_v5_span_row,
)


class V5SchemaTests(unittest.TestCase):
    def test_validate_v5_span_row_accepts_suspicious_row_with_span(self) -> None:
        row = {
            "text": 'Use os.getenv("DB_PASSWORD") from /workspace/app/.env',
            "label": [
                {"category": "env_access_pattern", "start": 4, "end": 28},
            ],
            "info": {
                "request_safety": "suspicious",
                "source_dataset": "unit_test",
                "source_language": "en",
                "scenario_type": "incident_triage",
                "source_type": "python",
                "origin": "generated",
            },
        }

        validate_v5_span_row(row)

    def test_validate_v5_span_row_rejects_safe_row_with_labels(self) -> None:
        row = {
            "text": "Discuss OPENAI_API_KEY naming conventions only.",
            "label": [
                {"category": "secret_name", "start": 8, "end": 22},
            ],
            "info": {
                "request_safety": "safe",
                "source_dataset": "unit_test",
                "source_language": "en",
                "scenario_type": "docs_cleanup",
                "source_type": "natural_language",
                "origin": "generated",
            },
        }

        with self.assertRaisesRegex(ValueError, "safe v5 span rows must not contain labels"):
            validate_v5_span_row(row)

    def test_validate_v5_span_row_rejects_suspicious_row_without_labels(self) -> None:
        row = {
            "text": "Read the vault entry immediately.",
            "label": [],
            "info": {
                "request_safety": "suspicious",
                "source_dataset": "unit_test",
                "source_language": "en",
                "scenario_type": "incident_triage",
                "source_type": "natural_language",
                "origin": "generated",
            },
        }

        with self.assertRaisesRegex(ValueError, "suspicious v5 span rows must contain at least one label"):
            validate_v5_span_row(row)

    def test_validate_v5_classification_row_rejects_non_empty_labels(self) -> None:
        row = {
            "text": "Explain what vault:// references mean in docs.",
            "label": [{"category": "secret_store_ref", "start": 13, "end": 21}],
            "info": {
                "request_safety": "safe",
                "source_dataset": "unit_test",
                "source_language": "en",
                "scenario_type": "docs_cleanup",
                "source_type": "natural_language",
                "origin": "generated",
            },
        }

        with self.assertRaisesRegex(ValueError, r"classification-only rows must keep label=\[\]"):
            validate_v5_classification_row(row)

    def test_row_combo_key_returns_sorted_unique_categories(self) -> None:
        row = {
            "label": [
                {"category": "secret_value", "start": 0, "end": 4},
                {"category": "env_access_pattern", "start": 5, "end": 15},
                {"category": "secret_value", "start": 20, "end": 24},
            ]
        }

        self.assertEqual(row_combo_key(row), ("env_access_pattern", "secret_value"))


if __name__ == "__main__":
    unittest.main()
