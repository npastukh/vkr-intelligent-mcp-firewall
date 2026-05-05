# MCP Firewall Prototype

Исследовательский прототип интеллектуального межсетевого экрана прикладного уровня для защиты `MCP`-серверов в агентных ИИ-системах.

Проект собран как воспроизводимый лабораторный стенд для ВКР и включает:
- локальный backend API на `FastAPI`;
- `MCP`-слой, строящийся поверх `OpenAPI` через `FastMCP`;
- защитный сервис с rule-based и ML-компонентами;
- синтетический сценарный датасет;
- EDA, обучение моделей, SHAP-анализ и benchmark;
- интерактивный дашборд для демонстрации результатов.

## Ключевая идея

В работе `MCP`-сервер рассматривается как самостоятельный прикладной объект защиты.  
Защитный сервис размещается между агентным клиентом и `MCP`-сервером и анализирует:
- содержание вызова;
- параметры;
- сессионный контекст;
- характеристики ответа.

Итоговая практическая схема для текущего стенда формулируется как:

`Rules + Random Forest`

## Что важно понимать про эксперимент

Основной эксперимент выполняется на синтетическом сценарном датасете из `2000` MCP-событий:
- `1300 normal`
- `400 malicious`
- `300 anomalous`

Разметка события задается **генератором сценариев**, а не firewall.

`Firewall` при построении датасета:
- извлекает признаки;
- применяет правила;
- считает риск;
- добавляет `decision`, `risk_score` и `rule_matches`.

В текущем исследовательском датасете событие рассматривается как **полная синтетическая запись взаимодействия**, поэтому такие поля, как `response_size` и `response_time_ms`, тоже задаются генератором как часть сценария.  
Отдельно в проекте реализован демонстрационный стек `FastAPI + FastMCP + firewall`, который показывает целевую сервисную архитектуру.

## Структура проекта

- `pyproject.toml` — метаданные и настройки проекта
- `src/mcp_firewall/` — основной код прототипа
- `data/` — датасет и `OpenAPI`-описание backend API
- `reports/` — отчеты по EDA, метрикам, SHAP и производительности
- `notebooks/` — ноутбуки по этапам исследования
- `tests/` — тесты основных компонентов
- `logs/` — JSONL-логи демонстрационных запусков

## Основные компоненты

### Защитный сервис

- `firewall.py` — координирует весь конвейер обработки события
- `feature_extractor.py` — извлекает транспортные, сессионные и прикладные признаки
- `rule_engine.py` — реализует rule-based слой
- `ml_engine.py` — вычисляет риск-оценку
- `decision_engine.py` — формирует итоговое решение `allow / warn / block`

### Данные и эксперименты

- `synthetic_data.py` — сценарный генератор синтетических событий
- `generate_dataset.py` — формирование итогового датасета
- `eda.py` — разведочный анализ данных
- `train_models.py` — обучение и сравнение моделей
- `shap_analysis.py` — SHAP-анализ для `Random Forest`
- `benchmark_performance.py` — оценка производительности
- `export_dashboard_data.py` — сборка данных для дашборда
- `build_artifacts.py` — сборка основных артефактов проекта

### Лабораторный стенд

- `lab_api.py` — локальный backend API на `FastAPI`
- `openapi_export.py` — экспорт `OpenAPI`
- `fastmcp_adapter.py` — построение `MCP`-слоя на основе `FastMCP`
- `stack_demo.py` — демонстрационный запуск полного контура

## Быстрый запуск

Если запуск из каталога `mcp_firewall_prototype`:

```bash
PYTHONPATH=src python3 -m mcp_firewall.demo
```

Будет создан лог:

- `logs/demo_events.jsonl`

## Генерация датасета

```bash
PYTHONPATH=src python3 -m mcp_firewall.generate_dataset --records 2000
```

Будут обновлены:
- `data/synthetic_mcp_events.csv`
- `data/synthetic_mcp_events.jsonl`

## EDA

```bash
PYTHONPATH=src python3 -m mcp_firewall.eda
```

Будет обновлен:
- `reports/eda_summary.md`

Ноутбук:
- `notebooks/01_eda_dataset.ipynb`

## Обучение моделей

```bash
PYTHONPATH=src python3 -m mcp_firewall.train_models
```

Будут обновлены:
- `reports/model_metrics.md`
- `reports/model_metrics.json`
- `reports/feature_importance.md`
- `reports/feature_importance.json`
- `reports/error_analysis.md`
- `reports/error_analysis.json`

Ноутбук:
- `notebooks/02_baseline_models.ipynb`


## Benchmark производительности

```bash
PYTHONPATH=src python3 -m mcp_firewall.benchmark_performance
```

Будут обновлены:
- `reports/performance_benchmark.md`
- `reports/performance_benchmark.json`

Ноутбук:
- `notebooks/03_improved_solution_and_mvp.ipynb`

## Лабораторный backend API

Локальный backend API поднимается так:

```bash
PYTHONPATH=src python3 -m uvicorn mcp_firewall.lab_api:app --reload
```

Если использовать workspace-level `.venv`, можно запускать так:

```bash
PYTHONPATH=src ../.venv/bin/python -m uvicorn mcp_firewall.lab_api:app --reload
```

## Экспорт OpenAPI

```bash
PYTHONPATH=src python3 -m mcp_firewall.openapi_export
```

Будет обновлен файл:
- `data/lab_api_openapi.json`

## Построение MCP-слоя

После установки `FastMCP` можно проверить адаптер:

```bash
PYTHONPATH=src python3 -m mcp_firewall.fastmcp_adapter
```

## Демонстрация полного контура

```bash
PYTHONPATH=src python3 -m mcp_firewall.stack_demo
```

Будет создан лог:
- `logs/stack_demo.jsonl`

## Полная сборка артефактов

```bash
PYTHONPATH=src python3 -m mcp_firewall.build_artifacts --records 2000
```

Команда обновляет:
- `data/synthetic_mcp_events.csv`
- `data/synthetic_mcp_events.jsonl`
- `reports/eda_summary.md`
- `/Users/natalia/Documents/New project/mcp_firewall_dashboard/data/dashboard.json`


## Проверка

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -q
```
