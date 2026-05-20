# Random Forest Feature Importance

Random Forest сохраняется в работе как интерпретируемая reference-модель для анализа вклада признаков, даже если лучшая метрика достигается другой моделью.

| Feature | Importance |
| --- | ---: |
| feature_response_time_ms | 0.2267 |
| feature_arg_count | 0.1501 |
| feature_payload_size | 0.1236 |
| feature_tool_name_filesystem.search | 0.1099 |
| feature_response_size | 0.0845 |
| feature_transport_type_streamable_http | 0.0439 |
| feature_tool_name_web.fetch | 0.0405 |
| feature_external_url_flag_True | 0.0385 |
| feature_transport_type_stdio | 0.0369 |
| feature_external_url_flag_False | 0.0341 |

Наибольший вклад в качество модели вносят признаки, отражающие размер ответа, время обработки, объем запроса и контекст сессии.