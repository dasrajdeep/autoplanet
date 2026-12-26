/**
 * AutoPlanet Sim — Interactive Grand-Strategy Hex-Grid UI & Telemetry Renderer
 */

(() => {
  const { TILE_DEFS, EXTERNAL_REGIONS, Simulation } = window.AutoPlanetEngine;
  const sim = new Simulation("optimum");

  let selectedTileId = "wind_grid";
  let activePresetKey = "optimum";
  let hoveredKind = null; // "tile" | "region" | null
  let hoveredId = null;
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
        <g class="ext-region" data-reg="${reg.id}" transform="translate(${reg.x},${reg.y})">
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

    // Active shock overlay badges
    if (sim.shocks.cyberTurns > 0) {
      html += `<rect x="280" y="8" width="340" height="24" rx="12" fill="rgba(244,63,94,0.24)" stroke="#f43f5e"/>
               <text x="450" y="24" text-anchor="middle" fill="#fda4af" font-size="11" font-weight="700">🐛 CORRELATED AI BUG / CYBER OUTAGE (${sim.shocks.cyberTurns} QTR)</text>`;
    } else if (sim.shocks.stormTurns > 0) {
      html += `<rect x="315" y="8" width="270" height="24" rx="12" fill="rgba(245,158,11,0.22)" stroke="#f59e0b"/>
               <text x="450" y="24" text-anchor="middle" fill="#fcd34d" font-size="11" font-weight="700">⚡ ${nation.stormName.toUpperCase()} ACTIVE (${sim.shocks.stormTurns} QTR)</text>`;
    }

    svg.innerHTML = html;

    // Bind tile click & hover popup handlers
    svg.querySelectorAll(".hex-tile").forEach(el => {
      const tid = el.getAttribute("data-id");
      el.addEventListener("click", () => {
        selectedTileId = tid;
        hoveredKind = "tile";
        hoveredId = tid;
        renderAll();
      });
      el.addEventListener("mouseenter", () => {
        hoveredKind = "tile";
        hoveredId = tid;
        renderTilePopup();
      });
      el.addEventListener("mouseleave", () => {
        if (hoveredKind === "tile" && hoveredId === tid) {
          hoveredKind = null;
          hoveredId = null;
          renderTilePopup();
        }
      });
    });

    svg.querySelectorAll(".ext-region").forEach(el => {
      const rid = el.getAttribute("data-reg");
      el.addEventListener("mouseenter", () => {
        hoveredKind = "region";
        hoveredId = rid;
        renderTilePopup();
      });
      el.addEventListener("mouseleave", () => {
        if (hoveredKind === "region" && hoveredId === rid) {
          hoveredKind = null;
          hoveredId = null;
          renderTilePopup();
        }
      });
    });

    renderTilePopup();
  }

  function positionPopupAtSvgPoint(svgX, svgY) {
    const popup = document.getElementById("tile-popup");
    const container = document.getElementById("map-container");
    const svg = document.getElementById("hex-map");
    if (!popup || !container || !svg) return;

    const cRect = container.getBoundingClientRect();
    const sRect = svg.getBoundingClientRect();
    // Map viewBox (920 x 570) to pixel coordinates inside container
    const scale = Math.min(sRect.width / 920, sRect.height / 570);
    const offX = (sRect.left - cRect.left) + (sRect.width - 920 * scale) / 2;
    const offY = (sRect.top - cRect.top) + (sRect.height - 570 * scale) / 2;
    const px = offX + svgX * scale;
    const py = offY + svgY * scale;

    const pw = popup.offsetWidth || 286;
    const ph = popup.offsetHeight || 200;
    const gap = 36;
    let left = px + gap;
    if (left + pw > cRect.width - 10) left = px - pw - gap;
    left = Math.max(10, Math.min(cRect.width - pw - 10, left));
    let top = py - ph / 2;
    top = Math.max(10, Math.min(cRect.height - ph - 38, top));

    popup.style.left = `${left.toFixed(0)}px`;
    popup.style.top = `${top.toFixed(0)}px`;
  }

  function renderTilePopup() {
    const popup = document.getElementById("tile-popup");
    if (!popup) return;
    if (!hoveredKind || !hoveredId) {
      popup.classList.add("hidden");
      return;
    }

    const activeTiles = sim.getTiles();
    if (hoveredKind === "tile") {
      const td = activeTiles.find(x => x.id === hoveredId);
      if (!td) { popup.classList.add("hidden"); return; }
      const st = sim.tiles[td.id];
      const cov = sim.getCoverage(td);
      const upPct = Math.round(st.output * 100);
      const pillCls = upPct >= 85 ? "green" : (upPct >= 60 ? "amber" : "red");
      const satPct = Math.min(100, (st.corridorSat / Math.max(0.05, cov.bypassCap)) * 100);
      const depNames = td.deps.map(d => {
        const found = activeTiles.find(x => x.id === d);
        return found ? found.short : d;
      });
      const cpLabel = td.chokepoint
        ? `${td.chokepoint} (${sim.chokepoints[td.chokepoint].stock.toFixed(1)}m left)`
        : "Domestic (No Import Bottleneck)";
      const ov = sim.tileOverrides[td.id] || "auto";
      const ovLabel = ov === "boost" ? "+Keep Humans" : (ov === "zero" ? "Force 0% H" : "Follow Global");

      popup.innerHTML = `
        <div class="tp-head">
          <div>
            <span class="sic-badge">${td.sic}</span>
            <div class="tp-title">${td.icon} ${td.name}</div>
          </div>
          <span class="status-pill ${pillCls}">OUT ${upPct}%</span>
        </div>
        <p class="tp-desc">${td.desc}</p>
        <div class="tp-grid">
          <div class="tp-cell"><span>GVA Weight</span><strong>${td.gva.toFixed(1)}%</strong></div>
          <div class="tp-cell"><span>AI OPS/CRD</span><strong>${Math.round(cov.ops * 100)}/${Math.round(cov.coord * 100)}%</strong></div>
          <div class="tp-cell"><span>AI MRO</span><strong>${Math.round(cov.mro * 100)}%</strong></div>
          <div class="tp-cell"><span>MRO Queue</span><strong>${(st.mroBacklog * 100).toFixed(1)}%</strong></div>
          <div class="tp-cell"><span>Corridor Sat</span><strong>${satPct.toFixed(0)}%</strong></div>
          <div class="tp-cell"><span>Humans</span><strong>${(st.humanShare * 100).toFixed(0)}%</strong></div>
        </div>
        <div class="tp-meta">
          <div>Chokepoint: <b>${cpLabel}</b></div>
          <div>AI-Caused Faults: <b>${(st.aiBreakPct || 0).toFixed(0)}% of faults</b></div>
          <div>Depends on: <b>${depNames.length ? depNames.join(", ") : "Independent"}</b></div>
          <div>Override: <b>${ovLabel}</b></div>
        </div>
        <div class="tp-hint">Click district to pin in Inspector &amp; change Human Override</div>
      `;
      popup.classList.remove("hidden");
      const pt = axialToPixel(td.q, td.r);
      positionPopupAtSvgPoint(pt.x, pt.y);
      return;
    }

    if (hoveredKind === "region") {
      const reg = sim.getExternalRegions().find(r => r.id === hoveredId);
      if (!reg) { popup.classList.add("hidden"); return; }
      const embargo = (reg.id === "east_asia" && (sim.shocks.chipEmbargoTurns > 0 || sim.shocks.dualFlashpointTurns > 0))
        || (reg.id === "eurasia" && sim.shocks.dualFlashpointTurns > 0);
      const protoLabel = sim.config.protocol === "ai_clearinghouse_mwh_flop"
        ? "Multilateral Energy/Compute ATP (97% VAT)"
        : (sim.config.protocol === "bilateral_barter_swaps" ? "Bilateral Barter Swaps" : "Sovereign Fiat + Floating FX (82% VAT)");
      popup.innerHTML = `
        <div class="tp-head">
          <div>
            <span class="sic-badge">EXTERNAL TRADE BLOC</span>
            <div class="tp-title">${reg.name}</div>
          </div>
          <span class="status-pill ${embargo ? "red" : "green"}">${embargo ? "EMBARGO" : "OPEN"}</span>
        </div>
        <p class="tp-desc">AI-driven external sovereign trading partner connected via automated port &amp; clearing protocols.</p>
        <div class="tp-meta">
          <div>Key Exports: <b>${reg.supplies}</b></div>
          <div>Active Protocol: <b>${protoLabel}</b></div>
        </div>
      `;
      popup.classList.remove("hidden");
      positionPopupAtSvgPoint(reg.x, reg.y);
    }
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
    const n = sim.getNation();
    setKpi("kpi-debt", `${s.debtToGdp.toFixed(0)}%`, `Yield ${s.giltYield.toFixed(2)}%`,
      s.debtToGdp > Math.max(160, n.initDebtToGdp + 45) ? "bad" : (s.debtToGdp > Math.max(120, n.initDebtToGdp + 15) ? "warn" : "good"));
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
    const srcEl = document.getElementById("nation-source");
    if (srcEl && n.dataSource) srcEl.textContent = `Data: ${n.dataSource}`;
    document.getElementById("shock-storm").textContent = `⚡ ${n.stormName}`;

    const cet1Init = ((n.initCet1Bn / n.initRwaBn) * 100).toFixed(1);
    const swfTxt = (n.swfPctGdp || 0) >= 20 ? `SWF ${n.swfPctGdp}%` : `SWF ${n.swfPctGdp || 0}%`;
    const badges = [
      { txt: `Debt ${n.initDebtToGdp.toFixed(0)}%`, cls: n.initDebtToGdp > 140 ? "lo" : (n.initDebtToGdp < 65 ? "hi" : "") },
      { txt: `CET1 ${cet1Init}%`, cls: Number(cet1Init) >= 15.5 ? "hi" : (Number(cet1Init) <= 12.0 ? "lo" : "") },
      { txt: `HH Debt ${Math.round(n.hhDebtPctGdp || 64)}%`, cls: (n.hhDebtPctGdp || 64) >= 85 ? "lo" : ((n.hhDebtPctGdp || 64) <= 45 ? "hi" : "") },
      { txt: swfTxt, cls: (n.swfPctGdp || 0) >= 100 ? "hi" : "" },
      { txt: `Chips ${Math.round(n.chokepoints.CHIPS.dom * 100)}%`, cls: n.chokepoints.CHIPS.dom >= 0.50 ? "hi" : (n.chokepoints.CHIPS.dom === 0 ? "lo" : "") },
      { txt: `Mfg ${(n.gvaShares ? n.gvaShares.robotics_fab : 9).toFixed(0)}%`, cls: (n.gvaShares && n.gvaShares.robotics_fab >= 18) ? "hi" : "" },
    ];
    document.getElementById("nation-badges").innerHTML = badges.map(b => `<span class="nbadge ${b.cls}">${b.txt}</span>`).join("");
  }

  function renderPresetDesc(key = activePresetKey) {
    const el = document.getElementById("preset-desc");
    const p = window.AutoPlanetEngine.PRESETS[key];
    if (!el || !p) return;
    el.innerHTML = `<b>${p.name}</b>${p.desc || ""}`;
  }

  function syncControlsFromConfig() {
    syncNationHeader();
    renderPresetDesc(activePresetKey);
    const c = sim.config;
    document.getElementById("ctrl-auto").value = c.targetAuto;
    document.getElementById("val-auto").textContent = `${c.targetAuto}%`;
    document.getElementById("ctrl-infra").value = c.infra;
    document.getElementById("ctrl-targeted").checked = c.targeted;
    document.getElementById("ctrl-scrap").checked = c.scrap;
    document.getElementById("ctrl-accuracy").value = c.aiAccuracy ?? 99.0;
    document.getElementById("val-accuracy").textContent = `${(c.aiAccuracy ?? 99.0).toFixed(1)}%`;
    document.getElementById("ctrl-verify").value = c.aiVerify || "full_stack";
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
    document.getElementById("sc-subtitle").textContent = `Overall Sovereign Score: ${sc.total} / 100  •  Target Optimum: 94 / 100 (Grade S)`;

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
    endlessBtn.textContent = sim.endlessMode ? "∞ Resume Endless Mode" : "∞ Continue Endless Mode (Turn 61+)";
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
    activePresetKey = cfg.preset;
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
    const key = btn.getAttribute("data-preset");
    btn.addEventListener("mouseenter", () => renderPresetDesc(key));
    btn.addEventListener("mouseleave", () => renderPresetDesc(activePresetKey));
    btn.addEventListener("click", () => {
      stopPlay();
      closeScorecard();
      scorecardShownAt60 = false;
      activePresetKey = key;
      document.querySelectorAll(".preset-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      sim.applyPreset(key);
      syncControlsFromConfig();
      renderAll();
    });
  });

  function showLensPopup(lensKey, btnEl) {
    const popup = document.getElementById("shock-popup");
    const stage = document.querySelector(".center-stage");
    if (!popup || !stage || !btnEl) return;

    const defs = {
      uptime: {
        title: "Uptime & MRO Lens",
        badge: currentLens === "uptime" ? "ACTIVE" : "VIEW",
        desc: "Shows each district's live economic output (combining physical health, AI/human repair, chokepoints, and upstream Leontief dependencies) alongside its unrepaired MRO queue.",
        reads: "Big % = Live Output · Subtext = MRO Backlog %",
        scale: "Green ≥85% Healthy · Amber 60–84% Strained · Red <60% Critical",
      },
      automation: {
        title: "AI Automation % Lens",
        badge: currentLens === "automation" ? "ACTIVE" : "VIEW",
        desc: "Visualizes effective AI task share across every district alongside its residual human MRO staffing (H %), highlighting targeted skeleton crews and per-tile overrides.",
        reads: "Big % = Effective AI Share · Subtext = Human MRO %",
        scale: "Green ≥85% AI · Amber 60–84% AI · Red <60% AI",
      },
      chokepoint: {
        title: "Chokepoint Risk Lens",
        badge: currentLens === "chokepoint" ? "ACTIVE" : "VIEW",
        desc: "Maps each district to its critical import bottleneck (CHIPS, RARE_EARTH, GOES, APIS, or Local) and remaining stockpile months so you can spot embargo contagion paths.",
        reads: "Label = Critical Input · Subtext = Months of Reserve Left",
        scale: "Colored by live supply-chain health (Green ≥85% · Red <60%)",
      },
      corridor: {
        title: "Corridor Saturation Lens",
        badge: currentLens === "corridor" ? "ACTIVE" : "VIEW",
        desc: "Tracks urban bypass corridor saturation under Automated Scrap-and-Replace. Once legacy underground streets hit 100% Sat, dead un-swappable modules can no longer be bypassed.",
        reads: "Big % = Corridor Sat. · Subtext = Bypass Capacity (Cap)",
        scale: "Green ≤15% Full · Amber 16–40% Full · Red >40% Saturated",
      },
    };
    const info = defs[lensKey];
    if (!info) return;

    popup.className = "tile-popup shock-popup lens";
    popup.innerHTML = `
      <div class="tp-head">
        <div>
          <span class="sic-badge">MAP LENS</span>
          <div class="tp-title">${info.title}</div>
        </div>
        <span class="status-pill ${currentLens === lensKey ? "green" : "amber"}">${info.badge}</span>
      </div>
      <p class="tp-desc">${info.desc}</p>
      <div class="tp-meta">
        <div>Tile Readout: <b>${info.reads}</b></div>
        <div>Color Scale: <b>${info.scale}</b></div>
      </div>
      <div class="tp-hint">Click to switch hex map overlay</div>
    `;

    const sRect = stage.getBoundingClientRect();
    const bRect = btnEl.getBoundingClientRect();
    const pw = popup.offsetWidth || 305;
    let left = (bRect.left - sRect.left) + bRect.width / 2 - pw / 2;
    left = Math.max(10, Math.min(sRect.width - pw - 10, left));
    const top = (bRect.bottom - sRect.top) + 8;
    popup.style.left = `${left.toFixed(0)}px`;
    popup.style.top = `${top.toFixed(0)}px`;
  }

  document.querySelectorAll(".lens-btn").forEach(btn => {
    const lensKey = btn.getAttribute("data-lens");
    btn.addEventListener("mouseenter", () => showLensPopup(lensKey, btn));
    btn.addEventListener("mouseleave", hideShockPopup);
    btn.addEventListener("click", () => {
      document.querySelectorAll(".lens-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      currentLens = lensKey;
      renderAll();
      showLensPopup(lensKey, btn);
    });
  });

  // Policy Sliders & Toggles
  const sliderMap = [
    ["ctrl-auto", "val-auto", "targetAuto", "%"],
    ["ctrl-accuracy", "val-accuracy", "aiAccuracy", "%"],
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
      document.getElementById(valId).textContent = key === "aiAccuracy" ? `${v.toFixed(1)}${sfx}` : `${v}${sfx}`;
      renderAll();
    });
  }

  document.getElementById("ctrl-infra").addEventListener("change", e => { sim.config.infra = e.target.value; renderAll(); });
  document.getElementById("ctrl-targeted").addEventListener("change", e => { sim.config.targeted = e.target.checked; renderAll(); });
  document.getElementById("ctrl-scrap").addEventListener("change", e => { sim.config.scrap = e.target.checked; renderAll(); });
  document.getElementById("ctrl-verify").addEventListener("change", e => { sim.config.aiVerify = e.target.value; renderAll(); });
  document.getElementById("ctrl-bridge").addEventListener("change", e => { sim.config.bankBridge = e.target.checked; renderAll(); });
  document.getElementById("ctrl-protocol").addEventListener("change", e => { sim.config.protocol = e.target.value; renderAll(); });
  document.getElementById("ctrl-resilience").addEventListener("change", e => { sim.config.resilience = e.target.value; renderAll(); });

  // Shocks + Hover Description Popups
  function showShockPopup(shockType, btnEl) {
    const popup = document.getElementById("shock-popup");
    const stage = document.querySelector(".center-stage");
    if (!popup || !stage || !btnEl) return;

    const n = sim.getNation();
    const c = sim.config;
    const burnTxt = c.scrap ? "2.35× (Scrap-and-Replace)" : "1.0× (Repair/Modular)";
    const chipDom = Math.round(n.chokepoints.CHIPS.dom * 100);
    const minStock = Math.min(...Object.values(sim.chokepoints).map(cp => cp.stock));

    let badge = "DURATION: 2 QTRS (6 MO)";
    let pillCls = "amber";
    let title = `⚡ ${n.stormName}`;
    let desc = "Severe localized physical hazard surging unstructured field-repair (MRO) fault rates up to 5× across exposed grid, water, port, and agri tiles while cutting automated AI repair coverage by 28%.";
    let meta = [
      `Primary Targets: <b>HV Grid, Water Grid, Trade Port, Agri-Food</b>`,
      `Current MRO Staffing: <b>${c.targetAuto === 100 ? "0% Humans (High Risk)" : (c.targeted ? "Targeted Skeleton Crew" : "Untargeted")}</b>`,
      `Active Status: <b>${sim.shocks.stormTurns > 0 ? `ACTIVE (${sim.shocks.stormTurns} qtrs left)` : "Standby"}</b>`,
    ];
    let isDanger = false;

    if (shockType === "chips") {
      isDanger = true;
      badge = "DURATION: 8 QTRS (24 MO)";
      pillCls = "red";
      title = "🔥 Leading-Edge Chip Embargo";
      desc = "Cuts 95% of imported leading-edge AI GPUs and 2nm semiconductors across all external trade routes for 24 months, starving AI Compute, Finance, R&D, and automated ports once stockpiles drain.";
      meta = [
        `${n.shortName} Domestic CHIPS: <b>${chipDom}%</b> &bull; Reserve: <b>${sim.chokepoints.CHIPS.stock.toFixed(1)}m</b>`,
        `Hardware Burn Rate: <b>${burnTxt}</b>`,
        `Active Status: <b>${sim.shocks.chipEmbargoTurns > 0 ? `ACTIVE (${sim.shocks.chipEmbargoTurns} qtrs left)` : "Standby"}</b>`,
      ];
    } else if (shockType === "dual") {
      isDanger = true;
      badge = "DURATION: 8 QTRS (24 MO)";
      pillCls = "red";
      title = "⚠ Dual-Region Geopolitical Flashpoint";
      desc = "Simultaneous multi-front supply blockade cutting 90% of East Asia (CHIPS/GOES), 85% of Eurasia (RARE EARTH/APIS), and imposing 20% Allied rationing—plus a 15% FX settlement freeze without ATP.";
      meta = [
        `Lowest Reserve: <b>${minStock.toFixed(1)}m</b> &bull; Burn: <b>${burnTxt}</b>`,
        `Settlement Freeze Risk: <b>${c.protocol === "sovereign_fiat_fx" ? "15% (Legacy Fiat/FX)" : "2% (Protected)"}</b>`,
        `Active Status: <b>${sim.shocks.dualFlashpointTurns > 0 ? `ACTIVE (${sim.shocks.dualFlashpointTurns} qtrs left)` : "Standby"}</b>`,
      ];
    } else if (shockType === "cyber") {
      isDanger = true;
      badge = "DURATION: 2 QTRS (6 MO)";
      pillCls = "red";
      title = "🐛 Correlated AI Bug / Cyberattack";
      desc = "A faulty weight update, reasoning zero-day, or adversarial cyber exploit strikes deployed AI simultaneously—halting automated sectors, breaking un-interlocked hardware, and hitting bank CET1.";
      const vMode = c.aiVerify || "full_stack";
      const blastPct = vMode === "full_stack" ? "24% (4-Model Diverse)" : (vMode === "interlocks" ? "80% (Monoculture)" : "85% (Unconstrained)");
      const ilTxt = vMode === "monoculture" ? "None (Severe Physical Breakage!)" : "Active (Hardware Protected)";
      meta = [
        `Monoculture Blast Radius: <b>${blastPct}</b>`,
        `Physical Interlocks: <b>${ilTxt}</b>`,
        `Active Status: <b>${sim.shocks.cyberTurns > 0 ? `ACTIVE (${sim.shocks.cyberTurns} qtrs left)` : "Standby"}</b>`,
      ];
    }

    popup.className = `tile-popup shock-popup${isDanger ? " danger" : ""}`;
    popup.innerHTML = `
      <div class="tp-head">
        <div>
          <span class="sic-badge">EXTERNAL SHOCK</span>
          <div class="tp-title">${title}</div>
        </div>
        <span class="status-pill ${pillCls}">${badge}</span>
      </div>
      <p class="tp-desc">${desc}</p>
      <div class="tp-meta">${meta.map(m => `<div>${m}</div>`).join("")}</div>
      <div class="tp-hint">Click button to inject this shock immediately</div>
    `;

    const sRect = stage.getBoundingClientRect();
    const bRect = btnEl.getBoundingClientRect();
    const pw = popup.offsetWidth || 305;
    let left = (bRect.left - sRect.left) + bRect.width / 2 - pw / 2;
    left = Math.max(10, Math.min(sRect.width - pw - 10, left));
    const top = (bRect.bottom - sRect.top) + 8;
    popup.style.left = `${left.toFixed(0)}px`;
    popup.style.top = `${top.toFixed(0)}px`;
  }

  function hideShockPopup() {
    const popup = document.getElementById("shock-popup");
    if (popup) popup.classList.add("hidden");
  }

  document.querySelectorAll(".shock-btn").forEach(btn => {
    const st = btn.getAttribute("data-shock");
    btn.addEventListener("mouseenter", () => showShockPopup(st, btn));
    btn.addEventListener("mouseleave", hideShockPopup);
    btn.addEventListener("click", () => {
      sim.injectShock(st);
      renderAll();
      showShockPopup(st, btn);
    });
  });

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
    activePresetKey = urlPreset;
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
  const urlPopup = params.get("popup");
  if (urlPopup) {
    hoveredKind = "tile";
    hoveredId = urlPopup;
  }
  syncControlsFromConfig();
  renderAll();
  if (params.get("lens_popup")) {
    const lk = params.get("lens_popup");
    const btn = document.querySelector(`.lens-btn[data-lens="${lk}"]`);
    if (btn) showLensPopup(lk, btn);
  }
  if (params.get("shock_popup")) {
    const st = params.get("shock_popup");
    const btn = document.getElementById(`shock-${st}`);
    if (btn) showShockPopup(st, btn);
  }
  if (params.get("guide") === "1") {
    openGuide();
  } else if (params.get("scorecard") === "1" || urlTurns >= sim.maxTurns) {
    scorecardShownAt60 = urlTurns >= sim.maxTurns;
    openScorecard();
  }
})();
