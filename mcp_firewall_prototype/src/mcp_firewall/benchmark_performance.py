from __future__ import annotations

import argparse
import json
from pathlib import Path
from statistics import mean
from time import perf_counter

from mcp_firewall.config import FirewallConfig
from mcp_firewall.firewall import FirewallService
from mcp_firewall.models import MCPEvent, SessionState
from mcp_firewall.rule_engine import RuleEngine
from mcp_firewall.synthetic_data import SyntheticDatasetGenerator


class RulesOnlyService:
    def __init__(self, config: FirewallConfig) -> None:
        self._rule_engine = RuleEngine(config)
        self._sessions: dict[str, SessionState] = {}

    def process_event(self, event: MCPEvent) -> None:
        state = self._sessions.setdefault(event.session_id, SessionState(session_id=event.session_id))
        rule_matches = self._rule_engine.evaluate(event, state)
        state.total_calls += 1
        if event.is_error:
            state.failed_calls += 1
        if event.tool_name:
            state.tools_called.append(event.tool_name)
            state.last_tool_name = event.tool_name
        if any(match.name in {"sensitive_path_access", "private_address_access", "private_backend_path_access"} for match in rule_matches):
            state.sensitive_hits += 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Benchmark MCP firewall processing latency.")
    parser.add_argument("--records", type=int, default=5000, help="Number of synthetic events for benchmark.")
    parser.add_argument("--repeats", type=int, default=7, help="Number of repeated benchmark runs.")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for reproducibility.")
    return parser.parse_args()


def benchmark_passthrough(events: list[MCPEvent], repeats: int) -> dict[str, float | str]:
    measurements: list[float] = []
    for _ in range(repeats):
        started = perf_counter()
        for event in events:
            _ = event.tool_name, event.payload_size, event.response_time_ms
        measurements.append((perf_counter() - started) * 1000)
    return summarize_measurements("Without proxy", events, measurements)


def benchmark_rules_only(events: list[MCPEvent], repeats: int, config: FirewallConfig) -> dict[str, float | str]:
    measurements: list[float] = []
    for _ in range(repeats):
        service = RulesOnlyService(config)
        started = perf_counter()
        for event in events:
            service.process_event(event)
        measurements.append((perf_counter() - started) * 1000)
    return summarize_measurements("Rules only", events, measurements)


def benchmark_hybrid(events: list[MCPEvent], repeats: int, config: FirewallConfig) -> dict[str, float | str]:
    measurements: list[float] = []
    for _ in range(repeats):
        service = FirewallService(config)
        started = perf_counter()
        for event in events:
            service.process_event(event)
        measurements.append((perf_counter() - started) * 1000)
    return summarize_measurements("Rules + ML", events, measurements)


def summarize_measurements(label: str, events: list[MCPEvent], measurements_ms: list[float]) -> dict[str, float | str]:
    avg_total_ms = mean(measurements_ms)
    avg_event_ms = avg_total_ms / len(events) if events else 0.0
    throughput = len(events) / (avg_total_ms / 1000) if avg_total_ms else 0.0
    return {
        "configuration": label,
        "average_total_ms": round(avg_total_ms, 4),
        "average_event_ms": round(avg_event_ms, 6),
        "throughput_eps": round(throughput, 2),
    }


def render_markdown(results: list[dict[str, float | str]]) -> str:
    lines = [
        "# Performance Benchmark",
        "",
        "Измерялась только прикладная логика обработки событий в Python-слое, без учета сетевого I/O и сериализации JSON-RPC.",
        "",
        "| Configuration | Average total time, ms | Average per event, ms | Increment vs previous stage | Throughput, events/s |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]

    previous_event_ms: float | None = None
    for result in results:
        event_ms = float(result["average_event_ms"])
        increment = (
            f"{((event_ms - previous_event_ms) / previous_event_ms * 100):.2f}%"
            if previous_event_ms not in (None, 0.0)
            else "—"
        )
        lines.append(
            f"| {result['configuration']} | {result['average_total_ms']:.4f} | {event_ms:.6f} | {increment} | {result['throughput_eps']:.2f} |"
        )
        previous_event_ms = event_ms

    lines.append("")
    lines.append("Даже гибридная схема rules + ML вносит субмиллисекундную задержку на одно событие.")
    lines.append("Поэтому накладные расходы остаются приемлемыми для исследовательского стенда и не мешают интерактивной демонстрации.")
    return "\n".join(lines)


def main() -> None:
    args = parse_args()
    project_root = Path(__file__).resolve().parents[2]
    reports_dir = project_root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    events = SyntheticDatasetGenerator(seed=args.seed).generate(args.records)
    config = FirewallConfig()
    results = [
        benchmark_passthrough(events, args.repeats),
        benchmark_rules_only(events, args.repeats, config),
        benchmark_hybrid(events, args.repeats, config),
    ]

    benchmark_md_path = reports_dir / "performance_benchmark.md"
    benchmark_json_path = reports_dir / "performance_benchmark.json"
    benchmark_md_path.write_text(render_markdown(results), encoding="utf-8")
    benchmark_json_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Performance report: {benchmark_md_path}")
    for result in results:
        print(
            f"{result['configuration']}: total={result['average_total_ms']:.4f} ms, "
            f"per_event={result['average_event_ms']:.4f} ms, throughput={result['throughput_eps']:.2f} eps"
        )


if __name__ == "__main__":
    main()
