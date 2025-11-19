const API_BASE = "http://localhost:8000";

async function loadMetrics() {
  const res = await fetch(`${API_BASE}/metrics`);
  const data = await res.json();
  document.getElementById("metrics").textContent = JSON.stringify(data, null, 2);
}

async function loadTraces() {
  const res = await fetch(`${API_BASE}/traces?limit=50`);
  const data = await res.json();
  const tbody = document.querySelector("#traces-table tbody");
  tbody.innerHTML = "";
  data.forEach(t => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${t.id}</td>
      <td>${t.agent_name}</td>
      <td>${t.model_name}</td>
      <td>${t.latency_ms.toFixed(1)}</td>
      <td>${t.success}</td>
      <td>${t.user_rating ?? ""}</td>
      <td>${t.created_at}</td>
      <td>${(t.input_preview || "").slice(0, 60)}</td>
      <td>${(t.output_preview || "").slice(0, 60)}</td>
    `;
    tbody.appendChild(tr);
  });
}

loadMetrics();
loadTraces();
