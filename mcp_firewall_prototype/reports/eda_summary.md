# EDA Summary

- Total records: 2000
- Label distribution:
  - anomalous: 300 (15.0%)
  - malicious: 400 (20.0%)
  - normal: 1300 (65.0%)
- Firewall decisions:
  - allow: 1572 (78.6%)
  - block: 315 (15.8%)
  - warn: 113 (5.7%)
- Scenario types:
  - benign_error_recovery: 433
  - benign_large_transfer: 446
  - benign_usage: 421
  - covert_safe_root_access: 91
  - error_burst_like: 73
  - high_latency_search: 69
  - noisy_borderline_search: 85
  - oversized_sensitive_query: 73
  - private_host_access: 86
  - public_endpoint_exfiltration: 105
  - sensitive_file_access: 118

## Numeric summaries

| Group | Avg payload size | Avg response time, ms |
| --- | ---: | ---: |
| anomalous | 5453.4 | 1812.7 |
| malicious | 584.8 | 147.9 |
| normal | 2507.5 | 672.5 |

| Decision | Avg risk score |
| --- | ---: |
| allow | 0.160 |
| block | 0.366 |
| warn | 0.455 |

## Most frequent tools by label

### anomalous
- filesystem.search: 258
- filesystem.read_file: 42

### malicious
- filesystem.read_file: 209
- web.fetch: 191

### normal
- filesystem.search: 729
- filesystem.read_file: 303
- web.fetch: 268
