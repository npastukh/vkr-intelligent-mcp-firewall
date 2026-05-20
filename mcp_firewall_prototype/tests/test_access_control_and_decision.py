from __future__ import annotations

import sys
import unittest
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from mcp_firewall.access_control import AccessControlEngine
from mcp_firewall.config import FirewallConfig
from mcp_firewall.decision_engine import DecisionEngine
from mcp_firewall.models import MCPEvent, RuleMatch


class AccessControlAndDecisionTests(unittest.TestCase):
    def test_access_control_flags_unknown_client_and_server_mismatch(self) -> None:
        config = FirewallConfig()
        event = MCPEvent(
            timestamp=datetime(2026, 1, 1, 12, 0, 0),
            session_id="s1",
            client_id="unknown-agent",
            server_id="wrong-server",
            transport_type="stdio",
            jsonrpc_method="tools/call",
            tool_name="filesystem.read_file",
        )

        matches = AccessControlEngine(config).evaluate(event)
        names = {match.name for match in matches}

        self.assertEqual(names, {"unknown_client", "tool_server_mismatch"})

    def test_access_control_flags_disallowed_transport(self) -> None:
        config = FirewallConfig()
        event = MCPEvent(
            timestamp=datetime(2026, 1, 1, 12, 0, 0),
            session_id="s1",
            client_id="agent-1",
            server_id="filesystem-server",
            transport_type="websocket",
            jsonrpc_method="tools/call",
            tool_name="filesystem.read_file",
        )

        matches = AccessControlEngine(config).evaluate(event)

        self.assertEqual([match.name for match in matches], ["disallowed_transport"])

    def test_decision_engine_prioritizes_block_rules(self) -> None:
        result = DecisionEngine(FirewallConfig()).decide(
            risk_score=0.10,
            rule_matches=[RuleMatch(name="blocked", severity="block", reason="hard policy stop")],
            features={},
        )

        self.assertEqual(result.decision, "block")
        self.assertEqual(result.rationale, "hard policy stop")

    def test_decision_engine_warns_on_warn_threshold_without_rules(self) -> None:
        result = DecisionEngine(FirewallConfig()).decide(
            risk_score=0.50,
            rule_matches=[],
            features={},
        )

        self.assertEqual(result.decision, "warn")
        self.assertEqual(result.rationale, "ML risk score exceeded warn threshold.")


if __name__ == "__main__":
    unittest.main()
