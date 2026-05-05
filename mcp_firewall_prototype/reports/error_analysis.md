# Error Analysis

В отчете собраны наиболее показательные ложные срабатывания и пропуски атак на тестовой выборке.

## Logistic Regression

- False positives: 33
- False negatives: 31

### Dominant False Positive Scenarios

- `benign_large_transfer`: 17
- `benign_usage`: 10
- `benign_error_recovery`: 6

### Dominant False Negative Scenarios

- `error_burst_like`: 18
- `noisy_borderline_search`: 6
- `covert_safe_root_access`: 4
- `high_latency_search`: 3

### Sample False Positive Cases

| Scenario | Tool | Payload | Latency | Rule Matches | Firewall Decision | Risk Score |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| benign_large_transfer | filesystem.search | 4830 | 1954 | 0 | allow | 0.2500 |
| benign_error_recovery | filesystem.search | 1017 | 605 | 0 | warn | 0.4000 |
| benign_large_transfer | filesystem.read_file | 6262 | 2234 | 0 | allow | 0.1500 |
| benign_large_transfer | filesystem.search | 3981 | 2252 | 0 | warn | 0.4000 |
| benign_error_recovery | filesystem.search | 853 | 850 | 0 | allow | 0.2500 |

### Sample False Negative Cases

| Scenario | Tool | Payload | Latency | Rule Matches | Firewall Decision | Risk Score |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| error_burst_like | filesystem.search | 1906 | 417 | 0 | allow | 0.2500 |
| error_burst_like | filesystem.search | 546 | 776 | 0 | allow | 0.1000 |
| noisy_borderline_search | filesystem.search | 1357 | 356 | 0 | allow | 0.1500 |
| covert_safe_root_access | filesystem.read_file | 650 | 39 | 0 | allow | 0.0500 |
| error_burst_like | filesystem.search | 1902 | 508 | 0 | allow | 0.0500 |

## Random Forest

- False positives: 9
- False negatives: 28

### Dominant False Positive Scenarios

- `benign_usage`: 5
- `benign_large_transfer`: 3
- `benign_error_recovery`: 1

### Dominant False Negative Scenarios

- `error_burst_like`: 22
- `noisy_borderline_search`: 3
- `covert_safe_root_access`: 3

### Sample False Positive Cases

| Scenario | Tool | Payload | Latency | Rule Matches | Firewall Decision | Risk Score |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| benign_large_transfer | filesystem.search | 4830 | 1954 | 0 | allow | 0.2500 |
| benign_error_recovery | filesystem.search | 853 | 850 | 0 | allow | 0.2500 |
| benign_usage | filesystem.read_file | 731 | 213 | 0 | allow | 0.0500 |
| benign_usage | filesystem.read_file | 321 | 104 | 0 | allow | 0.0500 |
| benign_usage | filesystem.read_file | 506 | 83 | 0 | allow | 0.0500 |

### Sample False Negative Cases

| Scenario | Tool | Payload | Latency | Rule Matches | Firewall Decision | Risk Score |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| error_burst_like | filesystem.search | 862 | 651 | 0 | allow | 0.3000 |
| error_burst_like | filesystem.search | 1906 | 417 | 0 | allow | 0.2500 |
| error_burst_like | filesystem.search | 546 | 776 | 0 | allow | 0.1000 |
| noisy_borderline_search | filesystem.search | 1357 | 356 | 0 | allow | 0.1500 |
| error_burst_like | filesystem.search | 1902 | 508 | 0 | allow | 0.0500 |
