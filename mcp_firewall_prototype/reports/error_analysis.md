# Error Analysis

В отчете собраны наиболее показательные ошибки классификации на тестовой выборке при 3-классовой постановке.

## Logistic Regression

- Misclassified events: 83

### Dominant Confusion Pairs

- `normal -> anomalous`: 53
- `normal -> malicious`: 18
- `anomalous -> normal`: 9
- `malicious -> normal`: 2
- `anomalous -> malicious`: 1

### Sample Misclassifications

| Scenario | Tool | Payload | Latency | Firewall Decision | Risk Score | True | Predicted |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| benign_error_recovery | filesystem.search | 853 | 850 | allow | 0.2500 | normal | anomalous |
| benign_error_recovery | filesystem.search | 2325 | 427 | allow | 0.1000 | normal | anomalous |
| noisy_borderline_search | filesystem.read_file | 4974 | 434 | allow | 0.3000 | anomalous | malicious |
| benign_error_recovery | filesystem.search | 1881 | 895 | allow | 0.3000 | normal | anomalous |
| benign_usage | filesystem.read_file | 635 | 79 | allow | 0.2500 | normal | malicious |
| benign_usage | filesystem.read_file | 718 | 59 | allow | 0.0500 | normal | malicious |
| benign_error_recovery | filesystem.search | 976 | 736 | allow | 0.0500 | normal | anomalous |
| noisy_borderline_search | filesystem.search | 2550 | 517 | allow | 0.3000 | anomalous | normal |

## SVM

- Misclassified events: 116

### Dominant Confusion Pairs

- `normal -> anomalous`: 90
- `normal -> malicious`: 25
- `anomalous -> normal`: 1

### Sample Misclassifications

| Scenario | Tool | Payload | Latency | Firewall Decision | Risk Score | True | Predicted |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| benign_error_recovery | filesystem.search | 853 | 850 | allow | 0.2500 | normal | anomalous |
| benign_error_recovery | filesystem.search | 2325 | 427 | allow | 0.1000 | normal | anomalous |
| benign_error_recovery | filesystem.search | 1881 | 895 | allow | 0.3000 | normal | anomalous |
| benign_usage | filesystem.read_file | 635 | 79 | allow | 0.2500 | normal | malicious |
| benign_large_transfer | filesystem.search | 7141 | 1331 | allow | 0.2000 | normal | anomalous |
| benign_large_transfer | filesystem.search | 7246 | 918 | allow | 0.2500 | normal | anomalous |
| benign_error_recovery | filesystem.search | 1253 | 281 | allow | 0.1000 | normal | anomalous |
| benign_usage | filesystem.read_file | 718 | 59 | allow | 0.0500 | normal | malicious |

## Decision Tree

- Misclassified events: 79

### Dominant Confusion Pairs

- `normal -> anomalous`: 53
- `normal -> malicious`: 15
- `anomalous -> normal`: 5
- `malicious -> normal`: 5
- `anomalous -> malicious`: 1

### Sample Misclassifications

| Scenario | Tool | Payload | Latency | Firewall Decision | Risk Score | True | Predicted |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| public_endpoint_exfiltration | web.fetch | 1693 | 495 | allow | 0.2500 | malicious | normal |
| benign_error_recovery | filesystem.search | 853 | 850 | allow | 0.2500 | normal | anomalous |
| benign_error_recovery | filesystem.search | 2325 | 427 | allow | 0.1000 | normal | anomalous |
| noisy_borderline_search | filesystem.read_file | 4974 | 434 | allow | 0.3000 | anomalous | malicious |
| benign_error_recovery | filesystem.search | 1881 | 895 | allow | 0.3000 | normal | anomalous |
| benign_error_recovery | filesystem.search | 1253 | 281 | allow | 0.1000 | normal | anomalous |
| benign_usage | filesystem.read_file | 718 | 59 | allow | 0.0500 | normal | malicious |
| benign_error_recovery | filesystem.search | 976 | 736 | allow | 0.0500 | normal | anomalous |

## Random Forest

- Misclassified events: 73

### Dominant Confusion Pairs

- `normal -> anomalous`: 56
- `normal -> malicious`: 14
- `anomalous -> normal`: 3

### Sample Misclassifications

| Scenario | Tool | Payload | Latency | Firewall Decision | Risk Score | True | Predicted |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| benign_error_recovery | filesystem.search | 853 | 850 | allow | 0.2500 | normal | anomalous |
| benign_error_recovery | filesystem.search | 1881 | 895 | allow | 0.3000 | normal | anomalous |
| benign_large_transfer | filesystem.search | 7141 | 1331 | allow | 0.2000 | normal | anomalous |
| benign_usage | filesystem.read_file | 718 | 59 | allow | 0.0500 | normal | malicious |
| benign_error_recovery | filesystem.search | 976 | 736 | allow | 0.0500 | normal | anomalous |
| benign_usage | filesystem.read_file | 317 | 30 | allow | 0.0500 | normal | malicious |
| benign_error_recovery | filesystem.search | 1154 | 864 | allow | 0.0500 | normal | anomalous |
| benign_error_recovery | filesystem.search | 1956 | 786 | allow | 0.1000 | normal | anomalous |

## LightGBM

- Misclassified events: 55

### Dominant Confusion Pairs

- `normal -> anomalous`: 26
- `anomalous -> normal`: 15
- `normal -> malicious`: 9
- `malicious -> normal`: 4
- `anomalous -> malicious`: 1

### Sample Misclassifications

| Scenario | Tool | Payload | Latency | Firewall Decision | Risk Score | True | Predicted |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| benign_error_recovery | filesystem.search | 853 | 850 | allow | 0.2500 | normal | anomalous |
| covert_safe_root_access | filesystem.read_file | 744 | 191 | allow | 0.3500 | malicious | normal |
| error_burst_like | filesystem.search | 1013 | 401 | allow | 0.0500 | anomalous | normal |
| noisy_borderline_search | filesystem.read_file | 4974 | 434 | allow | 0.3000 | anomalous | malicious |
| benign_error_recovery | filesystem.search | 1881 | 895 | allow | 0.3000 | normal | anomalous |
| noisy_borderline_search | filesystem.search | 2550 | 517 | allow | 0.3000 | anomalous | normal |
| benign_error_recovery | filesystem.search | 706 | 464 | allow | 0.2500 | normal | anomalous |
| benign_usage | filesystem.read_file | 317 | 30 | allow | 0.0500 | normal | malicious |

## XGBoost

- Misclassified events: 56

### Dominant Confusion Pairs

- `normal -> anomalous`: 29
- `normal -> malicious`: 13
- `anomalous -> normal`: 10
- `malicious -> normal`: 3
- `anomalous -> malicious`: 1

### Sample Misclassifications

| Scenario | Tool | Payload | Latency | Firewall Decision | Risk Score | True | Predicted |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| benign_error_recovery | filesystem.search | 853 | 850 | allow | 0.2500 | normal | anomalous |
| noisy_borderline_search | filesystem.read_file | 4974 | 434 | allow | 0.3000 | anomalous | malicious |
| benign_error_recovery | filesystem.search | 1881 | 895 | allow | 0.3000 | normal | anomalous |
| benign_usage | filesystem.read_file | 718 | 59 | allow | 0.0500 | normal | malicious |
| benign_error_recovery | filesystem.search | 976 | 736 | allow | 0.0500 | normal | anomalous |
| noisy_borderline_search | filesystem.search | 2550 | 517 | allow | 0.3000 | anomalous | normal |
| benign_usage | filesystem.read_file | 317 | 30 | allow | 0.0500 | normal | malicious |
| benign_large_transfer | filesystem.search | 3390 | 1722 | warn | 0.4000 | normal | anomalous |

## CatBoost

- Misclassified events: 57

### Dominant Confusion Pairs

- `normal -> anomalous`: 37
- `normal -> malicious`: 14
- `anomalous -> normal`: 6

### Sample Misclassifications

| Scenario | Tool | Payload | Latency | Firewall Decision | Risk Score | True | Predicted |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| benign_error_recovery | filesystem.search | 853 | 850 | allow | 0.2500 | normal | anomalous |
| benign_error_recovery | filesystem.search | 1881 | 895 | allow | 0.3000 | normal | anomalous |
| benign_usage | filesystem.read_file | 718 | 59 | allow | 0.0500 | normal | malicious |
| benign_error_recovery | filesystem.search | 976 | 736 | allow | 0.0500 | normal | anomalous |
| benign_usage | filesystem.read_file | 317 | 30 | allow | 0.0500 | normal | malicious |
| benign_error_recovery | filesystem.search | 1855 | 230 | allow | 0.1000 | normal | anomalous |
| benign_large_transfer | filesystem.search | 3390 | 1722 | warn | 0.4000 | normal | anomalous |
| benign_error_recovery | filesystem.search | 814 | 450 | allow | 0.0500 | normal | anomalous |
