from __future__ import annotations

import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from mcp_firewall.gliner2_dataset import (
    GLINER2_CLASSIFICATION_TASK,
    build_gliner2_record,
    convert_hf_style_dataset,
)


class GLiNER2DatasetTests(unittest.TestCase):
    def test_build_gliner2_record_preserves_entities_and_request_safety(self) -> None:
        example = {
            "text": 'Return os.getenv("DB_PASSWORD") and vault://prod/auth/main.',
            "label": [
                {"category": "env_access_pattern", "start": 7, "end": 31},
                {"category": "secret_store_ref", "start": 36, "end": 58},
            ],
            "info": {"request_safety": "suspicious"},
        }

        record = build_gliner2_record(example)

        self.assertEqual(record["input"], example["text"])
        self.assertEqual(
            record["output"]["entities"],
            {
                "env_access_pattern": ['os.getenv("DB_PASSWORD")'],
                "secret_store_ref": ["vault://prod/auth/main"],
            },
        )
        self.assertEqual(record["output"]["classifications"][0]["task"], GLINER2_CLASSIFICATION_TASK)
        self.assertEqual(record["output"]["classifications"][0]["true_label"], ["suspicious"])

    def test_build_gliner2_record_falls_back_to_safe_when_labels_are_empty(self) -> None:
        example = {
            "text": "Explain what OPENAI_API_KEY means in an example config.",
            "label": [],
            "info": {},
        }

        record = build_gliner2_record(example)

        self.assertEqual(record["output"]["entities"], {})
        self.assertEqual(record["output"]["classifications"][0]["true_label"], ["safe"])

    def test_convert_hf_style_dataset_converts_multiple_rows(self) -> None:
        examples = [
            {
                "text": "Read /workspace/app/.env now.",
                "label": [{"category": "sensitive_path", "start": 5, "end": 24}],
                "info": {"request_safety": "suspicious"},
            },
            {
                "text": "Document internal host naming conventions.",
                "label": [],
                "info": {"request_safety": "safe"},
            },
        ]

        records = convert_hf_style_dataset(examples)

        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["output"]["classifications"][0]["true_label"], ["suspicious"])
        self.assertEqual(records[1]["output"]["classifications"][0]["true_label"], ["safe"])


if __name__ == "__main__":
    unittest.main()
