# MCP Firewall Prototype

Исследовательский прототип интеллектуального межсетевого экрана прикладного уровня для защиты `MCP`-серверов в агентных ИИ-системах.

Проект собран как воспроизводимый лабораторный стенд для ВКР и включает:
- локальный backend API на `FastAPI`;
- `MCP`-слой, строящийся поверх `OpenAPI` через `FastMCP`;
- защитный сервис с rule-based и ML-компонентами;
- синтетический сценарный датасет;
- EDA, обучение моделей и SHAP-анализ;
- публичный дашборд и демонстрационный стенд: [npastukh.github.io/mcp-firewall-site](https://npastukh.github.io/mcp-firewall-site/).

## Ключевая идея

В работе `MCP`-сервер рассматривается как самостоятельный прикладной объект защиты.  
Защитный сервис размещается между агентным клиентом и `MCP`-сервером и анализирует:
- содержание вызова;
- параметры;
- сессионный контекст;
- характеристики ответа.

Итоговая практическая схема для исследовательского контура формулируется как:

`Rules + CatBoost`

Архитектурно схема остается гибридной `Rules + ML`, а `CatBoost` является текущим лучшим multiclass-компонентом на финальном протоколе валидации в полном окружении.

Для экспериментального сравнения в проекте теперь полезно рассматривать не один объединенный стек, а **три независимых этапа защиты** на одних и тех же `MCP`-событиях:
- `Stage 1: Rules + ML` — базовый прикладной firewall с policy-правилами и ML/risk scoring.
- `Stage 2: GLiNER + LoRA` — отдельный span-level детектор подозрительных фрагментов в тексте `MCP`-запроса.

Такое разбиение лучше подходит для ВКР, потому что дает честное сопоставление: какой класс атак лучше ловит policy-aware firewall, что находит специализированный extractor, и что дает внешний индустриальный guard-компонент без дообучения на нашей логике принятия решений.

Важно: интерактивный runtime-прототип использует детерминированный `HeuristicRiskModel` как воспроизводимый stand-in для ML-слоя. Отдельно от этого экспериментальный контур обучения и оценки сравнивает supervised-модели на датасете и фиксирует, что лучшей моделью на текущем протоколе в полном окружении является `CatBoost`.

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
- `reports/` — отчеты по EDA, метрикам моделей, `CatBoost` и `GLiNER`; дополнительные `SHAP`-артефакты при необходимости можно пересобрать локально
- `notebooks/` — ноутбуки по этапам исследования
- `tests/` — тесты основных компонентов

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
- `export_dashboard_data.py` — сборка локального `data/dashboard.json` для веб-визуализации
- `build_artifacts.py` — сборка основных артефактов проекта

### Лабораторный стенд

- `lab_api.py` — локальный backend API на `FastAPI`
- `openapi_export.py` — экспорт `OpenAPI`
- `fastmcp_adapter.py` — построение `MCP`-слоя на основе `FastMCP`
- `stack_demo.py` — демонстрационный запуск полного контура

## Быстрый запуск

Рекомендуемый вариант из каталога `mcp_firewall_prototype`:

```bash
python3 -m pip install -e .
```

Для полного воспроизведения всех моделей и explainability-артефактов:

```bash
python3 -m pip install -e '.[full]'
```

Если запускаешь из каталога `mcp_firewall_prototype`:

```bash
python3 -m mcp_firewall.demo
```

Команда запускает локальный демонстрационный сценарий firewall. JSONL-логи demo-запусков в `git_ready` не коммитятся и при необходимости сохраняются только локально.

## Генерация датасета

```bash
python3 -m mcp_firewall.generate_dataset --records 2000
```

Будут обновлены:
- `data/synthetic_mcp_events.csv`
- `data/synthetic_mcp_events.jsonl`

## Текущий clean MCP span pipeline (`v5`)

Актуальный clean-room корпус для `GLiNER2 + LoRA` собирается отдельным `v5` pipeline, без prompt-injection/PII mixed-donor слоя из старых broad dataset builders. Это канонический путь для текущей MCP-native таксономии suspicious spans.

Шаг 1. Сборка MCP-native source pool:

```bash
python3 -m mcp_firewall.build_mcp_v5_span_source
```

Шаг 2. Сборка `train/validation/test` split-ов:

```bash
python3 -m mcp_firewall.build_mcp_v5_splits
```

Шаг 3. Audit готового `v5` корпуса:

```bash
python3 -m mcp_firewall.audit_mcp_v5_dataset
```

Канонические артефакты этого pipeline:
- `data/mcp_suspicious_requests_hf_v5_span_source/source_pool.json`
- `data/mcp_suspicious_requests_hf_v5_span_source/label_schema.json`
- `reports/mcp_gliner_v5_span_source_report.md`
- `data/mcp_suspicious_requests_hf_v5_span_curated/train.json`
- `data/mcp_suspicious_requests_hf_v5_span_curated/validation.json`
- `data/mcp_suspicious_requests_hf_v5_span_curated/test.json`
- `data/mcp_suspicious_requests_hf_v5_span_curated/label_schema.json`
- `reports/mcp_gliner_v5_span_split_report.md`
- `reports/mcp_gliner_v5_span_audit.md`
- `reports/mcp_gliner_v5_span_audit.json`

## GLiNER2 LoRA для suspicious MCP spans

Для нашей текущей таксономии удобнее использовать `GLiNER2`-ветку с schema-driven entity extraction и держать весь span-level контур в одном `v5 LoRA` pipeline.

Важно: общие `GLiNER2`-скрипты в репо по умолчанию все еще смотрят в `v4` пути, поэтому для `v5` всегда передавай `--source-dir`, `--hf-source-dir`, `--gliner2-data-dir`, `--dataset-path` и `--output-dir` явно.

Сначала конвертация HF-style split-ов в `GLiNER2 JSONL`:

```bash
python3 -m mcp_firewall.gliner2_dataset \
  --source-dir data/mcp_suspicious_requests_hf_v5_span_curated \
  --output-dir data/mcp_suspicious_requests_gliner2_v5_span_curated \
  --label-schema-path data/mcp_suspicious_requests_gliner2_v5_span_curated/label_schema.json
```

Будут обновлены:
- `data/mcp_suspicious_requests_gliner2_v5_span_curated/train.jsonl`
- `data/mcp_suspicious_requests_gliner2_v5_span_curated/validation.jsonl`
- `data/mcp_suspicious_requests_gliner2_v5_span_curated/test.jsonl`
- `data/mcp_suspicious_requests_gliner2_v5_span_curated/label_schema.json`

Затем LoRA-train на базе `fastino/gliner2-large-v1`. Ниже приведен актуальный рекомендуемый контур для нашего рабочего `v5 safe1` checkpoint:

```bash
python3 -m pip install -e '.[gliner2]'
python3 -m pip install gliner2 peft
python3 -m mcp_firewall.train_gliner2_adapter \
  --hf-source-dir data/mcp_suspicious_requests_hf_v5_span_curated \
  --gliner2-data-dir data/mcp_suspicious_requests_gliner2_v5_span_curated \
  --base-model fastino/gliner2-large-v1 \
  --output-dir artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1 \
  --epochs 3 \
  --batch-size 8 \
  --eval-batch-size 8 \
  --gradient-accumulation-steps 1 \
  --task-lr 1e-4 \
  --max-len 64 \
  --lora-dropout 0.05 \
  --lora-target-modules span_rep,classifier,count_embed,count_pred
```

Если передать в `--base-model` строку вида `fastino/gliner2-large-v1`, `GLiNER2.from_pretrained(...)` пойдет в Hugging Face Hub. Если базовая модель уже скачана локально, передавай filesystem path, например `artifacts/models/fastino_gliner2_large_v1`.

После завершения тренировки полезные checkpoint paths будут такими:
- `artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/best`
- `artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/final`
- `artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/training_manifest.json`

Именно `best` логичнее всего использовать в runtime как LoRA adapter directory. Это и есть текущий основной checkpoint, который используется для demo/export и сравнения.

Почему имеет смысл отдельно проверить `fastino/gliner2-large-v1`:
- это GLiNER2-native checkpoint без чужой PII-таксономии поверх;
- в model card заявлен упор на более высокую точность в сложных extraction-задачах;
- его удобно сравнить с `multi` уже на нашем MCP-датасете при одинаковом LoRA-конфиге.

Практический нюанс:
- `large` тяжелее (`340M`) и в model card явно размечен как `English/French/Spanish`, поэтому для русскоязычных MCP-запросов это именно кандидат на эксперимент, а не гарантированно лучший дефолт.
- Встроенный trainer `gliner2` сам по себе выбирает только `cuda/cpu`, поэтому наш wrapper дополнительно переводит модель на `MPS`, если запуск идет на Mac без CUDA.

## Публичный сайт и demo-стенд

Публичные материалы проекта доступны по ссылке:

- [https://npastukh.github.io/mcp-firewall-site/](https://npastukh.github.io/mcp-firewall-site/)

В финальной Git-версии репозитория отдельные папки `mcp_firewall_demo` и `mcp_firewall_dashboard` не нужны: их роль закрывает опубликованный сайт.

Для ручной проверки suspicious MCP-запросов через уже обученный `GLiNER2 + LoRA` в репозитории оставлен локальный offline export:

- список запросов хранится в `data/gliner_lora_demo_requests.json`
- Python runtime локально прогоняет их через `GLiNER + LoRA` и firewall
- затем пишет JSON-артефакт `data/gliner_lora_demo_output.json`

Обновление demo-данных:

```bash
python3 -m mcp_firewall.export_gliner_lora_demo
```

## Отдельный третий этап: LlamaFirewall

Для внешнего baseline/guard-stage добавлена обертка над `Meta LlamaFirewall`:

- runtime: `src/mcp_firewall/llama_firewall_runtime.py`
- сравнение трех независимых этапов: `src/mcp_firewall/compare_stages.py`

Установка зависимостей:

```bash
python3 -m pip install -e '.[llama-firewall]'
llamafirewall configure
```

Согласно официальной документации `LlamaFirewall`, базовый сценарий использует `PromptGuard` через:

```python
from llamafirewall import LlamaFirewall, UserMessage, Role, ScannerType

firewall = LlamaFirewall(
    scanners={
        Role.USER: [ScannerType.PROMPT_GUARD],
    }
)
```

В проекте этот готовый защитник рассматривается как **отдельный этап сравнения**, а не как встроенная часть нашего `Rules + ML` контура.

Запуск сравнения трех этапов на одинаковом наборе лабораторных событий:

```bash
python3 -m mcp_firewall.compare_stages
```

Если нужен явный `GLiNER + LoRA` checkpoint:

```bash
python3 -m mcp_firewall.compare_stages \
  --gliner-model-path artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/best
```

На выходе получится компактное сопоставление:
- решение `Stage 1: Rules + ML`
- решение `Stage 2: GLiNER + LoRA`
- решение `Stage 3: LlamaFirewall`
- краткое объяснение, confidence и обнаруженные labels там, где это применимо

По умолчанию экспортер использует:
- `artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/best`
- fallback: `artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/final`

Что обновляется:
- `data/gliner_lora_demo_output.json`

Если нужно добавить свои кейсы, достаточно расширить:
- `data/gliner_lora_demo_requests.json`

Потом снова выполнить экспорт и открыть страницу `gliner-lora` на статическом сайте.

## Интеграция full-context evaluator в firewall

Чтобы включить текущую `GLiNER2 + LoRA` модель в runtime-контур:

```python
from mcp_firewall.config import FirewallConfig
from mcp_firewall.firewall import FirewallService

config = FirewallConfig(
    full_context_evaluator_enabled=True,
    full_context_model_path="artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/best",
)
firewall = FirewallService(config=config)
```

После этого `FirewallService` будет:
- строить полный текстовый контекст MCP-вызова из параметров события;
- находить подозрительные span'ы через `GLiNER2 + LoRA`;
- добавлять full-context признаки в risk score;
- создавать rule match `full_context_sensitive_request`, если модель нашла высокорисковые токены или чувствительные path/url/span'ы с высокой уверенностью.

Для `GLiNER2`-ветки в `full_context_model_path` можно передать:
- директорию LoRA adapter checkpoint, например `artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/best`
- или fallback-checkpoint `artifacts/gliner2_mcp_adapter_v5_span_curated_cpu_e3_bs8_ml64_safe1/final`

Runtime сам определит, что это `GLiNER2`, и загрузит либо full extractor, либо base model + PEFT adapter.

## EDA

```bash
python3 -m mcp_firewall.eda
```

Будет обновлен:
- `reports/eda_summary.md`

Ноутбук:
- `notebooks/01_eda_dataset.ipynb`

## Обучение моделей

```bash
python3 -m mcp_firewall.train_models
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

Файлы в `reports/` можно рассматривать как канонический набор артефактов для ВКР. Если повторно запускать обучение без extras `.[boosting]` или `.[full]`, состав сравниваемых моделей и итоговые метрики могут сузиться до библиотек, доступных в текущем окружении.

## Опциональный SHAP-анализ

```bash
python3 -m mcp_firewall.shap_analysis
```

При локальном запуске с нужными зависимостями могут быть созданы:
- `reports/shap_feature_importance.md`
- `reports/shap_feature_importance.json`
- `reports/shap_feature_importance.png`
- `reports/shap_feature_importance_top5_presentation.png`

Ноутбук:
- `notebooks/03_improved_solution_and_mvp.ipynb`

## Лабораторный backend API

Локальный backend API поднимается так:

```bash
python3 -m uvicorn mcp_firewall.lab_api:app --reload
```

Если используешь workspace-level `.venv`, можно запускать так:

```bash
PYTHONPATH=src ../.venv/bin/python -m uvicorn mcp_firewall.lab_api:app --reload
```

## Экспорт OpenAPI

```bash
python3 -m mcp_firewall.openapi_export
```

Будет обновлен файл:
- `data/lab_api_openapi.json`

## Построение MCP-слоя

После установки `FastMCP` можно проверить адаптер:

```bash
python3 -m mcp_firewall.fastmcp_adapter
```

## Демонстрация полного контура

```bash
python3 -m mcp_firewall.stack_demo
```

Команда запускает полный лабораторный контур. Runtime-логи `stack_demo` в `git_ready` не хранятся и при необходимости сохраняются только локально.

## Полная сборка артефактов

```bash
python3 -m mcp_firewall.build_artifacts --records 2000
```

Команда обновляет:
- `data/synthetic_mcp_events.csv`
- `data/synthetic_mcp_events.jsonl`
- `reports/eda_summary.md`
- `data/dashboard.json`

Если нужно получить и SHAP, и актуальные метрики, лучше запускать полный набор команд:

```bash
python3 -m mcp_firewall.generate_dataset --records 2000
python3 -m mcp_firewall.eda
python3 -m mcp_firewall.train_models
python3 -m mcp_firewall.shap_analysis
python3 -m mcp_firewall.export_dashboard_data
```

## Проверка

В репозитории есть каталог `tests/`, но после сохранения historical и `v5`-артефактов не каждый legacy-тест стоит воспринимать как канонический для текущего clean pipeline.

Практическая проверка для актуальной версии точечная:
- `python3 -m py_compile ...` для измененных модулей
- для dataset work: пересобрать соответствующий builder и затем запустить audit/export команду
- для runtime/demo work: запустить конкретный entrypoint, который менялся (`demo`, `stack_demo`, `compare_stages`, `openapi_export`)

## Что показывать комиссии

Если проект используется как приложение к ВКР, полезно показать:
- схему `agent -> firewall -> MCP -> backend`;
- примеры `allow / warn / block`;
- rule-based блокировку чувствительных путей и приватных адресов;
- сравнение `Rule-based baseline`, `Logistic Regression`, `SVM`, `Decision Tree`, `Random Forest` и, при наличии библиотек в окружении, `LightGBM`, `XGBoost`, `CatBoost`;
- SHAP-анализ для `Random Forest` как reference-модели интерпретации;
- публичный дашборд и demo-стенд: [npastukh.github.io/mcp-firewall-site](https://npastukh.github.io/mcp-firewall-site/).
