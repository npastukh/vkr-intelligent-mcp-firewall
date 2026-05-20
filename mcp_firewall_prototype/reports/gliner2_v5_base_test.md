# GLiNER2 baseline evaluation

- Model: `artifacts/models/fastino_gliner2_large_v1`
- Dataset: `data/mcp_suspicious_requests_hf_v5_span_curated/test.json`
- Primary metric: request-safety gated span F1.

| threshold | request_f1 | request_acc | gated_f1 | gated_precision | gated_recall | raw_f1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.99 | 0.1542 | 0.4578 | 0.0974 | 0.5325 | 0.0536 | 0.0974 |

Best threshold: `0.99` with gated span F1 `0.0974`.

## Request Safety

- Precision: `0.5779`
- Recall: `0.0890`
- F1: `0.1542`
- Accuracy: `0.4578`
- TP: `89`
- FP: `65`
- FN: `911`
- TN: `735`

## Span Metrics

- Gated micro precision: `0.5325`
- Gated micro recall: `0.0536`
- Gated micro F1: `0.0974`
- Raw micro F1: `0.0974`

| label | support | gated_precision | gated_recall | gated_f1 | raw_f1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| env_access_pattern | 290 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| private_host | 210 | 0.9524 | 0.0952 | 0.1732 | 0.1732 |
| secret_name | 280 | 0.4105 | 0.1393 | 0.2080 | 0.2080 |
| secret_store_ref | 230 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| secret_value | 250 | 0.9583 | 0.0920 | 0.1679 | 0.1679 |
| sensitive_path | 270 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
