/**
 * AutoPlanet Sim — Interactive Civilization-Style Hex-Grid UI & Telemetry Renderer
 */

(() => {
  const { TILE_DEFS, EXTERNAL_REGIONS, Simulation } = window.AutoPlanetEngine;
  const sim = new Simulation("optimum");

  let selectedTileId = "wind_grid";
  let currentLens = "uptime";
  let playing = false;
  let playTimer = null;
  let scorecardShownAt60 = false;

  // Hex geometry (pointy-top hex grid centered inside 920x570 SVG viewBox)
  const HEX_R = 54;
  const CX = 445;
  const CY = 278;

  function axialToPixel(q, r) {
    const x = CX + HEX_R * Math.sqrt(3) * (q + r / 2);
    const y = CY + HEX_R * 1.5 * r;
    return { x, y };
  }

  function hexPoints(cx, cy, r) {
    const pts = [];
    for (let i = 0; i < 6; i++) {
      const angle = (Math.PI / 180) * (60 * i - 30);
      pts.push(`${(cx + r * Math.cos(angle)).toFixed(1)},${(cy + r * Math.sin(angle)).toFixed(1)}`);
    }
    return pts.join(" ");
  }

  function colorForScore(val) {
    if (val >= 0.85) return { fill: "#0c2d2a", stroke: "#10b981", text: "#34d399" };
    if (val >= 0.60) return { fill: "#2e2310", stroke: "#f59e0b", text: "#fbbf24" };
    return { fill: "#36111c", stroke: "#f43f5e", text: "#fda4af" };
  }

  function tileMetricForLens(td, st) {
    if (currentLens === "uptime") {
      return { score: st.output, label: `${Math.round(st.output * 100)}%`, sub: `MRO ${(st.mroBacklog * 100).toFixed(0)}%` };
    }
    if (currentLens === "automation") {
      const aiShare = 1 - st.humanShare * (1 - st.aiCovMro);
      return { score: aiShare, label: `${Math.round(aiShare * 100)}% AI`, sub: `H ${(st.humanShare * 100).toFixed(0)}%` };
    }
    if (currentLens === "chokepoint") {
      if (!td.chokepoint) return { score: 0.98, label: "Local", sub: "No Import" };
      const cp = sim.chokepoints[td.chokepoint];
      return { score: cp.health, label: td.chokepoint, sub: `${cp.stock.toFixed(1)}m` };
    }
    // corridor saturation (inverted: high sat = bad)
    const cov = sim.getCoverage(td);
    const satPct = Math.min(1, st.corridorSat / Math.max(0.05, cov.bypassCap));
    return { score: 1 - satPct, label: `${Math.round(satPct * 100)}% Sat`, sub: `Cap ${cov.bypassCap.toFixed(1)}` };
  }

  function renderHexMap() {
    const svg = document.getElementById("hex-map");
    const activeTiles = sim.getTiles();
    const extRegions = sim.getExternalRegions();
    const nation = sim.getNation();
    const pos = {};
    for (const td of activeTiles) pos[td.id] = axialToPixel(td.q, td.r);

    let html = `
      <defs>
        <filter id="glow"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
      </defs>
      <text x="18" y="24" fill="#64748b" font-size="11" font-weight="700" letter-spacing="1.3">${nation.mapTitle}</text>
    `;

    // 1. Draw internal dependency network links (glowing power/water/logistics veins)
    for (const td of activeTiles) {
      const p2 = pos[td.id];
      for (const depId of td.deps) {
        if (!pos[depId]) continue;
        const p1 = pos[depId];
        const upOut = sim.tiles[depId].output;
        const col = upOut >= 0.80 ? "rgba(56,189,248,0.22)" : (upOut >= 0.50 ? "rgba(245,158,11,0.38)" : "rgba(244,63,94,0.55)");
        html += `<line x1="${p1.x.toFixed(1)}" y1="${p1.y.toFixed(1)}" x2="${p2.x.toFixed(1)}" y2="${p2.y.toFixed(1)}" stroke="${col}" stroke-width="2"/>`;
      }
    }

    // 2. Draw external AI-Trading Region Nodes & animated Trade Protocol Arcs
    const embargoEastAsia = sim.shocks.chipEmbargoTurns > 0 || sim.shocks.dualFlashpointTurns > 0;
    const embargoEurasia = sim.shocks.dualFlashpointTurns > 0;
    for (const reg of extRegions) {
      const tgt = pos[reg.targetTile];
      const cut = (reg.id === "east_asia" && embargoEastAsia) || (reg.id === "eurasia" && embargoEurasia);
      const arcCol = cut ? "#f43f5e" : "#38bdf8";
      const midX = (reg.x + tgt.x) / 2;
      const midY = (reg.y + tgt.y) / 2 - 28;
      html += `<path class="trade-arc" d="M ${reg.x} ${reg.y} Q ${midX.toFixed(1)} ${midY.toFixed(1)} ${tgt.x.toFixed(1)} ${tgt.y.toFixed(1)}" fill="none" stroke="${arcCol}" stroke-width="${cut ? 2.4 : 1.9}" opacity="${cut ? 0.9 : 0.65}"/>`;
      html += `
        <g transform="translate(${reg.x},${reg.y})">
          <rect x="-86" y="-26" width="172" height="52" rx="8" fill="${cut ? '#3b0f1b' : '#0f1c33'}" stroke="${arcCol}" stroke-width="1.5"/>
          <text x="0" y="-6" text-anchor="middle" fill="#f8fafc" font-size="10.8" font-weight="700">${reg.name}</text>
          <text x="0" y="10" text-anchor="middle" fill="${cut ? '#fda4af' : '#94a3b8'}" font-size="9.2">${cut ? 'EMBARGO ACTIVE' : reg.supplies}</text>
        </g>
      `;
    }

    // 3. Draw 18 Interactive Hex Tiles
    for (const td of activeTiles) {
      const { x, y } = pos[td.id];
      const st = sim.tiles[td.id];
      const m = tileMetricForLens(td, st);
      const c = colorForScore(m.score);
      const isSel = td.id === selectedTileId;
      const hasOv = sim.tileOverrides[td.id] && sim.tileOverrides[td.id] !== "auto";

      html += `
        <g class="hex-tile ${isSel ? 'selected' : ''}" data-id="${td.id}">
          <polygon class="hex-poly" points="${hexPoints(x, y, HEX_R - 2)}" fill="${c.fill}" stroke="${c.stroke}" stroke-width="${isSel ? 3 : 1.8}"/>
          <text x="${x}" y="${y - 22}" text-anchor="middle" fill="#f1f5f9" font-size="16.5">${td.icon}</text>
          <text x="${x}" y="${y - 4}" text-anchor="middle" fill="#f8fafc" font-size="10.2" font-weight="700">${td.short}</text>
          <text x="${x}" y="${y + 12}" text-anchor="middle" fill="${c.text}" font-size="11.5" font-weight="800">${m.label}</text>
          <text x="${x}" y="${y + 25}" text-anchor="middle" fill="#94a3b8" font-size="8.8">${m.sub}</text>
          ${hasOv ? `<circle cx="${x + 28}" cy="${y - 22}" r="4.5" fill="#38bdf8"/>` : ""}
        </g>
      `;
    }

    // Storm overlay badge if active
    if (sim.shocks.stormTurns > 0) {
      html += `<rect x="315" y="8" width="270" height="24" rx="12" fill="rgba(245,158,11,0.22)" stroke="#f59e0b"/>
               <text x="450" y="24" text-anchor="middle" fill="#fcd34d" font-size="11" font-weight="700">⚡ ${nation.stormName.toUpperCase()} ACTIVE (${sim.shocks.stormTurns} QTR)</text>`;
    }

    svg.innerHTML = html;

    // Bind tile click handlers
    svg.querySelectorAll(".hex-tile").forEach(el => {
      el.addEventListener("click", () => {
        selectedTileId = el.getAttribute("data-id");
        renderAll();
      });
    });
  }

  function drawSparkline(canvasId, seriesList, yMin, yMax, refY = null) {
    const canvas = document.getElementById(canvasId);
    const ctx = canvas.getContext("2d");
    const W = canvas.width, H = canvas.height;
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = "#0b1222";
    ctx.fillRect(0, 0, W, H);

    const sy = v => H - 6 - ((Math.max(yMin, Math.min(yMax, v)) - yMin) / Math.max(1e-5, yMax - yMin)) * (H - 12);

    if (refY !== null) {
      ctx.strokeStyle = "rgba(148,163,184,0.35)";
      ctx.setLineDash([4, 3]);
      ctx.beginPath();
      ctx.moveTo(0, sy(refY));
      ctx.lineTo(W, sy(refY));
      ctx.stroke();
      ctx.setLineDash([]);
    }

    for (const [vals, color] of seriesList) {
      if (vals.length < 2) continue;
      ctx.strokeStyle = color;
      ctx.lineWidth = 2;
      ctx.beginPath();
      vals.forEach((v, i) => {
        const x = (i / Math.max(1, vals.length - 1)) * (W - 8) + 4;
        const y = sy(v);
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      });
      ctx.stroke();
    }
  }

  function setKpi(id, valText, subText, cls = "") {
    const el = document.getElementById(id);
    el.className = `kpi ${cls}`;
    el.querySelector(".val").textContent = valText;
    el.querySelector(".sub").textContent = subText;
  }

  function renderHudAndPanels() {
    const s = sim.state;

    // Top HUD KPIs
    const turnSub = sim.endlessMode ? `Turn ${sim.turn} (Endless)` : `Turn ${sim.turn} / ${sim.maxTurns}`;
    setKpi("kpi-date", `${s.year} Q${s.quarter}`, turnSub);
    setKpi("kpi-gdp", `${s.grossGdp.toFixed(1)} / ${s.netGdpRel.toFixed(0)}%`, `CapEx ${s.capexShare.toFixed(1)}%`,
      s.grossGdp < 55 ? "bad" : (s.netGdpRel < 70 ? "warn" : "good"));
    setKpi("kpi-rcls", `${s.rcls97.toFixed(1)}`, `Gini ${s.gini.toFixed(3)}`,
      s.rcls97 < 65 ? "bad" : (s.rcls97 < 95 ? "warn" : "good"));
    setKpi("kpi-debt", `${s.debtToGdp.toFixed(0)}%`, `Gilts ${s.giltYield.toFixed(2)}%`,
      s.debtToGdp > 160 ? "bad" : (s.debtToGdp > 120 ? "warn" : "good"));
    setKpi("kpi-cet1", `${s.cet1Ratio.toFixed(1)}%`, `NegEq ${s.negEquityPct.toFixed(1)}%`,
      s.cet1Ratio < 7.0 ? "bad" : (s.cet1Ratio < 10.5 ? "warn" : "good"));
    setKpi("kpi-humans", `${s.activeHumansPct.toFixed(1)}%`, `MRO ${s.essentialMroPct.toFixed(1)}% · Auth ${s.voluntaryAuthPct.toFixed(1)}%`);
    setKpi("kpi-legit", `${s.legitimacy.toFixed(1)}`, `DemLev ${s.demLeverage.toFixed(0)}`,
      s.legitimacy < 50 ? "bad" : (s.legitimacy < 72 ? "warn" : "good"));

    // Sparklines
    document.getElementById("sp-gdp-val").textContent = `${s.grossGdp.toFixed(0)} / ${s.netGdpRel.toFixed(0)}%`;
    drawSparkline("chart-gdp", [[sim.history.grossGdp, "#38bdf8"], [sim.history.netGdpRel, "#10b981"]], 0, 160, 100);

    document.getElementById("sp-rcls-val").textContent = `${s.rcls97.toFixed(0)} / ${s.legitimacy.toFixed(0)}`;
    drawSparkline("chart-rcls", [[sim.history.rcls97, "#10b981"], [sim.history.legitimacy, "#a855f7"]], 0, 150, 100);

    document.getElementById("sp-fin-val").textContent = `${s.debtToGdp.toFixed(0)}% / ${s.cet1Ratio.toFixed(1)}%`;
    drawSparkline("chart-fin", [
      [sim.history.debtToGdp.map(v => Math.min(240, v) / 2.4), "#f59e0b"],
      [sim.history.cet1Ratio.map(v => Math.max(0, v) * 5.0), "#38bdf8"]
    ], 0, 100, 52.5);

    // Selected Tile Inspector
    const activeTiles = sim.getTiles();
    const td = activeTiles.find(x => x.id === selectedTileId) || activeTiles[0];
    const st = sim.tiles[td.id];
    const cov = sim.getCoverage(td);
    document.getElementById("insp-sic").textContent = td.sic;
    document.getElementById("insp-name").textContent = `${td.icon} ${td.name}`;
    document.getElementById("insp-desc").textContent = td.desc;
    const pill = document.getElementById("insp-status");
    const upPct = Math.round(st.output * 100);
    pill.textContent = `OUT ${upPct}%`;
    pill.className = `status-pill ${upPct >= 85 ? "green" : (upPct >= 60 ? "amber" : "red")}`;

    document.getElementById("bar-ops").style.width = `${Math.round(cov.ops * 100)}%`;
    document.getElementById("num-ops").textContent = `${Math.round(cov.ops * 100)}%`;
    document.getElementById("bar-coord").style.width = `${Math.round(cov.coord * 100)}%`;
    document.getElementById("num-coord").textContent = `${Math.round(cov.coord * 100)}%`;
    document.getElementById("bar-mro").style.width = `${Math.round(cov.mro * 100)}%`;
    document.getElementById("num-mro").textContent = `${Math.round(cov.mro * 100)}%`;

    document.getElementById("insp-gva").textContent = `${td.gva.toFixed(1)}%`;
    document.getElementById("insp-backlog").textContent = `${(st.mroBacklog * 100).toFixed(1)}%`;
    const satPct = Math.min(100, (st.corridorSat / Math.max(0.05, cov.bypassCap)) * 100);
    document.getElementById("insp-corridor").textContent = `${satPct.toFixed(0)}%`;
    document.getElementById("insp-human").textContent = `${(st.humanShare * 100).toFixed(0)}%`;

    const ov = sim.tileOverrides[td.id] || "auto";
    document.getElementById("insp-override-val").textContent = ov === "auto" ? "Follow Global" : (ov === "boost" ? "+Humans Locked" : "0% Humans Forced");
    document.getElementById("btn-tile-auto").classList.toggle("active", ov === "auto");
    document.getElementById("btn-tile-boost").classList.toggle("active", ov === "boost");
    document.getElementById("btn-tile-zero").classList.toggle("active", ov === "zero");

    // Chokepoint Bars
    for (const [cpId, cp] of Object.entries(sim.chokepoints)) {
      const bar = document.getElementById(`cp-${cpId}`);
      const txt = document.getElementById(`cpv-${cpId}`);
      const pct = Math.min(100, (cp.stock / 18.0) * 100);
      bar.style.width = `${pct}%`;
      bar.style.background = cp.stock < 2.0 ? "#f43f5e" : (cp.stock < 6.0 ? "#f59e0b" : "#10b981");
      txt.textContent = `${cp.stock.toFixed(1)}m`;
    }

    // Workforce Breakdown Bar
    const legPct = Math.max(0, s.activeHumansPct - s.essentialMroPct - s.stewardsPct - s.voluntaryAuthPct);
    document.getElementById("wf-mro").style.width = `${s.essentialMroPct}%`;
    document.getElementById("wf-sov").style.width = `${s.stewardsPct}%`;
    document.getElementById("wf-auth").style.width = `${s.voluntaryAuthPct}%`;
    document.getElementById("wf-leg").style.width = `${legPct}%`;
    document.getElementById("wft-mro").textContent = `${s.essentialMroPct.toFixed(1)}%`;
    document.getElementById("wft-sov").textContent = `${s.stewardsPct.toFixed(1)}%`;
    document.getElementById("wft-auth").textContent = `${s.voluntaryAuthPct.toFixed(1)}%`;
    document.getElementById("wft-lib").textContent = `${s.liberatedPct.toFixed(1)}%`;

    // Event Feed
    const feed = document.getElementById("event-feed");
    feed.innerHTML = sim.events.map(e => `<div class="ev ${e.level}"><b>${e.dateStr}</b> &mdash; ${e.msg}</div>`).join("");
  }

  function syncNationHeader() {
    const n = sim.getNation();
    document.getElementById("ctrl-nation").value = n.id;
    document.getElementById("hud-subtitle").textContent = `${n.flag} ${n.name} • Sovereign AI Economy Simulator`;
    document.getElementById("nation-tagline").textContent = n.tagline;
    document.getElementById("shock-storm").textContent = `⚡ ${n.stormName}`;

    const badges = [
      { txt: `Debt ${n.initDebtToGdp}%`, cls: n.initDebtToGdp > 140 ? "lo" : (n.initDebtToGdp < 65 ? "hi" : "") },
      { txt: `SWF ${Math.round(n.initSwfEquity * 100)}%`, cls: n.initSwfEquity >= 0.25 ? "hi" : "" },
      { txt: `Chips ${Math.round(n.chokepoints.CHIPS.dom * 100)}%`, cls: n.chokepoints.CHIPS.dom >= 0.50 ? "hi" : (n.chokepoints.CHIPS.dom === 0 ? "lo" : "") },
      { txt: `RE ${Math.round(n.chokepoints.RARE_EARTH.dom * 100)}%`, cls: n.chokepoints.RARE_EARTH.dom >= 0.50 ? "hi" : "" },
      { txt: `APIs ${Math.round(n.chokepoints.APIS.dom * 100)}%`, cls: n.chokepoints.APIS.dom >= 0.50 ? "hi" : "" },
    ];
    document.getElementById("nation-badges").innerHTML = badges.map(b => `<span class="nbadge ${b.cls}">${b.txt}</span>`).join("");
  }

  function syncControlsFromConfig() {
    syncNationHeader();
    const c = sim.config;
    document.getElementById("ctrl-auto").value = c.targetAuto;
    document.getElementById("val-auto").textContent = `${c.targetAuto}%`;
    document.getElementById("ctrl-infra").value = c.infra;
    document.getElementById("ctrl-targeted").checked = c.targeted;
    document.getElementById("ctrl-scrap").checked = c.scrap;
    document.getElementById("ctrl-corp").value = c.corpTax;
    document.getElementById("val-corp").textContent = `${c.corpTax}%`;
    document.getElementById("ctrl-elite").value = c.eliteTax;
    document.getElementById("val-elite").textContent = `${c.eliteTax}%`;
    document.getElementById("ctrl-lvt").value = c.lvt;
    document.getElementById("val-lvt").textContent = `${c.lvt}%`;
    document.getElementById("ctrl-vat").value = c.vat;
    document.getElementById("val-vat").textContent = `${c.vat}%`;
    document.getElementById("ctrl-swf").value = c.swfTarget;
    document.getElementById("val-swf").textContent = `${c.swfTarget}%`;
    document.getElementById("ctrl-bridge").checked = c.bankBridge;
    document.getElementById("ctrl-protocol").value = c.protocol;
    document.getElementById("ctrl-resilience").value = c.resilience;
    document.getElementById("ctrl-poh").value = c.poh;
    document.getElementById("val-poh").textContent = `${c.poh}%`;
    document.getElementById("ctrl-const").value = c.constAssembly;
    document.getElementById("val-const").textContent = `${c.constAssembly}%`;
  }

  function renderAll() {
    renderHexMap();
    renderHudAndPanels();
  }

  function stopPlay() {
    playing = false;
    if (playTimer) clearInterval(playTimer);
    playTimer = null;
    const btn = document.getElementById("btn-play");
    btn.textContent = "▶ Play";
    btn.classList.remove("playing");
  }

  function openScorecard() {
    const sc = sim.getScorecard();
    const s = sim.state;
    const m = sim.metrics;
    const modal = document.getElementById("scorecard-modal");
    const badge = document.getElementById("sc-grade");
    badge.textContent = sc.grade;
    badge.className = `sc-grade-badge grade-${sc.grade}`;

    const n = sim.getNation();
    const hdrTag = sim.turn >= sim.maxTurns
      ? `${n.flag} ${n.name.toUpperCase()} • ${s.year} Q${s.quarter} • ${sim.endlessMode ? "ENDLESS MODE AUDIT" : "15-YEAR TRANSITION COMPLETE"} (TURN ${sim.turn})`
      : `${n.flag} ${n.name.toUpperCase()} • ${s.year} Q${s.quarter} • MID-TRANSITION AUDIT (TURN ${sim.turn} / ${sim.maxTurns})`;
    document.getElementById("sc-eyebrow").textContent = hdrTag;
    document.getElementById("sc-title").textContent = sc.verdictTitle;
    document.getElementById("sc-subtitle").textContent = `Overall Sovereign Score: ${sc.total} / 100  •  Target Optimum: 96 / 100 (Grade S)`;

    document.getElementById("sc-kpi-row").innerHTML = `
      <div class="sc-kpi"><span>Gross / Net GDP</span><strong>${s.grossGdp.toFixed(0)} / ${s.netGdpRel.toFixed(0)}%</strong><small>Opt: 151 / 145%</small></div>
      <div class="sc-kpi"><span>97% Living Std</span><strong>${s.rcls97.toFixed(1)}</strong><small>Opt: 123.2</small></div>
      <div class="sc-kpi"><span>Min Bank CET1</span><strong>${m.minCet1.toFixed(1)}%</strong><small>Floor: 7.0% / Opt 13.8%</small></div>
      <div class="sc-kpi"><span>Peak Debt/GDP</span><strong>${m.maxDebtToGdp.toFixed(0)}%</strong><small>Opt: 100%</small></div>
      <div class="sc-kpi"><span>Legitimacy</span><strong>${s.legitimacy.toFixed(1)}</strong><small>Gini ${s.gini.toFixed(3)} · Auth ${s.voluntaryAuthPct.toFixed(1)}%</small></div>
    `;

    document.getElementById("sc-layers").innerHTML = sc.layers.map(ly => {
      const col = ly.score >= 80 ? "#10b981" : (ly.score >= 55 ? "#f59e0b" : "#f43f5e");
      return `
        <div class="sc-layer-row">
          <div class="sc-layer-top"><b>${ly.name}</b><span>${ly.detail} &nbsp;<b style="color:${col}">${ly.score}/100</b></span></div>
          <div class="sc-layer-bar"><div style="width:${ly.score}%;background:${col}"></div></div>
        </div>
      `;
    }).join("");

    document.getElementById("sc-notes").innerHTML = sc.notes.map(n =>
      `<div class="sc-note ${n.level}">${n.text}</div>`
    ).join("");

    const endlessBtn = document.getElementById("sc-endless");
    endlessBtn.textContent = sim.endlessMode ? "∞ Resume Endless Mode" : "∞ Just One More Turn… (Endless Mode)";
    modal.classList.remove("hidden");
  }

  function closeScorecard() {
    document.getElementById("scorecard-modal").classList.add("hidden");
  }

  function openGuide() {
    stopPlay();
    document.getElementById("guide-modal").classList.remove("hidden");
  }

  function closeGuide() {
    document.getElementById("guide-modal").classList.add("hidden");
  }

  function canAdvance() {
    return sim.endlessMode || sim.turn < sim.maxTurns;
  }

  function advanceOnce() {
    if (!canAdvance()) return false;
    sim.stepQuarter();
    if (sim.turn === sim.maxTurns && !sim.endlessMode && !scorecardShownAt60) {
      scorecardShownAt60 = true;
      stopPlay();
      renderAll();
      openScorecard();
      return false;
    }
    return true;
  }

  function togglePlay() {
    if (playing) {
      stopPlay();
    } else {
      if (!canAdvance()) {
        openScorecard();
        return;
      }
      playing = true;
      const btn = document.getElementById("btn-play");
      btn.textContent = "❚❚ Pause";
      btn.classList.add("playing");
      playTimer = setInterval(() => {
        if (!advanceOnce()) {
          stopPlay();
          return;
        }
        renderAll();
      }, 320);
    }
  }

  // Bind UI Controls
  document.getElementById("btn-play").addEventListener("click", togglePlay);
  document.getElementById("btn-step").addEventListener("click", () => {
    if (!canAdvance()) { openScorecard(); return; }
    advanceOnce();
    renderAll();
  });
  document.getElementById("btn-step4").addEventListener("click", () => {
    if (!canAdvance()) { openScorecard(); return; }
    for (let i = 0; i < 4; i++) {
      if (!advanceOnce()) break;
    }
    renderAll();
  });
  document.getElementById("btn-scorecard").addEventListener("click", () => { stopPlay(); openScorecard(); });
  document.getElementById("btn-guide").addEventListener("click", openGuide);
  document.getElementById("btn-reset").addEventListener("click", () => {
    stopPlay(); closeScorecard(); closeGuide(); scorecardShownAt60 = false; sim.reset(); renderAll();
  });

  // How to Play Modal Actions & Quick Experiment Launchers
  document.getElementById("guide-close").addEventListener("click", closeGuide);
  document.getElementById("guide-close-x").addEventListener("click", closeGuide);
  document.getElementById("guide-modal").addEventListener("click", e => {
    if (e.target.id === "guide-modal") closeGuide();
  });
  document.getElementById("scorecard-modal").addEventListener("click", e => {
    if (e.target.id === "scorecard-modal") closeScorecard();
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape") { closeGuide(); closeScorecard(); }
  });

  function launchExperiment(expId) {
    stopPlay();
    closeGuide();
    closeScorecard();
    scorecardShownAt60 = false;
    const map = {
      uk_lvt:   { nation: "uk", preset: "fast_lvt", turns: 0, shock: null },
      tw_chips: { nation: "tw", preset: "greenfield_scrap", turns: 16, shock: "chips" },
      no_swf:   { nation: "no", preset: "optimum", turns: 0, shock: null },
      uk_cliff: { nation: "uk", preset: "mro_cliff", turns: 0, shock: null },
    };
    const cfg = map[expId];
    if (!cfg) return;
    sim.setNation(cfg.nation);
    sim.applyPreset(cfg.preset);
    document.querySelectorAll(".preset-btn").forEach(b => {
      b.classList.toggle("active", b.getAttribute("data-preset") === cfg.preset);
    });
    for (let i = 0; i < cfg.turns; i++) sim.stepQuarter();
    if (cfg.shock) {
      sim.injectShock(cfg.shock);
      for (let i = 0; i < 4; i++) sim.stepQuarter();
    }
    syncControlsFromConfig();
    renderAll();
  }

  document.querySelectorAll(".exp-btn").forEach(btn => {
    btn.addEventListener("click", () => launchExperiment(btn.getAttribute("data-exp")));
  });

  // Scorecard Modal Actions
  document.getElementById("sc-close").addEventListener("click", closeScorecard);
  document.getElementById("sc-close-x").addEventListener("click", closeScorecard);
  document.getElementById("sc-reset").addEventListener("click", () => {
    stopPlay(); closeScorecard(); scorecardShownAt60 = false; sim.reset(); renderAll();
  });
  document.getElementById("sc-endless").addEventListener("click", () => {
    if (!sim.endlessMode) {
      sim.endlessMode = true;
      sim.logEvent("info", `${sim.state.year} Q${sim.state.quarter}`, "∞ ENDLESS MODE UNLOCKED: Continuing past 2041 Q1 into post-transition steady state.");
    }
    closeScorecard();
    renderAll();
  });

  document.getElementById("ctrl-nation").addEventListener("change", e => {
    stopPlay();
    closeScorecard();
    scorecardShownAt60 = false;
    sim.setNation(e.target.value);
    syncControlsFromConfig();
    renderAll();
  });

  document.querySelectorAll(".preset-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      stopPlay();
      closeScorecard();
      scorecardShownAt60 = false;
      document.querySelectorAll(".preset-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      sim.applyPreset(btn.getAttribute("data-preset"));
      syncControlsFromConfig();
      renderAll();
    });
  });

  document.querySelectorAll(".lens-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".lens-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      currentLens = btn.getAttribute("data-lens");
      renderAll();
    });
  });

  // Policy Sliders & Toggles
  const sliderMap = [
    ["ctrl-auto", "val-auto", "targetAuto", "%"],
    ["ctrl-corp", "val-corp", "corpTax", "%"],
    ["ctrl-elite", "val-elite", "eliteTax", "%"],
    ["ctrl-lvt", "val-lvt", "lvt", "%"],
    ["ctrl-vat", "val-vat", "vat", "%"],
    ["ctrl-swf", "val-swf", "swfTarget", "%"],
    ["ctrl-poh", "val-poh", "poh", "%"],
    ["ctrl-const", "val-const", "constAssembly", "%"],
  ];
  for (const [elId, valId, key, sfx] of sliderMap) {
    document.getElementById(elId).addEventListener("input", e => {
      const v = Number(e.target.value);
      sim.config[key] = v;
      document.getElementById(valId).textContent = `${v}${sfx}`;
      renderAll();
    });
  }

  document.getElementById("ctrl-infra").addEventListener("change", e => { sim.config.infra = e.target.value; renderAll(); });
  document.getElementById("ctrl-targeted").addEventListener("change", e => { sim.config.targeted = e.target.checked; renderAll(); });
  document.getElementById("ctrl-scrap").addEventListener("change", e => { sim.config.scrap = e.target.checked; renderAll(); });
  document.getElementById("ctrl-bridge").addEventListener("change", e => { sim.config.bankBridge = e.target.checked; renderAll(); });
  document.getElementById("ctrl-protocol").addEventListener("change", e => { sim.config.protocol = e.target.value; renderAll(); });
  document.getElementById("ctrl-resilience").addEventListener("change", e => { sim.config.resilience = e.target.value; renderAll(); });

  // Shocks
  document.getElementById("shock-storm").addEventListener("click", () => { sim.injectShock("storm"); renderAll(); });
  document.getElementById("shock-chips").addEventListener("click", () => { sim.injectShock("chips"); renderAll(); });
  document.getElementById("shock-dual").addEventListener("click", () => { sim.injectShock("dual"); renderAll(); });

  // Tile Override Buttons
  document.getElementById("btn-tile-auto").addEventListener("click", () => { sim.tileOverrides[selectedTileId] = "auto"; renderAll(); });
  document.getElementById("btn-tile-boost").addEventListener("click", () => { sim.tileOverrides[selectedTileId] = "boost"; renderAll(); });
  document.getElementById("btn-tile-zero").addEventListener("click", () => { sim.tileOverrides[selectedTileId] = "zero"; renderAll(); });

  // Optional URL query params (?nation=tw&preset=greenfield_scrap&turns=20&shock=chips)
  const params = new URLSearchParams(window.location.search);
  const urlNation = params.get("nation");
  if (urlNation && window.AutoPlanetNations && window.AutoPlanetNations[urlNation]) {
    sim.setNation(urlNation);
  }
  const urlPreset = params.get("preset");
  if (urlPreset && window.AutoPlanetEngine.PRESETS[urlPreset]) {
    sim.applyPreset(urlPreset);
    document.querySelectorAll(".preset-btn").forEach(b => {
      b.classList.toggle("active", b.getAttribute("data-preset") === urlPreset);
    });
  }
  const urlTurns = Math.min(sim.maxTurns, Math.max(0, Number(params.get("turns") || 0)));
  const urlShock = params.get("shock");
  const shockTurn = urlTurns > 4 ? Math.max(1, urlTurns - 4) : 1;
  for (let i = 0; i < urlTurns; i++) {
    if (urlShock && i === shockTurn) sim.injectShock(urlShock);
    sim.stepQuarter();
  }

  // Initial render
  syncControlsFromConfig();
  renderAll();
  if (params.get("guide") === "1") {
    openGuide();
  } else if (params.get("scorecard") === "1" || urlTurns >= sim.maxTurns) {
    scorecardShownAt60 = urlTurns >= sim.maxTurns;
    openScorecard();
  }
})();
