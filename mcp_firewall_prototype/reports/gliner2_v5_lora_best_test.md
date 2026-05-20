# GLiNER2 baseline evaluation

- Model: `artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/best`
- Dataset: `data/mcp_suspicious_requests_hf_v5_span_curated/test.json`
- Primary metric: request-safety gated span F1.

| threshold | request_f1 | request_acc | gated_f1 | gated_precision | gated_recall | raw_f1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.99 | 0.7898 | 0.7661 | 0.5064 | 0.4853 | 0.5294 | 0.5064 |

Best threshold: `0.99` with gated span F1 `0.5064`.

## Request Safety

- Precision: `0.7886`
- Recall: `0.7910`
- F1: `0.7898`
- Accuracy: `0.7661`
- TP: `791`
- FP: `212`
- FN: `209`
- TN: `588`

## Span Metrics

- Gated micro precision: `0.4853`
- Gated micro recall: `0.5294`
- Gated micro F1: `0.5064`
- Raw micro F1: `0.5064`

| label | support | gated_precision | gated_recall | gated_f1 | raw_f1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| env_access_pattern | 290 | 0.8006 | 0.9276 | 0.8594 | 0.8594 |
| private_host | 210 | 1.0000 | 0.7143 | 0.8333 | 0.8333 |
| secret_name | 280 | 0.3540 | 0.4893 | 0.4108 | 0.4108 |
| secret_store_ref | 230 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| secret_value | 250 | 0.4010 | 0.9240 | 0.5593 | 0.5593 |
| sensitive_path | 270 | 0.2212 | 0.0852 | 0.1230 | 0.1230 |
