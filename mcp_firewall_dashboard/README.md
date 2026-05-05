# MCP Firewall Dashboard

Локальный интерактивный дашборд для визуализации экспериментального стенда, синтетического датасета и результатов работы интеллектуального защитника `MCP`-серверов.

Дашборд показывает:
- структуру датасета;
- распределение решений `allow / warn / block`;
- сценарии генерации событий;
- сравнительные метрики моделей;
- benchmark производительности;
- интерактивный scatter по `payload_size` и `response_time_ms`;
- таблицу событий и карточку их детализации.

## Что отражает сайт

Интерфейс предназначен для демонстрации:
- архитектуры лабораторного стенда;
- итоговой гибридной схемы `Rules + Random Forest`;
- связи между сценариями, классами и решениями защитника;
- результатов экспериментальной оценки.

## Откуда берутся данные

Дашборд читает:

- `mcp_firewall_dashboard/data/dashboard.json`

Этот файл собирается из:
- `mcp_firewall_prototype/data/synthetic_mcp_events.csv`
- `mcp_firewall_prototype/reports/model_metrics.json`
- `mcp_firewall_prototype/reports/shap_feature_importance.json`
- `mcp_firewall_prototype/reports/performance_benchmark.json`

## Как обновить данные

Из каталога `mcp_firewall_prototype`:

```bash
PYTHONPATH=src python3 -m mcp_firewall.export_dashboard_data
```

Если нужно полностью обновить артефакты перед демонстрацией:

```bash
cd /Users/natalia/Documents/New\ project/mcp_firewall_prototype
PYTHONPATH=src python3 -m mcp_firewall.generate_dataset --records 2000
PYTHONPATH=src python3 -m mcp_firewall.eda
PYTHONPATH=src python3 -m mcp_firewall.train_models
PYTHONPATH=src python3 -m mcp_firewall.benchmark_performance
PYTHONPATH=src python3 -m mcp_firewall.export_dashboard_data
```

## Как запустить сайт

```bash
cd /Users/natalia/Documents/New\ project/mcp_firewall_dashboard
python3 -m http.server 8081
```

После этого открыть:

- `http://localhost:8081`

## Структура

- `index.html` — основная страница
- `assets/styles.css` — оформление
- `assets/app.js` — логика интерфейса
- `data/dashboard.json` — данные для визуализации
