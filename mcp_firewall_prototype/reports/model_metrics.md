# Model Metrics

| Model | Precision | Recall | F1-score | ROC-AUC | False Positive Rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rule-based baseline | 1.0000 | 0.2686 | 0.4234 | 0.6343 | 0.0000 |
| Logistic Regression | 0.8136 | 0.8229 | 0.8182 | 0.9489 | 0.1015 |
| Random Forest | 0.9423 | 0.8400 | 0.8882 | 0.9792 | 0.0277 |
| Isolation Forest | 0.4726 | 0.6400 | 0.5437 | 0.6387 | 0.3846 |
| Hybrid Rules + ML | 0.9423 | 0.8400 | 0.8882 | 0.9792 | 0.0277 |

## Confusion Matrices

### Rule-based baseline

`[[325, 0], [128, 47]]`

### Logistic Regression

`[[292, 33], [31, 144]]`

### Random Forest

`[[316, 9], [28, 147]]`

### Isolation Forest

`[[200, 125], [63, 112]]`

### Hybrid Rules + ML

`[[316, 9], [28, 147]]`

## Overfitting Check

| Model | Train F1 | Test F1 | F1 Gap | Train ROC-AUC | Test ROC-AUC | ROC-AUC Gap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Logistic Regression | 0.8323 | 0.8182 | 0.0141 | 0.9531 | 0.9489 | 0.0042 |
| Random Forest | 0.9429 | 0.8882 | 0.0547 | 0.9935 | 0.9792 | 0.0143 |
