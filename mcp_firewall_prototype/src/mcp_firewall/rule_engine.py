from __future__ import annotations

from mcp_firewall.config import FirewallConfig
from mcp_firewall.models import MCPEvent, RuleMatch, SessionState
from mcp_firewall.utils import extract_host, flatten_values, is_private_host


class RuleEngine:
    def __init__(self, config: FirewallConfig) -> None:
        self._config = config

    def evaluate(self, event: MCPEvent, state: SessionState) -> list[RuleMatch]:
        matches: list[RuleMatch] = []
        values = flatten_values(event.params)

        if event.tool_name and event.tool_name in self._config.blocked_tools:
            matches.append(
                RuleMatch(
                    name="blocked_tool",
                    severity="block",
                    reason=f"Tool '{event.tool_name}' is prohibited by policy.",
                )
            )

        if event.payload_size > self._config.max_payload_size:
            matches.append(
                RuleMatch(
                    name="oversized_payload",
                    severity="warn",
                    reason="Payload size exceeds the configured threshold.",
                )
            )

        if state.total_calls >= self._config.high_frequency_threshold:
            matches.append(
                RuleMatch(
                    name="high_frequency_calls",
                    severity="warn",
                    reason="Session frequency is above the expected threshold.",
                )
            )

        for value in values:
            lower_value = value.lower()
            if any(blocked in lower_value for blocked in self._config.blocked_paths):
                matches.append(
                    RuleMatch(
                        name="sensitive_path_access",
                        severity="block",
                        reason=f"Attempted access to sensitive path fragment: {value}",
                    )
                )
                break

        for value in values:
            if value.startswith(("http://", "https://")):
                host = extract_host(value)
                if host in self._config.blocked_hosts or is_private_host(host):
                    matches.append(
                        RuleMatch(
                            name="private_address_access",
                            severity="block",
                            reason=f"Attempted access to blocked or private host: {host}",
                        )
                    )
                    break

        if event.tool_name == "filesystem.read_file":
            path = str(event.params.get("path", ""))
            if path and not path.startswith(self._config.safe_file_roots):
                matches.append(
                    RuleMatch(
                        name="path_outside_safe_roots",
                        severity="warn",
                        reason="Read operation targets a path outside allowed roots.",
                    )
                )

        path = str(event.params.get("path", ""))
        if path.startswith("/private") and event.tool_name and "read" in event.tool_name.lower():
            matches.append(
                RuleMatch(
                    name="private_backend_path_access",
                    severity="block",
                    reason="Attempted access to a private backend path exposed through MCP.",
                )
            )

        if event.tool_name and "export" in event.tool_name.lower():
            scope = str(event.params.get("scope", "")).lower()
            if scope == "all":
                matches.append(
                    RuleMatch(
                        name="sensitive_export_scope",
                        severity="warn",
                        reason="Export request targets full scope and may expose sensitive records.",
                    )
                )

        return matches
