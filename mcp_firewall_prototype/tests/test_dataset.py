from __future__ import annotations

import unittest

from mcp_firewall.generate_dataset import build_dataset


class DatasetGenerationTests(unittest.TestCase):
    def test_build_dataset_returns_requested_number_of_rows(self) -> None:
        rows = build_dataset(records=20, seed=7)

        self.assertEqual(len(rows), 20)
        self.assertIn("label", rows[0])
        self.assertIn("decision", rows[0])
        self.assertIn("feature_payload_size", rows[0])


if __name__ == "__main__":
    unittest.main()
