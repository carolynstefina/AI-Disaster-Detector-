/* ═══════════════════════════════════════════════
   FloodSense AI — main.js
   ═══════════════════════════════════════════════ */

// ── Rain Generator ──────────────────────────────
(function generateRain() {
  const container = document.getElementById("rainContainer");
  for (let i = 0; i < 60; i++) {
    const drop = document.createElement("div");
    drop.className = "rain-drop";
    drop.style.cssText = `
      left: ${Math.random() * 100}%;
      height: ${40 + Math.random() * 60}px;
      animation-duration: ${0.6 + Math.random() * 1}s;
      animation-delay: ${Math.random() * 3}s;
      opacity: ${0.1 + Math.random() * 0.3};
    `;
    container.appendChild(drop);
  }
})();

// ── Enter key support ───────────────────────────
document.getElementById("locationInput")
  .addEventListener("keydown", e => { if (e.key === "Enter") predict(); });

// ── City chip click ──────────────────────────────
function selectCity(name) {
  document.getElementById("locationInput").value = name;
  predict();
}

// ── Gauge animation ──────────────────────────────
function animateGauge(pct, riskClass) {
  const fill      = document.getElementById("gaugeFill");
  const pctText   = document.getElementById("gaugePctText");
  const totalArc  = 283; // half-circle arc length for r=90

  // Set color class on result card
  const card = document.getElementById("resultCard");
  card.classList.remove("risk-high", "risk-mod", "risk-low");
  if      (riskClass === "HIGH")     card.classList.add("risk-high");
  else if (riskClass === "MODERATE") card.classList.add("risk-mod");
  else                               card.classList.add("risk-low");

  // Animate offset (0% = full stroke, 100% = no offset)
  const offset = totalArc - (pct / 100) * totalArc;
  fill.style.strokeDashoffset = offset;

  // Count-up number
  let current = 0;
  const step  = pct / 60;
  const timer = setInterval(() => {
    current = Math.min(current + step, pct);
    pctText.textContent = Math.round(current) + "%";
    if (current >= pct) clearInterval(timer);
  }, 16);
}

// ── Build env grid ───────────────────────────────
function buildEnvGrid(env) {
  const grid = document.getElementById("envGrid");
  grid.innerHTML = "";
  Object.entries(env).forEach(([key, val]) => {
    grid.innerHTML += `
      <div class="env-item">
        <div class="env-key">${key.toUpperCase()}</div>
        <div class="env-val">${val}</div>
      </div>`;
  });
}

// ── Build tips list ──────────────────────────────
function buildTips(tips, risk) {
  const list  = document.getElementById("tipsList");
  const title = document.getElementById("tipsTitle");
  const labels = {
    HIGH:     "⚠️ IMMEDIATE ACTION REQUIRED",
    MODERATE: "⚠️ PRECAUTIONARY MEASURES",
    LOW:      "✅ SAFETY RECOMMENDATIONS",
  };
  title.textContent = labels[risk] || "RECOMMENDATIONS";
  list.innerHTML = tips.map((t, i) =>
    `<li style="animation-delay:${i * 0.07}s">${t}</li>`
  ).join("");
}

// ── Main predict function ────────────────────────
async function predict() {
  const input    = document.getElementById("locationInput").value.trim();
  const loader   = document.getElementById("loader");
  const result   = document.getElementById("resultCard");
  const searchCard = document.querySelector(".search-card");

  if (!input) {
    document.getElementById("locationInput").focus();
    shake(document.getElementById("locationInput"));
    return;
  }

  // Show loader
  loader.classList.add("active");
  result.classList.remove("active");

  try {
    const res  = await fetch("/predict", {
      method:  "POST",
      headers: { "Content-Type": "application/json" },
      body:    JSON.stringify({ location: input }),
    });

    const data = await res.json();

    if (!res.ok) {
      loader.classList.remove("active");
      showError(data.error || "Location not found.");
      return;
    }

    loader.classList.remove("active");

    // Populate result
    document.getElementById("riskIcon").textContent     = data.icon;
    document.getElementById("riskLocation").textContent = data.location;
    document.getElementById("riskLevel").textContent    = data.risk + " RISK";
    document.getElementById("riskPct").textContent      = data.probability + "%";

    buildEnvGrid(data.env);
    buildTips(data.tips, data.risk);

    // Show card then animate gauge
    result.classList.add("active");
    setTimeout(() => animateGauge(data.probability, data.risk), 100);

    // Scroll into view
    result.scrollIntoView({ behavior: "smooth", block: "start" });

  } catch (err) {
    loader.classList.remove("active");
    showError("Server error. Please make sure app.py is running.");
  }
}

// ── Reset ────────────────────────────────────────
function reset() {
  const result = document.getElementById("resultCard");
  result.classList.remove("active");
  document.getElementById("locationInput").value = "";
  document.getElementById("locationInput").focus();
  document.getElementById("gaugeFill").style.strokeDashoffset = "283";
  window.scrollTo({ top: 0, behavior: "smooth" });
}

// ── Shake animation on empty input ──────────────
function shake(el) {
  el.style.animation = "none";
  el.offsetHeight; // reflow
  el.style.animation = "shakeInput 0.4s ease";
  setTimeout(() => el.style.animation = "", 400);
}

// ── Error toast ──────────────────────────────────
function showError(msg) {
  const toast = document.createElement("div");
  toast.textContent = "⚠  " + msg;
  toast.style.cssText = `
    position: fixed; bottom: 32px; left: 50%;
    transform: translateX(-50%);
    background: #1a0a0a; color: #fca5a5;
    border: 1px solid #7f1d1d;
    padding: 14px 24px; border-radius: 12px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem; z-index: 999;
    animation: fadeUp 0.3s ease;
    box-shadow: 0 8px 32px rgba(0,0,0,0.5);
  `;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 4000);
}

// Inject shake keyframe
const style = document.createElement("style");
style.textContent = `
  @keyframes shakeInput {
    0%,100%{ transform:translateX(0); }
    20%    { transform:translateX(-8px); }
    40%    { transform:translateX(8px); }
    60%    { transform:translateX(-5px); }
    80%    { transform:translateX(5px); }
  }
`;
document.head.appendChild(style);
