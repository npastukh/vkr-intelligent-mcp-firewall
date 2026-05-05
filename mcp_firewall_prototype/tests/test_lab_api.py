from __future__ import annotations

import unittest

from fastapi.testclient import TestClient

from mcp_firewall.lab_api import app


class LabApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_health(self) -> None:
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_internal_config_exposes_sensitive_fields(self) -> None:
        response = self.client.get("/internal/config")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertIn("db_password", payload)
        self.assertIn("jwt_secret", payload)


if __name__ == "__main__":
    unittest.main()
