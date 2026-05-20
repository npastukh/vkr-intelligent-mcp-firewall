# GLiNER2 baseline evaluation

- Model: `artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/best`
- Dataset: `data/mcp_suspicious_requests_hf_v5_span_curated/validation.json`
- Primary metric: request-safety gated span F1.

| threshold | request_f1 | request_acc | gated_f1 | gated_precision | gated_recall | raw_f1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.30 | 0.7357 | 0.6483 | 0.3694 | 0.2608 | 0.6327 | 0.3694 |
| 0.50 | 0.7515 | 0.6789 | 0.3972 | 0.2922 | 0.6203 | 0.3972 |
| 0.80 | 0.7698 | 0.7172 | 0.4392 | 0.3466 | 0.5993 | 0.4392 |
| 0.90 | 0.7827 | 0.7400 | 0.4650 | 0.3836 | 0.5902 | 0.4650 |
| 0.95 | 0.7899 | 0.7544 | 0.4881 | 0.4229 | 0.5771 | 0.4881 |
| 0.99 | 0.7912 | 0.7678 | 0.5134 | 0.4922 | 0.5366 | 0.5134 |
| 1.00 | 0.7238 | 0.7156 | 0.4774 | 0.5353 | 0.4307 | 0.4774 |

Best threshold: `0.99` with gated span F1 `0.5134`.

## Request Safety

- Precision: `0.7904`
- Recall: `0.7920`
- F1: `0.7912`
- Accuracy: `0.7678`
- TP: `792`
- FP: `210`
- FN: `208`
- TN: `590`

## Span Metrics

- Gated micro precision: `0.4922`
- Gated micro recall: `0.5366`
- Gated micro F1: `0.5134`
- Raw micro F1: `0.5134`

| label | support | gated_precision | gated_recall | gated_f1 | raw_f1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| env_access_pattern | 290 | 0.7396 | 0.9207 | 0.8203 | 0.8203 |
| private_host | 210 | 0.9934 | 0.7143 | 0.8310 | 0.8310 |
| secret_name | 280 | 0.3756 | 0.5179 | 0.4354 | 0.4354 |
| secret_store_ref | 230 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| secret_value | 250 | 0.4225 | 0.9160 | 0.5783 | 0.5783 |
| sensitive_path | 270 | 0.2500 | 0.1111 | 0.1538 | 0.1538 |
