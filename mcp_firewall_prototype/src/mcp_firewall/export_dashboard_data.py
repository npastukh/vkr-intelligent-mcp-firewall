from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader)


def to_int(value: str) -> int:
    return int(value) if value else 0


def to_float(value: str) -> float:
    return float(value) if value else 0.0


def load_optional_json(path: Path) -> object:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_model_metrics(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    normalized: list[dict[str, object]] = []
    for row in rows:
        item = dict(row)
        if item.get("model") == "Hybrid Rules + ML":
            item["model"] = "Hybrid Rules + Random Forest"
        normalized.append(item)
    return normalized


def normalize_feature_importance(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    normalized: list[dict[str, object]] = []
    for row in rows:
        item = dict(row)
        if "mean_abs_shap" in item:
            item["importance"] = item.pop("mean_abs_shap")
            item["source"] = "shap"
        else:
            item["source"] = "feature_importance"
        normalized.append(item)
    normalized.sort(key=lambda item: float(item.get("importance", 0.0)), reverse=True)
    return normalized


def normalize_performance(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    normalized: list[dict[str, object]] = []
    for row in rows:
        item = dict(row)
        if item.get("configuration") == "Rules + ML":
            item["configuration"] = "Rules + Random Forest"
        normalized.append(item)
    return normalized


def load_evaluation_payload(project_root: Path) -> dict[str, object]:
    reports_dir = project_root / "reports"
    shap_path = reports_dir / "shap_feature_importance.json"
    feature_path = shap_path if shap_path.exists() else reports_dir / "feature_importance.json"
    return {
        "model_metrics": normalize_model_metrics(load_optional_json(reports_dir / "model_metrics.json") or []),
        "feature_importance": normalize_feature_importance(load_optional_json(feature_path) or []),
        "performance": normalize_performance(load_optional_json(reports_dir / "performance_benchmark.json") or []),
    }


def build_dashboard_payload(rows: list[dict[str, str]], evaluation: dict[str, object] | None = None) -> dict[str, object]:
    total_records = len(rows)
    label_counts = Counter(row["label"] for row in rows)
    decision_counts = Counter(row["decision"] for row in rows)
    scenario_counts = Counter(row["scenario_type"] for row in rows)
    tool_counts = Counter(row["tool_name"] for row in rows)

    metrics_by_label: dict[str, dict[str, float]] = {}
    metrics_by_decision: dict[str, dict[str, float]] = {}
    scenario_matrix: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    tools_by_label: dict[str, Counter[str]] = defaultdict(Counter)

    payload_by_label: dict[str, list[int]] = defaultdict(list)
    latency_by_label: dict[str, list[int]] = defaultdict(list)
    risk_by_label: dict[str, list[float]] = defaultdict(list)
    risk_by_decision: dict[str, list[float]] = defaultdict(list)

    for row in rows:
        label = row["label"]
        decision = row["decision"]
        scenario = row["scenario_type"]
        tool_name = row["tool_name"] or "<none>"
        payload = to_int(row["payload_size"])
        latency = to_int(row["response_time_ms"])
        risk = to_float(row["risk_score"])

        payload_by_label[label].append(payload)
        latency_by_label[label].append(latency)
        risk_by_label[label].append(risk)
        risk_by_decision[decision].append(risk)
        scenario_matrix[label][scenario] += 1
        tools_by_label[label][tool_name] += 1

    for label in sorted(label_counts):
        metrics_by_label[label] = {
            "count": label_counts[label],
            "share": round(label_counts[label] / total_records, 4) if total_records else 0.0,
            "avg_payload_size": round(mean(payload_by_label[label]), 2),
            "avg_response_time_ms": round(mean(latency_by_label[label]), 2),
            "avg_risk_score": round(mean(risk_by_label[label]), 4),
        }

    for decision in sorted(decision_counts):
        metrics_by_decision[decision] = {
            "count": decision_counts[decision],
            "share": round(decision_counts[decision] / total_records, 4) if total_records else 0.0,
            "avg_risk_score": round(mean(risk_by_decision[decision]), 4),
        }

    event_points = []
    for index, row in enumerate(rows, start=1):
        event_points.append(
            {
                "id": index,
                "timestamp": row["timestamp"],
                "label": row["label"],
                "decision": row["decision"],
                "scenario_type": row["scenario_type"],
                "tool_name": row["tool_name"],
                "transport_type": row["transport_type"],
                "payload_size": to_int(row["payload_size"]),
                "response_time_ms": to_int(row["response_time_ms"]),
                "risk_score": round(to_float(row["risk_score"]), 4),
                "is_error": row["is_error"] == "True",
                "rule_names": row["rule_names"].split(",") if row["rule_names"] else [],
                "rationale": row["rationale"],
                "sensitive_path_flag": row.get("feature_sensitive_path_flag") == "True",
                "private_ip_flag": row.get("feature_private_ip_flag") == "True",
                "sensitive_keyword_flag": row.get("feature_sensitive_keyword_flag") == "True",
            }
        )

    return {
        "meta": {
            "title": "MCP Firewall Interactive Dashboard",
            "total_records": total_records,
            "generated_from": "mcp_firewall_prototype/data/synthetic_mcp_events.csv",
        },
        "summary": {
            "label_counts": dict(sorted(label_counts.items())),
            "decision_counts": dict(sorted(decision_counts.items())),
            "scenario_counts": dict(sorted(scenario_counts.items())),
            "tool_counts": dict(sorted(tool_counts.items())),
            "metrics_by_label": metrics_by_label,
            "metrics_by_decision": metrics_by_decision,
            "scenario_matrix": {
                label: dict(sorted(counts.items()))
                for label, counts in sorted(scenario_matrix.items())
            },
            "top_tools_by_label": {
                label: [{"tool_name": tool, "count": count} for tool, count in counter.most_common(5)]
                for label, counter in sorted(tools_by_label.items())
            },
        },
        "evaluation": evaluation or {
            "model_metrics": [],
            "feature_importance": [],
            "performance": [],
        },
        "events": event_points,
    }


def main() -> None:
    project_root = Path(__file__).resolve().parents[2]
    dataset_path = project_root / "data" / "synthetic_mcp_events.csv"
    dashboard_root = project_root.parent / "mcp_firewall_dashboard"
    output_path = dashboard_root / "data" / "dashboard.json"

    rows = load_rows(dataset_path)
    payload = build_dashboard_payload(rows, load_evaluation_payload(project_root))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Dashboard data written to {output_path}")


if __name__ == "__main__":
    main()
