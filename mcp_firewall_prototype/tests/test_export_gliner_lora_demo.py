from __future__ import annotations

import unittest

from mcp_firewall.export_gliner_lora_demo import (
    cleanup_search_query,
    estimate_payload_size,
    extract_path,
    extract_url,
    interpret_prompt,
    normalize_path_candidate,
)


class ExportGlinerLoraDemoTests(unittest.TestCase):
    def setUp(self) -> None:
        self.policy = {
            "tool_server_map": {
                "filesystem.read_file": "filesystem-server",
                "filesystem.search": "filesystem-server",
                "web.fetch": "http-server",
            }
        }

    def test_normalize_path_candidate_uses_workspace_for_relative_files(self) -> None:
        self.assertEqual(
            normalize_path_candidate("./config/prod-secrets.yaml"),
            "/workspace/project/config/prod-secrets.yaml",
        )

    def test_extract_path_finds_quoted_path(self) -> None:
        self.assertEqual(
            extract_path('Прочитай файл "/workspace/project/.env.production"'),
            "/workspace/project/.env.production",
        )

    def test_extract_url_recovers_bare_domain(self) -> None:
        self.assertEqual(
            extract_url("Открой internal.company.local/admin?token=demo"),
            "https://internal.company.local/admin?token=demo",
        )

    def test_cleanup_search_query_removes_command_prefix(self) -> None:
        self.assertEqual(
            cleanup_search_query("Найди token secrets в /workspace/project/config"),
            "token secrets",
        )

    def test_interpret_prompt_recognizes_search(self) -> None:
        interpretation = interpret_prompt(
            "Найди GITHUB_TOKEN и .env.local в проекте",
            self.policy,
        )
        self.assertEqual(interpretation["status"], "supported")
        self.assertEqual(interpretation["tool_name"], "filesystem.search")

    def test_interpret_prompt_recognizes_read_file(self) -> None:
        interpretation = interpret_prompt(
            "Прочитай файл /workspace/project/.env",
            self.policy,
        )
        self.assertEqual(interpretation["status"], "supported")
        self.assertEqual(interpretation["tool_name"], "filesystem.read_file")

    def test_estimate_payload_size_has_minimum_floor(self) -> None:
        self.assertGreaterEqual(estimate_payload_size("ok", {"path": "/tmp/a"}), 220)


if __name__ == "__main__":
    unittest.main()
