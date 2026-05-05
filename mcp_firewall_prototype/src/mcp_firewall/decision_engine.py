from __future__ import annotations

from mcp_firewall.config import FirewallConfig
from mcp_firewall.models import AnalysisResult, RuleMatch


class DecisionEngine:
    def __init__(self, config: FirewallConfig) -> None:
        self._config = config

    def decide(
        self,
        risk_score: float,
        rule_matches: list[RuleMatch],
        features: dict[str, float | int | str | bool],
    ) -> AnalysisResult:
        block_reasons = [match for match in rule_matches if match.severity == "block"]
        warn_reasons = [match for match in rule_matches if match.severity == "warn"]

        if block_reasons:
            rationale = "; ".join(match.reason for match in block_reasons)
            return AnalysisResult(
                risk_score=risk_score,
                decision="block",
                rule_matches=rule_matches,
                features=features,
                rationale=rationale,
            )

        if risk_score >= self._config.block_risk_threshold:
            return AnalysisResult(
                risk_score=risk_score,
                decision="block",
                rule_matches=rule_matches,
                features=features,
                rationale="ML risk score exceeded block threshold.",
            )

        if warn_reasons or risk_score >= self._config.warn_risk_threshold:
            reasons = "; ".join(match.reason for match in warn_reasons) or "ML risk score exceeded warn threshold."
            return AnalysisResult(
                risk_score=risk_score,
                decision="warn",
                rule_matches=rule_matches,
                features=features,
                rationale=reasons,
            )

        return AnalysisResult(
            risk_score=risk_score,
            decision="allow",
            rule_matches=rule_matches,
            features=features,
            rationale="No blocking rules matched and risk score is within safe range.",
        )
