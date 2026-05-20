# Model Metrics

## Split Protocol

- Type: StratifiedGroupKFold by session_id
- Groups total: 501
- Train groups: 376
- Test groups: 125
- Train rows: 1500
- Test rows: 500
- Train label distribution: `{'normal': 974, 'malicious': 301, 'anomalous': 225}`
- Test label distribution: `{'normal': 326, 'malicious': 99, 'anomalous': 75}`

| Model | Balanced Accuracy | Macro Precision | Macro Recall | PR-AUC OVR | ROC-AUC OVR |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rule-based baseline | 0.4009 | 0.3775 | 0.4009 | 0.3662 | 0.5485 |
| Logistic Regression | 0.8762 | 0.7819 | 0.8762 | 0.9454 | 0.9752 |
| SVM | 0.8780 | 0.7483 | 0.8780 | 0.8689 | 0.9482 |
| Decision Tree | 0.8870 | 0.7943 | 0.8870 | 0.9107 | 0.9544 |
| Random Forest | 0.9151 | 0.8090 | 0.9151 | 0.9389 | 0.9764 |
| LightGBM | 0.8796 | 0.8459 | 0.8796 | 0.9559 | 0.9818 |
| XGBoost | 0.8981 | 0.8390 | 0.8981 | 0.9603 | 0.9837 |
| CatBoost | 0.9212 | 0.8352 | 0.9212 | 0.9659 | 0.9864 |
| Hybrid Rules + CatBoost | 0.9212 | 0.8352 | 0.9212 | 0.9659 | 0.9864 |

## Confusion Matrices

### Rule-based baseline

`[[290, 0, 36], [75, 0, 0], [68, 0, 31]]`

### Logistic Regression

`[[255, 53, 18], [9, 65, 1], [2, 0, 97]]`

### SVM

`[[211, 90, 25], [1, 74, 0], [0, 0, 99]]`

### Decision Tree

`[[258, 53, 15], [5, 69, 1], [5, 0, 94]]`

### Random Forest

`[[256, 56, 14], [3, 72, 0], [0, 0, 99]]`

### LightGBM

`[[291, 26, 9], [15, 59, 1], [4, 0, 95]]`

### XGBoost

`[[284, 29, 13], [10, 64, 1], [3, 0, 96]]`

### CatBoost

`[[275, 37, 14], [6, 69, 0], [0, 0, 99]]`

### Hybrid Rules + CatBoost

`[[275, 37, 14], [6, 69, 0], [0, 0, 99]]`

## Model Configurations

| Model | Key Parameters |
| --- | --- |
| Logistic Regression | `{'C': 1.0, 'max_iter': 1500}` |
| SVM | `{'C': 2.0, 'kernel': 'rbf', 'max_iter': -1}` |
| Decision Tree | `{'max_depth': 8, 'min_samples_leaf': 3}` |
| Random Forest | `{'n_estimators': 250, 'max_depth': 10, 'min_samples_leaf': 2}` |
| LightGBM | `{'n_estimators': 250, 'max_depth': 5, 'learning_rate': 0.05, 'num_leaves': 31}` |
| XGBoost | `{'n_estimators': 250, 'max_depth': 5, 'learning_rate': 0.05}` |
| CatBoost | `{'learning_rate': 0.05, 'iterations': 250, 'depth': 6}` |

## Overfitting Check

| Model | Train Balanced Accuracy | Test Balanced Accuracy | Gap | Train PR-AUC OVR | Test PR-AUC OVR | Gap | Train ROC-AUC OVR | Test ROC-AUC OVR | Gap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Logistic Regression | 0.8851 | 0.8762 | 0.0089 | 0.9446 | 0.9454 | -0.0008 | 0.9760 | 0.9752 | 0.0008 |
| SVM | 0.8856 | 0.8780 | 0.0076 | 0.8852 | 0.8689 | 0.0163 | 0.9621 | 0.9482 | 0.0139 |
| Decision Tree | 0.9309 | 0.8870 | 0.0439 | 0.9498 | 0.9107 | 0.0391 | 0.9859 | 0.9544 | 0.0314 |
| Random Forest | 0.9343 | 0.9151 | 0.0192 | 0.9880 | 0.9389 | 0.0491 | 0.9962 | 0.9764 | 0.0198 |
| LightGBM | 0.9959 | 0.8796 | 0.1163 | 0.9999 | 0.9559 | 0.0440 | 1.0000 | 0.9818 | 0.0182 |
| XGBoost | 0.9897 | 0.8981 | 0.0917 | 0.9999 | 0.9603 | 0.0395 | 1.0000 | 0.9837 | 0.0163 |
| CatBoost | 0.9527 | 0.9212 | 0.0315 | 0.9857 | 0.9659 | 0.0199 | 0.9945 | 0.9864 | 0.0081 |
