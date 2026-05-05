from __future__ import annotations

from mcp_firewall.config import FirewallConfig
from mcp_firewall.models import MCPEvent, SessionState
from mcp_firewall.utils import extract_host, flatten_values, is_private_host


class FeatureExtractor:
    def __init__(self, config: FirewallConfig) -> None:
        self._config = config

    def extract(self, event: MCPEvent, state: SessionState) -> dict[str, float | int | str | bool]:
        values = flatten_values(event.params)
        joined = " ".join(values).lower()
        path_values = [value for value in values if "/" in value]
        url_values = [value for value in values if value.startswith(("http://", "https://"))]

        private_url_flag = any(is_private_host(extract_host(url)) for url in url_values)
        sensitive_path_flag = any(self._looks_sensitive_path(path) for path in path_values)
        sensitive_keyword_flag = any(keyword in joined for keyword in self._config.sensitive_keywords)
        repeated_tool_flag = bool(event.tool_name and event.tool_name == state.last_tool_name)

        return {
            "transport_type": event.transport_type,
            "jsonrpc_method": event.jsonrpc_method,
            "tool_name": event.tool_name or "",
            "arg_count": len(event.params),
            "payload_size": event.payload_size,
            "response_size": event.response_size,
            "response_time_ms": event.response_time_ms,
            "is_error": event.is_error,
            "tools_called_last_session": len(state.tools_called),
            "failed_calls_last_session": state.failed_calls,
            "sensitive_path_flag": sensitive_path_flag,
            "external_url_flag": bool(url_values),
            "private_ip_flag": private_url_flag,
            "sensitive_keyword_flag": sensitive_keyword_flag,
            "repeated_tool_flag": repeated_tool_flag,
        }

    def _looks_sensitive_path(self, path: str) -> bool:
        normalized = path.lower()
        return any(blocked in normalized for blocked in self._config.blocked_paths)
