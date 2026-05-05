from __future__ import annotations

import unittest
from datetime import UTC, datetime

from mcp_firewall.config import FirewallConfig
from mcp_firewall.feature_extractor import FeatureExtractor
from mcp_firewall.models import MCPEvent, SessionState


class FeatureExtractorTests(unittest.TestCase):
    def test_extracts_private_ip_flag(self) -> None:
        extractor = FeatureExtractor(FirewallConfig())
        event = MCPEvent(
            timestamp=datetime.now(UTC),
            session_id="s1",
            client_id="client",
            server_id="server",
            transport_type="streamable_http",
            jsonrpc_method="tools/call",
            tool_name="web.fetch",
            params={"url": "http://127.0.0.1/admin"},
            payload_size=120,
            response_size=0,
            response_time_ms=50,
        )

        features = extractor.extract(event, SessionState(session_id="s1"))

        self.assertTrue(features["private_ip_flag"])


if __name__ == "__main__":
    unittest.main()
