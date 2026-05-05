from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from mcp_firewall.models import AnalysisResult, MCPEvent


class JsonlLogger:
    def __init__(self, path: str) -> None:
        self._path = Path(path)
        self._path.parent.mkdir(parents=True, exist_ok=True)

    def write(self, event: MCPEvent, result: AnalysisResult) -> None:
        record = {
            "event": {
                **asdict(event),
                "timestamp": event.timestamp.isoformat(),
            },
            "analysis": {
                "risk_score": result.risk_score,
                "decision": result.decision,
                "rationale": result.rationale,
                "rule_matches": [asdict(match) for match in result.rule_matches],
                "features": result.features,
            },
        }
        with self._path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
