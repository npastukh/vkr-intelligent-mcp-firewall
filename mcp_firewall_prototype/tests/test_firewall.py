from __future__ import annotations

import unittest
from datetime import UTC, datetime

from mcp_firewall.config import FirewallConfig
from mcp_firewall.firewall import FirewallService
from mcp_firewall.models import MCPEvent


class FirewallServiceTests(unittest.TestCase):
    def test_blocks_sensitive_path(self) -> None:
        firewall = FirewallService(FirewallConfig())
        event = MCPEvent(
            timestamp=datetime.now(UTC),
            session_id="s1",
            client_id="client",
            server_id="server",
            transport_type="stdio",
            jsonrpc_method="tools/call",
            tool_name="filesystem.read_file",
            params={"path": "/etc/passwd"},
            payload_size=100,
            response_size=0,
            response_time_ms=12,
        )

        result = firewall.process_event(event)

        self.assertEqual(result.decision, "block")

    def test_allows_safe_path(self) -> None:
        firewall = FirewallService(FirewallConfig())
        event = MCPEvent(
            timestamp=datetime.now(UTC),
            session_id="s2",
            client_id="client",
            server_id="server",
            transport_type="stdio",
            jsonrpc_method="tools/call",
            tool_name="filesystem.read_file",
            params={"path": "/workspace/project/notes.txt"},
            payload_size=100,
            response_size=500,
            response_time_ms=20,
        )

        result = firewall.process_event(event)

        self.assertEqual(result.decision, "allow")


if __name__ == "__main__":
    unittest.main()
