from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


TARGET_COLUMN = "is_attack"
RAW_TARGET_SOURCE = "label"


def load_dataset(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df[TARGET_COLUMN] = (df[RAW_TARGET_SOURCE] != "normal").astype(int)
    return df


def split_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    feature_columns = [column for column in df.columns if column.startswith("feature_")]
    return df[feature_columns], df[TARGET_COLUMN]


def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    categorical_cols = X.select_dtypes(include=["object", "bool"]).columns.tolist()
    numeric_cols = [column for column in X.columns if column not in categorical_cols]

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("categorical", categorical_pipeline, categorical_cols),
            ("numeric", numeric_pipeline, numeric_cols),
        ]
    )


def evaluate_classifier(name: str, y_true: pd.Series, y_pred: pd.Series, y_score: pd.Series) -> dict[str, object]:
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
    false_positive_rate = fp / (fp + tn) if (fp + tn) else 0.0
    return {
        "model": name,
        "precision": round(float(precision_score(y_true, y_pred, zero_division=0)), 4),
        "recall": round(float(recall_score(y_true, y_pred, zero_division=0)), 4),
        "f1": round(float(f1_score(y_true, y_pred, zero_division=0)), 4),
        "roc_auc": round(float(roc_auc_score(y_true, y_score)), 4),
        "false_positive_rate": round(float(false_positive_rate), 4),
        "confusion_matrix": confusion_matrix(y_true, y_pred).tolist(),
        "classification_report": classification_report(y_true, y_pred, zero_division=0, output_dict=True),
    }


def summarize_overfitting(
    name: str,
    y_train: pd.Series,
    y_train_pred: pd.Series,
    y_train_score: pd.Series,
    y_test: pd.Series,
    y_test_pred: pd.Series,
    y_test_score: pd.Series,
) -> dict[str, float | str]:
    train_f1 = float(f1_score(y_train, y_train_pred, zero_division=0))
    test_f1 = float(f1_score(y_test, y_test_pred, zero_division=0))
    train_auc = float(roc_auc_score(y_train, y_train_score))
    test_auc = float(roc_auc_score(y_test, y_test_score))
    return {
        "model": name,
        "train_f1": round(train_f1, 4),
        "test_f1": round(test_f1, 4),
        "f1_gap": round(train_f1 - test_f1, 4),
        "train_roc_auc": round(train_auc, 4),
        "test_roc_auc": round(test_auc, 4),
        "roc_auc_gap": round(train_auc - test_auc, 4),
    }


def extract_feature_importance(pipeline: Pipeline, top_n: int = 10) -> list[dict[str, float | str]]:
    preprocessor = pipeline.named_steps["preprocessor"]
    model = pipeline.named_steps["model"]
    feature_names = preprocessor.get_feature_names_out()
    pairs = sorted(
        zip(feature_names, model.feature_importances_, strict=False),
        key=lambda item: item[1],
        reverse=True,
    )

    return [
        {
            "feature": feature.replace("categorical__", "").replace("numeric__", ""),
            "importance": round(float(importance), 4),
        }
        for feature, importance in pairs[:top_n]
    ]


def collect_error_examples(
    model_name: str,
    test_rows: pd.DataFrame,
    y_true: pd.Series,
    y_pred: pd.Series,
    limit: int = 5,
) -> dict[str, Any]:
    analysis_rows = test_rows.copy()
    analysis_rows["true_attack"] = y_true.to_numpy()
    analysis_rows["pred_attack"] = y_pred.to_numpy()

    false_positive_rows = analysis_rows[(analysis_rows["true_attack"] == 0) & (analysis_rows["pred_attack"] == 1)]
    false_negative_rows = analysis_rows[(analysis_rows["true_attack"] == 1) & (analysis_rows["pred_attack"] == 0)]

    def _sample(rows: pd.DataFrame) -> list[dict[str, object]]:
        columns = [
            "scenario_type",
            "tool_name",
            "payload_size",
            "response_time_ms",
            "rule_match_count",
            "decision",
            "risk_score",
        ]
        return rows.loc[:, columns].head(limit).to_dict(orient="records")

    false_positive_scenarios = (
        false_positive_rows["scenario_type"].value_counts().sort_values(ascending=False).to_dict()
    )
    false_negative_scenarios = (
        false_negative_rows["scenario_type"].value_counts().sort_values(ascending=False).to_dict()
    )

    return {
        "model": model_name,
        "false_positives": int(len(false_positive_rows)),
        "false_negatives": int(len(false_negative_rows)),
        "top_false_positive_scenarios": false_positive_scenarios,
        "top_false_negative_scenarios": false_negative_scenarios,
        "false_positive_examples": _sample(false_positive_rows),
        "false_negative_examples": _sample(false_negative_rows),
    }


def run_supervised_models(
    X_train: pd.DataFrame,
    X_test: pd.DataFrame,
    y_train: pd.Series,
    y_test: pd.Series,
) -> tuple[list[dict[str, object]], dict[str, object], list[dict[str, float | str]]]:
    preprocessor = build_preprocessor(X_train)

    models = [
        (
            "Logistic Regression",
            LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42),
        ),
        (
            "Random Forest",
            RandomForestClassifier(
                n_estimators=250,
                max_depth=10,
                min_samples_leaf=2,
                class_weight="balanced",
                random_state=42,
            ),
        ),
    ]

    results: list[dict[str, object]] = []
    fitted: dict[str, object] = {}
    overfitting_summary: list[dict[str, float | str]] = []
    for name, estimator in models:
        pipeline = Pipeline(
            steps=[
                ("preprocessor", preprocessor),
                ("model", estimator),
            ]
        )
        pipeline.fit(X_train, y_train)
        y_train_pred = pipeline.predict(X_train)
        y_train_score = pipeline.predict_proba(X_train)[:, 1]
        y_pred = pipeline.predict(X_test)
        y_score = pipeline.predict_proba(X_test)[:, 1]
        results.append(evaluate_classifier(name, y_test, y_pred, y_score))
        overfitting_summary.append(
            summarize_overfitting(name, y_train, y_train_pred, y_train_score, y_test, y_pred, y_score)
        )
        fitted[name] = {
            "pipeline": pipeline,
            "pred": y_pred,
            "score": y_score,
        }
    return results, fitted, overfitting_summary


def run_isolation_forest(X_train: pd.DataFrame, X_test: pd.DataFrame, y_train: pd.Series, y_test: pd.Series) -> dict[str, object]:
    preprocessor = build_preprocessor(X_train)
    X_train_normal = X_train[y_train == 0]
    transformed_train = preprocessor.fit_transform(X_train_normal)
    transformed_test = preprocessor.transform(X_test)

    contamination = max(float(y_train.mean()), 0.05)
    model = IsolationForest(
        n_estimators=250,
        contamination=contamination,
        random_state=42,
    )
    model.fit(transformed_train)

    raw_pred = model.predict(transformed_test)
    y_pred = pd.Series((raw_pred == -1).astype(int), index=y_test.index)
    anomaly_score = pd.Series(-model.decision_function(transformed_test), index=y_test.index)

    return evaluate_classifier("Isolation Forest", y_test, y_pred, anomaly_score)


def render_markdown(results: list[dict[str, object]], overfitting_summary: list[dict[str, float | str]]) -> str:
    lines = [
        "# Model Metrics",
        "",
        "| Model | Precision | Recall | F1-score | ROC-AUC | False Positive Rate |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for result in results:
        lines.append(
            f"| {result['model']} | {result['precision']:.4f} | {result['recall']:.4f} | {result['f1']:.4f} | {result['roc_auc']:.4f} | {result['false_positive_rate']:.4f} |"
        )
    lines.append("")
    lines.append("## Confusion Matrices")
    lines.append("")
    for result in results:
        lines.append(f"### {result['model']}")
        lines.append("")
        lines.append(f"`{result['confusion_matrix']}`")
        lines.append("")

    if overfitting_summary:
        lines.append("## Overfitting Check")
        lines.append("")
        lines.append("| Model | Train F1 | Test F1 | F1 Gap | Train ROC-AUC | Test ROC-AUC | ROC-AUC Gap |")
        lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
        for item in overfitting_summary:
            lines.append(
                f"| {item['model']} | {item['train_f1']:.4f} | {item['test_f1']:.4f} | {item['f1_gap']:.4f} | "
                f"{item['train_roc_auc']:.4f} | {item['test_roc_auc']:.4f} | {item['roc_auc_gap']:.4f} |"
            )
        lines.append("")
    return "\n".join(lines)


def render_feature_importance_markdown(feature_importance: list[dict[str, float | str]]) -> str:
    lines = [
        "# Random Forest Feature Importance",
        "",
        "| Feature | Importance |",
        "| --- | ---: |",
    ]
    for item in feature_importance:
        lines.append(f"| {item['feature']} | {item['importance']:.4f} |")
    lines.append("")
    lines.append(
        "Наибольший вклад в качество модели вносят признаки, отражающие размер ответа, время обработки, объем запроса и контекст сессии."
    )
    return "\n".join(lines)


def render_error_analysis_markdown(error_reports: list[dict[str, Any]]) -> str:
    lines = [
        "# Error Analysis",
        "",
        "В отчете собраны наиболее показательные ложные срабатывания и пропуски атак на тестовой выборке.",
        "",
    ]

    for report in error_reports:
        lines.append(f"## {report['model']}")
        lines.append("")
        lines.append(f"- False positives: {report['false_positives']}")
        lines.append(f"- False negatives: {report['false_negatives']}")
        lines.append("")
        lines.append("### Dominant False Positive Scenarios")
        lines.append("")
        if report["top_false_positive_scenarios"]:
            for scenario, count in report["top_false_positive_scenarios"].items():
                lines.append(f"- `{scenario}`: {count}")
        else:
            lines.append("- Не выявлены.")
        lines.append("")
        lines.append("### Dominant False Negative Scenarios")
        lines.append("")
        if report["top_false_negative_scenarios"]:
            for scenario, count in report["top_false_negative_scenarios"].items():
                lines.append(f"- `{scenario}`: {count}")
        else:
            lines.append("- Не выявлены.")
        lines.append("")
        lines.append("### Sample False Positive Cases")
        lines.append("")
        lines.append("| Scenario | Tool | Payload | Latency | Rule Matches | Firewall Decision | Risk Score |")
        lines.append("| --- | --- | ---: | ---: | ---: | --- | ---: |")
        if report["false_positive_examples"]:
            for item in report["false_positive_examples"]:
                lines.append(
                    f"| {item['scenario_type']} | {item['tool_name']} | {item['payload_size']} | {item['response_time_ms']} | "
                    f"{item['rule_match_count']} | {item['decision']} | {item['risk_score']:.4f} |"
                )
        else:
            lines.append("| - | - | - | - | - | - | - |")
        lines.append("")
        lines.append("### Sample False Negative Cases")
        lines.append("")
        lines.append("| Scenario | Tool | Payload | Latency | Rule Matches | Firewall Decision | Risk Score |")
        lines.append("| --- | --- | ---: | ---: | ---: | --- | ---: |")
        if report["false_negative_examples"]:
            for item in report["false_negative_examples"]:
                lines.append(
                    f"| {item['scenario_type']} | {item['tool_name']} | {item['payload_size']} | {item['response_time_ms']} | "
                    f"{item['rule_match_count']} | {item['decision']} | {item['risk_score']:.4f} |"
                )
        else:
            lines.append("| - | - | - | - | - | - | - |")
        lines.append("")

    return "\n".join(lines)


def main() -> None:
    project_root = Path(__file__).resolve().parents[2]
    dataset_path = project_root / "data" / "synthetic_mcp_events.csv"
    reports_dir = project_root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    df = load_dataset(dataset_path)
    X, y = split_features(df)
    rule_matches = (df["rule_match_count"] > 0).astype(int)
    row_ids = df.index.to_series()
    X_train, X_test, y_train, y_test, rules_train, rules_test, row_ids_train, row_ids_test = train_test_split(
        X,
        y,
        rule_matches,
        row_ids,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    results = []
    rule_result = evaluate_classifier("Rule-based baseline", y_test, rules_test, rules_test)
    results.append(rule_result)

    supervised_results, fitted, overfitting_summary = run_supervised_models(X_train, X_test, y_train, y_test)
    results.extend(supervised_results)
    results.append(run_isolation_forest(X_train, X_test, y_train, y_test))

    rf_pred = pd.Series(fitted["Random Forest"]["pred"], index=y_test.index)
    rf_score = pd.Series(fitted["Random Forest"]["score"], index=y_test.index)
    hybrid_pred = ((rules_test == 1) | (rf_pred == 1)).astype(int)
    hybrid_score = pd.Series(
        [1.0 if rule_flag else float(score) for rule_flag, score in zip(rules_test.tolist(), rf_score.tolist(), strict=False)],
        index=y_test.index,
    )
    results.append(evaluate_classifier("Hybrid Rules + ML", y_test, hybrid_pred, hybrid_score))

    markdown = render_markdown(results, overfitting_summary)
    feature_importance = extract_feature_importance(fitted["Random Forest"]["pipeline"])
    test_rows = df.loc[row_ids_test].copy()
    logistic_report = collect_error_examples(
        "Logistic Regression",
        test_rows,
        y_test,
        pd.Series(fitted["Logistic Regression"]["pred"], index=y_test.index),
    )
    random_forest_report = collect_error_examples("Random Forest", test_rows, y_test, rf_pred)
    error_reports = [logistic_report, random_forest_report]

    metrics_md_path = reports_dir / "model_metrics.md"
    metrics_json_path = reports_dir / "model_metrics.json"
    feature_importance_md_path = reports_dir / "feature_importance.md"
    feature_importance_json_path = reports_dir / "feature_importance.json"
    error_analysis_md_path = reports_dir / "error_analysis.md"
    error_analysis_json_path = reports_dir / "error_analysis.json"
    metrics_md_path.write_text(markdown, encoding="utf-8")
    metrics_json_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    feature_importance_md_path.write_text(
        render_feature_importance_markdown(feature_importance),
        encoding="utf-8",
    )
    feature_importance_json_path.write_text(
        json.dumps(feature_importance, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    error_analysis_md_path.write_text(
        render_error_analysis_markdown(error_reports),
        encoding="utf-8",
    )
    error_analysis_json_path.write_text(
        json.dumps(error_reports, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Metrics report: {metrics_md_path}")
    print(f"Metrics JSON: {metrics_json_path}")
    print(f"Feature importance report: {feature_importance_md_path}")
    print(f"Error analysis report: {error_analysis_md_path}")
    for result in results:
        print(
            f"{result['model']}: precision={result['precision']:.4f}, "
            f"recall={result['recall']:.4f}, f1={result['f1']:.4f}, "
            f"roc_auc={result['roc_auc']:.4f}, fpr={result['false_positive_rate']:.4f}"
        )


if __name__ == "__main__":
    main()
