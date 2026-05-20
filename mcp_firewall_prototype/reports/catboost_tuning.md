# CatBoost Hyperparameter Tuning

## Split Protocol

- Type: StratifiedGroupKFold by session_id
- Train groups: 376
- Test groups: 125
- Train rows: 1500
- Test rows: 500
- Search method: GridSearchCV
- CV protocol: StratifiedGroupKFold by session_id
- Selection metric: PR-AUC OVR
- Search strategy: coarse grid + randomized local refinement

## Best Parameters

- Best parameters after coarse search: `{'iterations': 250, 'depth': 8, 'learning_rate': 0.05, 'l2_leaf_reg': 6.0}`
- Best parameters after local refinement: `{'iterations': 237, 'depth': 7, 'learning_rate': 0.03849356442713105, 'l2_leaf_reg': 7.329770563201687, 'random_strength': 0.5454749016213019, 'bagging_temperature': 0.041168988591604894}`

## Test Metrics

| Model | Balanced Accuracy | Macro Precision | Macro Recall | PR-AUC OVR | ROC-AUC OVR |
| --- | ---: | ---: | ---: | ---: | ---: |
| CatBoost baseline | 0.9147 | 0.8289 | 0.9147 | 0.9658 | 0.9858 |
| CatBoost tuned | 0.9253 | 0.8250 | 0.9253 | 0.9655 | 0.9862 |
| Hybrid Rules + CatBoost tuned | 0.9253 | 0.8250 | 0.9253 | 0.9655 | 0.9862 |

## Top Coarse Grid Configurations

| iterations | depth | learning_rate | l2_leaf_reg | CV PR-AUC OVR |
| ---: | ---: | ---: | ---: | ---: |
| 250 | 8 | 0.05 | 6.0 | 0.9600 |
| 350 | 4 | 0.05 | 6.0 | 0.9598 |
| 350 | 6 | 0.03 | 6.0 | 0.9597 |
| 250 | 6 | 0.05 | 6.0 | 0.9596 |
| 350 | 4 | 0.03 | 3.0 | 0.9595 |
| 350 | 8 | 0.03 | 6.0 | 0.9595 |
| 350 | 6 | 0.03 | 3.0 | 0.9594 |
| 350 | 6 | 0.05 | 6.0 | 0.9594 |
| 500 | 4 | 0.03 | 3.0 | 0.9593 |
| 500 | 4 | 0.03 | 6.0 | 0.9593 |

## Top Local Refinement Configurations

| iterations | depth | learning_rate | l2_leaf_reg | random_strength | bagging_temperature | CV PR-AUC OVR |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 237 | 7 | 0.0385 | 7.3298 | 0.5455 | 0.0412 | 0.9604 |
| 352 | 8 | 0.0540 | 7.4647 | 2.1242 | 0.3120 | 0.9591 |
| 364 | 7 | 0.0684 | 6.0833 | 2.5336 | 0.6531 | 0.9590 |
| 316 | 6 | 0.0677 | 4.0531 | 1.6899 | 1.3606 | 0.9585 |
| 207 | 9 | 0.0473 | 6.0990 | 0.8737 | 0.3668 | 0.9582 |
| 369 | 7 | 0.0393 | 7.8950 | 0.2718 | 1.2237 | 0.9580 |
| 164 | 6 | 0.0539 | 6.9280 | 0.4681 | 0.7491 | 0.9579 |
| 283 | 7 | 0.0527 | 4.8318 | 0.0939 | 1.5107 | 0.9573 |
| 202 | 7 | 0.0396 | 4.9236 | 2.0498 | 0.7708 | 0.9572 |
| 324 | 9 | 0.0456 | 4.6935 | 0.5467 | 1.2200 | 0.9570 |
