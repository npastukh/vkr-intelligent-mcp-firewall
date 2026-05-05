from __future__ import annotations

from mcp_firewall.config import FirewallConfig
from mcp_firewall.decision_engine import DecisionEngine
from mcp_firewall.feature_extractor import FeatureExtractor
from mcp_firewall.logger import JsonlLogger
from mcp_firewall.ml_engine import HeuristicRiskModel
from mcp_firewall.models import AnalysisResult, MCPEvent, SessionState
from mcp_firewall.rule_engine import RuleEngine


class FirewallService:
    def __init__(self, config: FirewallConfig, logger: JsonlLogger | None = None) -> None:
        self._config = config
        self._rule_engine = RuleEngine(config)
        self._feature_extractor = FeatureExtractor(config)
        self._risk_model = HeuristicRiskModel()
        self._decision_engine = DecisionEngine(config)
        self._logger = logger
        self._sessions: dict[str, SessionState] = {}

    def process_event(self, event: MCPEvent) -> AnalysisResult:
        state = self._sessions.setdefault(event.session_id, SessionState(session_id=event.session_id))
        rule_matches = self._rule_engine.evaluate(event, state)
        features = self._feature_extractor.extract(event, state)
        risk_score = self._risk_model.score(features, state)
        result = self._decision_engine.decide(risk_score, rule_matches, features)
        self._update_state(event, state, features)
        if self._logger:
            self._logger.write(event, result)
        return result

    def _update_state(
        self,
        event: MCPEvent,
        state: SessionState,
        features: dict[str, float | int | str | bool],
    ) -> None:
        state.total_calls += 1
        if event.is_error:
            state.failed_calls += 1
        if event.tool_name:
            state.tools_called.append(event.tool_name)
            state.last_tool_name = event.tool_name
        if bool(features["sensitive_path_flag"]) or bool(features["private_ip_flag"]):
            state.sensitive_hits += 1
