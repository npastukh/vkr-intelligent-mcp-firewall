# MCP Firewall Interactive Demo

Отдельный демонстрационный сайт для защиты ВКР. В отличие от аналитического dashboard, этот интерфейс показывает только интерактивный контур:

- текстовый запрос пользователя;
- преобразование запроса в `tool call`;
- policy-checks и rule-based проверки;
- response-aware анализ;
- ML-классификацию;
- итоговое решение `allow / warn / block`.

## Откуда берутся данные

Demo использует тот же экспорт, что и аналитический dashboard:

- `mcp_firewall_demo/data/dashboard.json`

Файл собирается автоматически из:

- `mcp_firewall_prototype/data/synthetic_mcp_events.csv`
- `mcp_firewall_prototype/reports/model_metrics.json`
- `mcp_firewall_prototype/reports/model_metrics.md`
- `mcp_firewall_prototype/reports/shap_feature_importance.json`
- `mcp_firewall_prototype/reports/performance_benchmark.json`

## Как обновить данные

Из каталога `mcp_firewall_prototype`:

```bash
python3 -m mcp_firewall.export_dashboard_data
```

Экспорт обновит и аналитический dashboard, и demo-сайт.

## Как запустить demo-сайт

```bash
cd /Users/natalia/Documents/New\ project/mcp_firewall_demo
python3 -m http.server 8082
```

После этого открой:

- `http://localhost:8082`
