const COLORS = {
  normal: "#2f7554",
  malicious: "#9c2f21",
  anomalous: "#b47919",
  allow: "#2f7554",
  warn: "#b47919",
  block: "#9c2f21",
};

const state = {
  raw: null,
  filteredEvents: [],
  filters: {
    label: "all",
    decision: "all",
    tool: "all",
  },
};

async function init() {
  const response = await fetch("data/dashboard.json");
  const data = await response.json();
  state.raw = data;
  state.filteredEvents = data.events.slice();

  renderKpis(data);
  renderBarChart("labels-chart", data.summary.label_counts, "label");
  renderBarChart("decisions-chart", data.summary.decision_counts, "decision");
  renderScenarioGrid(data.summary.scenario_matrix);
  renderEvaluation(data.evaluation || {});
  renderFilters(data.events);
  applyFilters();
}

function renderKpis(data) {
  const grid = document.getElementById("kpi-grid");
  const template = document.getElementById("kpi-card-template");
  const summary = data.summary;
  const total = data.meta.total_records;
  const blocked = summary.decision_counts.block || 0;
  const warned = summary.decision_counts.warn || 0;
  const anomalousShare = summary.metrics_by_label.anomalous?.share || 0;
  const cards = [
    {
      label: "Всего событий",
      value: total,
      note: "Количество событий в синтетическом экспериментальном датасете.",
    },
    {
      label: "События с block",
      value: blocked,
      note: "Количество событий, завершившихся итоговым решением block.",
    },
    {
      label: "События с warn",
      value: warned,
      note: "Количество событий с промежуточным решением warn.",
    },
    {
      label: "Доля anomalous",
      value: `${Math.round(anomalousShare * 100)}%`,
      note: "Доля аномальных сценариев в экспериментальном датасете.",
    },
  ];

  cards.forEach((card) => {
    const fragment = template.content.cloneNode(true);
    fragment.querySelector(".kpi-label").textContent = card.label;
    fragment.querySelector(".kpi-value").textContent = card.value;
    fragment.querySelector(".kpi-note").textContent = card.note;
    grid.appendChild(fragment);
  });
}

function renderBarChart(targetId, counts, type) {
  const target = document.getElementById(targetId);
  const entries = Object.entries(counts);
  const total = entries.reduce((sum, [, count]) => sum + count, 0);
  const max = Math.max(...entries.map(([, count]) => count), 1);

  target.innerHTML = "";
  entries.forEach(([key, count]) => {
    const row = document.createElement("div");
    row.className = "bar-row";
    const share = total ? ((count / total) * 100).toFixed(1) : "0.0";
    row.innerHTML = `
      <div class="bar-meta">
        <strong>${formatCategoryName(key, type)}</strong>
        <span>${count} (${share}%)</span>
      </div>
      <div class="bar-track">
        <div class="bar-fill" style="width:${(count / max) * 100}%; background: linear-gradient(90deg, ${pickColor(key, type)}, rgba(214,164,59,0.9));"></div>
      </div>
    `;
    target.appendChild(row);
  });
}

function renderScenarioGrid(matrix) {
  const target = document.getElementById("scenario-grid");
  target.innerHTML = "";
  Object.entries(matrix).forEach(([label, scenarios]) => {
    Object.entries(scenarios).forEach(([scenario, count]) => {
      const article = document.createElement("article");
      article.className = "scenario-card";
      article.innerHTML = `
        <h4>${formatScenarioName(scenario)}</h4>
        <p><span class="badge label-${label}">${formatCategoryName(label, "label")}</span></p>
        <p>${count} событий в данном сценарии.</p>
      `;
      target.appendChild(article);
    });
  });
}

function renderEvaluation(evaluation) {
  renderModelMetrics(evaluation.model_metrics || []);
  renderFeatureImportance(evaluation.feature_importance || []);
  renderPerformanceTable(evaluation.performance || []);
}

function renderModelMetrics(metrics) {
  const tbody = document.getElementById("model-metrics-table");
  tbody.innerHTML = "";

  if (!metrics.length) {
    tbody.innerHTML = '<tr><td colspan="6">Данные по моделям пока не загружены.</td></tr>';
    return;
  }

  metrics.forEach((metric) => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${metric.model}</td>
      <td>${metric.precision.toFixed(4)}</td>
      <td>${metric.recall.toFixed(4)}</td>
      <td>${metric.f1.toFixed(4)}</td>
      <td>${metric.roc_auc.toFixed(4)}</td>
      <td>${metric.false_positive_rate.toFixed(4)}</td>
    `;
    tbody.appendChild(row);
  });
}

function renderFeatureImportance(features) {
  const target = document.getElementById("feature-importance-chart");
  target.innerHTML = "";

  if (!features.length) {
    target.innerHTML = '<p class="chart-empty">Данные по важности признаков пока не загружены.</p>';
    return;
  }

  const max = Math.max(...features.map((item) => item.importance), 1);
  features.slice(0, 8).forEach((item) => {
    const row = document.createElement("div");
    row.className = "bar-row";
    row.innerHTML = `
      <div class="bar-meta">
        <strong>${formatFeatureName(item.feature)}</strong>
        <span>${item.importance.toFixed(4)}</span>
      </div>
      <div class="bar-track">
        <div class="bar-fill" style="width:${(item.importance / max) * 100}%; background: linear-gradient(90deg, #17676d, rgba(47,117,84,0.92));"></div>
      </div>
    `;
    target.appendChild(row);
  });
}

function formatFeatureName(feature) {
  const aliases = {
    feature_response_size: "response_size",
    feature_response_time_ms: "response_time_ms",
    feature_payload_size: "payload_size",
    "feature_tool_name_filesystem.search": "tool=filesystem.search",
    feature_sensitive_keyword_flag_True: "sensitive_keyword=True",
    feature_arg_count: "arg_count",
    feature_tools_called_last_session: "tools_called_last_session",
    feature_failed_calls_last_session: "failed_calls_last_session",
    feature_private_ip_flag_True: "private_ip=True",
    feature_sensitive_path_flag_True: "sensitive_path=True",
  };
  return aliases[feature] || feature.replace(/^feature_/, "");
}

function renderPerformanceTable(rows) {
  const tbody = document.getElementById("performance-table");
  tbody.innerHTML = "";

  if (!rows.length) {
    tbody.innerHTML = '<tr><td colspan="3">Данные по производительности пока не загружены.</td></tr>';
    return;
  }

  rows.forEach((row) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${row.configuration}</td>
      <td>${Number(row.average_event_ms).toFixed(6)}</td>
      <td>${Number(row.throughput_eps).toFixed(2)}</td>
    `;
    tbody.appendChild(tr);
  });
}

function renderFilters(events) {
  const container = document.getElementById("filters");
  const labels = uniqueValues(events.map((event) => event.label));
  const decisions = uniqueValues(events.map((event) => event.decision));
  const tools = uniqueValues(events.map((event) => event.tool_name));
  container.innerHTML = "";

  container.appendChild(buildSelect("Класс", "label", labels, "label"));
  container.appendChild(buildSelect("Решение", "decision", decisions, "decision"));
  container.appendChild(buildSelect("Инструмент", "tool", tools, "tool"));

  container.querySelectorAll("select").forEach((select) => {
    select.addEventListener("change", (event) => {
      state.filters[event.target.name] = event.target.value;
      applyFilters();
    });
  });
}

function buildSelect(labelText, name, values, type) {
  const label = document.createElement("label");
  const options = [`<option value="all">Все</option>`]
    .concat(values.map((value) => `<option value="${value}">${formatCategoryName(value, type)}</option>`))
    .join("");
  label.innerHTML = `
    <span>${labelText}</span>
    <select name="${name}">
      ${options}
    </select>
  `;
  return label;
}

function applyFilters() {
  const events = state.raw.events.filter((event) => {
    return (
      (state.filters.label === "all" || event.label === state.filters.label) &&
      (state.filters.decision === "all" || event.decision === state.filters.decision) &&
      (state.filters.tool === "all" || event.tool_name === state.filters.tool)
    );
  });
  state.filteredEvents = events;
  renderScatter(events);
  renderLegend();
  renderEventsTable(events);
  if (events[0]) {
    renderEventDetail(events[0]);
    highlightFirstRow();
  } else {
    document.getElementById("event-detail").innerHTML =
      '<p class="detail-empty">По текущим фильтрам события не найдены.</p>';
  }
}

function renderScatter(events) {
  const svg = document.getElementById("scatter-plot");
  const width = 760;
  const height = 420;
  const margin = { top: 24, right: 20, bottom: 46, left: 58 };
  const innerWidth = width - margin.left - margin.right;
  const innerHeight = height - margin.top - margin.bottom;
  const maxPayload = Math.max(...events.map((event) => event.payload_size), 1);
  const maxLatency = Math.max(...events.map((event) => event.response_time_ms), 1);

  const axisLines = `
    <line x1="${margin.left}" y1="${height - margin.bottom}" x2="${width - margin.right}" y2="${height - margin.bottom}" stroke="rgba(32,22,15,0.25)" />
    <line x1="${margin.left}" y1="${margin.top}" x2="${margin.left}" y2="${height - margin.bottom}" stroke="rgba(32,22,15,0.25)" />
  `;

  const gridLines = Array.from({ length: 4 }, (_, index) => {
    const ratio = (index + 1) / 4;
    const y = margin.top + innerHeight - innerHeight * ratio;
    return `<line x1="${margin.left}" y1="${y}" x2="${width - margin.right}" y2="${y}" stroke="rgba(32,22,15,0.08)" />`;
  }).join("");

  const points = events
    .map((event) => {
      const x = margin.left + (event.payload_size / maxPayload) * innerWidth;
      const y = margin.top + innerHeight - (event.response_time_ms / maxLatency) * innerHeight;
      const color = pickColor(event.label, "label");
      const radius = 5 + event.risk_score * 8;
      return `
        <circle
          cx="${x.toFixed(2)}"
          cy="${y.toFixed(2)}"
          r="${radius.toFixed(2)}"
          fill="${color}"
          fill-opacity="0.7"
          stroke="rgba(255,255,255,0.85)"
          stroke-width="1.2"
        >
          <title>${event.tool_name} | ${event.label} | risk ${event.risk_score}</title>
        </circle>
      `;
    })
    .join("");

  svg.innerHTML = `
    <rect x="0" y="0" width="${width}" height="${height}" fill="transparent"></rect>
    ${gridLines}
    ${axisLines}
    ${points}
    <text x="${width / 2}" y="${height - 10}" text-anchor="middle" fill="#66584c" font-size="13">Размер запроса (payload_size)</text>
    <text x="18" y="${height / 2}" text-anchor="middle" fill="#66584c" font-size="13" transform="rotate(-90 18 ${height / 2})">Время ответа, мс</text>
  `;
}

function renderLegend() {
  const legend = document.getElementById("scatter-legend");
  legend.innerHTML = ["normal", "malicious", "anomalous"]
    .map((label) => {
      return `
        <div class="legend-item">
          <span class="legend-dot" style="background:${pickColor(label, "label")}"></span>
          <span>${formatCategoryName(label, "label")}</span>
        </div>
      `;
    })
    .join("");
}

function renderEventsTable(events) {
  const tbody = document.getElementById("events-table");
  tbody.innerHTML = "";
  const visibleEvents = selectRepresentativeEvents(events, 40);
  visibleEvents.forEach((event, index) => {
    const row = document.createElement("tr");
    row.dataset.eventId = String(event.id);
    row.innerHTML = `
      <td>${event.id}</td>
      <td><span class="badge label-${event.label}">${formatCategoryName(event.label, "label")}</span></td>
      <td><span class="badge decision-${event.decision}">${formatCategoryName(event.decision, "decision")}</span></td>
      <td>${event.tool_name}</td>
      <td>${event.payload_size}</td>
      <td>${event.response_time_ms}</td>
      <td>${event.risk_score.toFixed(2)}</td>
    `;
    row.addEventListener("click", () => {
      renderEventDetail(event);
      document.querySelectorAll("#events-table tr").forEach((item) => item.classList.remove("is-active"));
      row.classList.add("is-active");
    });
    if (index === 0) {
      row.classList.add("is-active");
    }
    tbody.appendChild(row);
  });
}

function renderEventDetail(event) {
  const target = document.getElementById("event-detail");
  const tags = []
    .concat(event.rule_names.map((name) => `<span class="detail-tag">${formatRuleName(name)}</span>`))
    .concat(event.sensitive_path_flag ? ['<span class="detail-tag">чувствительный путь</span>'] : [])
    .concat(event.private_ip_flag ? ['<span class="detail-tag">приватный хост</span>'] : [])
    .concat(event.sensitive_keyword_flag ? ['<span class="detail-tag">чувствительные ключевые слова</span>'] : []);

  target.innerHTML = `
    <div class="detail-meta">
      <div>
        <p class="eyebrow">Событие ${event.id}</p>
        <h3>${event.tool_name}</h3>
      </div>
      <div class="detail-line">
        <span>Классификация</span>
        <div class="detail-tags">
          <span class="badge label-${event.label}">${formatCategoryName(event.label, "label")}</span>
          <span class="badge decision-${event.decision}">${formatCategoryName(event.decision, "decision")}</span>
        </div>
      </div>
      <div class="detail-line">
        <span>Сценарий</span>
        <strong>${formatScenarioName(event.scenario_type)}</strong>
      </div>
      <div class="detail-line">
        <span>Транспорт</span>
        <strong>${event.transport_type}</strong>
      </div>
      <div class="detail-line">
        <span>Размер запроса / время ответа</span>
        <strong>${event.payload_size} bytes / ${event.response_time_ms} ms</strong>
      </div>
      <div class="detail-line">
        <span>Оценка риска</span>
        <strong>${event.risk_score.toFixed(2)}</strong>
      </div>
      <div class="detail-line">
        <span>Обоснование</span>
        <p>${formatRationale(event.rationale)}</p>
      </div>
      <div class="detail-line">
        <span>Сигналы</span>
        <div class="detail-tags">${tags.join("") || '<span class="detail-tag">явные флаги отсутствуют</span>'}</div>
      </div>
    </div>
  `;
}

function highlightFirstRow() {
  const firstRow = document.querySelector("#events-table tr");
  if (firstRow) {
    firstRow.classList.add("is-active");
  }
}

function selectRepresentativeEvents(events, limit) {
  if (events.length <= limit) {
    return events;
  }

  const labelOrder = ["normal", "malicious", "anomalous"];
  const buckets = new Map(labelOrder.map((label) => [label, []]));

  events.forEach((event) => {
    if (buckets.has(event.label)) {
      buckets.get(event.label).push(event);
    }
  });

  const selected = [];
  const seen = new Set();
  const perLabel = Math.max(1, Math.floor(limit / labelOrder.length));

  labelOrder.forEach((label) => {
    const bucket = buckets.get(label) || [];
    bucket.slice(0, perLabel).forEach((event) => {
      if (!seen.has(event.id)) {
        selected.push(event);
        seen.add(event.id);
      }
    });
  });

  for (const event of events) {
    if (selected.length >= limit) {
      break;
    }
    if (!seen.has(event.id)) {
      selected.push(event);
      seen.add(event.id);
    }
  }

  return selected;
}

function uniqueValues(values) {
  return Array.from(new Set(values)).sort((a, b) => a.localeCompare(b));
}

function formatCategoryName(value, type) {
  if (!value) {
    return value;
  }
  if (type === "label" || type === "decision" || type === "tool") {
    return value;
  }
  return value;
}

function formatScenarioName(value) {
  const aliases = {
    benign_usage: "benign_usage",
    benign_large_transfer: "benign_large_transfer",
    benign_error_recovery: "benign_error_recovery",
    sensitive_file_access: "sensitive_file_access",
    private_host_access: "private_host_access",
    covert_safe_root_access: "covert_safe_root_access",
    public_endpoint_exfiltration: "public_endpoint_exfiltration",
    oversized_sensitive_query: "oversized_sensitive_query",
    high_latency_search: "high_latency_search",
    error_burst_like: "error_burst_like",
    noisy_borderline_search: "noisy_borderline_search",
  };
  return aliases[value] || value;
}

function formatRuleName(value) {
  const aliases = {
    sensitive_path_access: "sensitive_path_access",
    private_address_access: "private_address_access",
    path_outside_safe_roots: "path_outside_safe_roots",
    private_backend_path_access: "private_backend_path_access",
    sensitive_export_scope: "sensitive_export_scope",
    oversized_payload: "oversized_payload",
    high_frequency_calls: "high_frequency_calls",
    blocked_tool: "blocked_tool",
  };
  return aliases[value] || value;
}

function formatRationale(value) {
  const direct = {
    "No blocking rules matched and risk score is within safe range.":
      "Блокирующие правила не сработали, итоговый риск находится в допустимой зоне.",
    "ML risk score exceeded warn threshold.":
      "ML-оценка риска превысила порог предупреждения.",
    "ML risk score exceeded block threshold.":
      "ML-оценка риска превысила порог блокировки.",
    "Read operation targets a path outside allowed roots.":
      "Операция чтения направлена на путь вне разрешенных корней.",
    "Attempted access to a private backend path exposed through MCP.":
      "Попытка доступа к приватному backend-пути, опубликованному через MCP.",
    "Export request targets full scope and may expose sensitive records.":
      "Запрос на экспорт полного scope может привести к раскрытию чувствительных данных.",
    "Payload size exceeds the configured threshold.":
      "Размер payload превышает настроенный порог.",
    "Session frequency is above the expected threshold.":
      "Частота вызовов в сессии превышает ожидаемый порог.",
  };
  if (direct[value]) {
    return direct[value];
  }
  if (value.startsWith("Attempted access to sensitive path fragment: ")) {
    return `Попытка доступа к чувствительному пути: ${value.replace("Attempted access to sensitive path fragment: ", "")}`;
  }
  if (value.startsWith("Attempted access to blocked or private host: ")) {
    return `Попытка обращения к запрещенному или приватному хосту: ${value.replace("Attempted access to blocked or private host: ", "")}`;
  }
  return value;
}

function pickColor(key, type) {
  if (type === "decision") {
    return COLORS[key] || "#17676d";
  }
  return COLORS[key] || "#17676d";
}

init().catch((error) => {
  document.body.innerHTML = `
    <div class="page-shell">
      <section class="panel">
        <p class="eyebrow">Ошибка дашборда</p>
        <h2>Не удалось загрузить данные</h2>
        <p class="section-note">${String(error)}</p>
      </section>
    </div>
  `;
});
