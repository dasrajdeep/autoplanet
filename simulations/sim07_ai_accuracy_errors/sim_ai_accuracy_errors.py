"""
AutoPlanet Simulation 7: AI Operational Accuracy, Physical Breakage ("AI Breaking Things"),
Correlated Monoculture Cyber/Bug Outages & The Verification Bottleneck
===========================================================================================
Zero-dependency Python 3.11 quantitative model (10-year monthly stock-flow, 120 months).

Empirical calibration anchors:
- 2024 CrowdStrike Falcon outage (~8.5M endpoints simultaneously offline, ~$5-10B losses) ->
  correlated software monoculture blast radius.
- 2012 Knight Capital deployment bug ($440M loss in 45 min) -> automated financial execution error.
- Avionics / Nuclear DO-178C & SIL-4 hardware interlocks + dissimilar redundancy -> ~2.0-3.5%
  compute/CapEx overhead to suppress physical breakage by 85-92% and monoculture blast by ~75%.
- Industrial perception/manipulation error rates (1-5% unstructured -> 0.1-0.5% structured) ->
  uncorrected AI errors generate NEW physical MRO faults, scrap, and equipment damage.

Three Experiments:
  7A: AI Operational Accuracy Phase Transition (90.0% -> 99.95%) across 4 governance/safety stacks
  7B: Correlated "AI CrowdStrike" Zero-Day / Bad Weight-Update Shock (Month 36)
  7C: Verification Overhead Frontier (Human Audit Crew % x Formal Verification Overhead %)
"""

import csv
import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).parent / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)


# 6 Representative UK-archetype macro-sectors (sum GVA = 1.00)
SECTORS = [
    # id, name, gva, base_mro_hazard_mo, ai_mro_cov, phys_break_sens, fin_sens, deps
    ("energy_water", "Energy & Water Grid",   0.04, 0.075, 0.53, 1.45, 0.10, ["digital_ai"]),
    ("mfg_build",    "Mfg & Construction",    0.16, 0.095, 0.71, 1.35, 0.15, ["energy_water", "logistics"]),
    ("logistics",    "Logistics & Ports",     0.10, 0.088, 0.76, 1.25, 0.15, ["energy_water", "digital_ai"]),
    ("digital_ai",   "AI Compute & Cloud",    0.15, 0.068, 0.92, 0.55, 0.30, ["energy_water"]),
    ("finance_re",   "Finance & Real Estate", 0.25, 0.048, 0.85, 0.30, 1.60, ["digital_ai", "energy_water"]),
    ("care_gov",     "Health, Care & Gov",    0.30, 0.055, 0.70, 0.85, 0.45, ["energy_water", "digital_ai", "logistics"]),
]

ARCHITECTURES = {
    "unconstrained_monoculture": {
        "label": "1. Unconstrained Monoculture (3% MRO)",
        "color": "#f43f5e",
        "scrap": False,
        "human_mro_frac": 1.0,       # 3% targeted MRO crew
        "interlock_block": 0.05,     # minimal physical interlocks
        "monoculture_share": 0.85,   # single dominant model vendor
        "diversity_catch": 0.00,     # no multi-model voting
        "audit_crew_pct": 0.00,      # 0% human auditors
        "verify_capex": 0.000,       # 0% verification overhead
    },
    "scrap_monoculture": {
        "label": "2. Scrap-and-Replace Monoculture (0% H)",
        "color": "#f59e0b",
        "scrap": True,
        "human_mro_frac": 0.0,       # 0% human MRO
        "interlock_block": 0.10,
        "monoculture_share": 0.85,
        "diversity_catch": 0.00,
        "audit_crew_pct": 0.00,
        "verify_capex": 0.000,
    },
    "interlocks_only": {
        "label": "3. Hardware Interlocks + 3% MRO",
        "color": "#38bdf8",
        "scrap": False,
        "human_mro_frac": 1.0,
        "interlock_block": 0.82,     # deterministic SCADA/SIL-4 interlocks stop most physical breakage
        "monoculture_share": 0.80,   # still vulnerable to correlated cyber/bug outage
        "diversity_catch": 0.15,
        "audit_crew_pct": 0.50,
        "verify_capex": 0.015,       # 1.5% CapEx overhead
    },
    "full_verification": {
        "label": "4. Full Verification Stack (Interlocks + Multi-Model + 1.5% Auditors)",
        "color": "#10b981",
        "scrap": False,
        "human_mro_frac": 1.0,
        "interlock_block": 0.90,     # hard physical interlocks
        "monoculture_share": 0.24,   # 4 independent model architectures
        "diversity_catch": 0.72,     # ensemble disagreement catches silent errors
        "audit_crew_pct": 1.50,      # 1.5% human verification & red-team stewards
        "verify_capex": 0.030,       # 3.0% compute + formal verification overhead
    },
}


def run_scenario(
    arch_cfg: dict,
    ai_accuracy: float = 0.99,
    cyber_shock_month: int | None = None,
    months: int = 120,
) -> dict:
    """Run a 10-year monthly coupled AI-error, physical-breakage, banking, and legitimacy simulation."""
    raw_err = max(0.0, 1.0 - ai_accuracy)
    interlock = arch_cfg["interlock_block"]
    div_catch = arch_cfg["diversity_catch"]
    audit_pct = arch_cfg["audit_crew_pct"]
    mono_share = arch_cfg["monoculture_share"]
    is_scrap = arch_cfg["scrap"]
    h_mro_frac = arch_cfg["human_mro_frac"]
    verify_capex = arch_cfg["verify_capex"]

    # Audit crew catches silent operational/financial errors with diminishing returns
    audit_catch = 1.0 - math.exp(-1.15 * audit_pct)
    # Effective undetected software/reasoning error rate
    eff_soft_err = raw_err * (1.0 - div_catch) * (1.0 - 0.65 * audit_catch)
    # Effective physical-breakage error rate (mitigated strongly by hardware interlocks + ensemble voting)
    eff_phys_err = raw_err * (1.0 - interlock) * (1.0 - div_catch) * (1.0 - 0.35 * audit_catch)

    # Sector state: healthy fraction [0, 1], mro_backlog [0, 1]
    state = {s[0]: {"healthy": 1.0, "backlog": 0.0, "out": 1.0} for s in SECTORS}

    cet1_bn = 470.0
    rwa_bn = 3120.0
    legitimacy = 88.0

    gross_series = []
    net_series = []
    ai_fault_share_series = []
    cet1_series = []
    legit_series = []

    tot_nat_faults = 0.0
    tot_ai_faults = 0.0
    tot_capex_share = 0.0

    for m in range(months):
        # Correlated "AI CrowdStrike" zero-day / bad weight update shock (2-month acute window)
        shock_active = cyber_shock_month is not None and (cyber_shock_month <= m < cyber_shock_month + 2)
        shock_hit = mono_share * (0.78 if shock_active else 0.0)
        # Hardware interlocks prevent a bad OTA update from physically destroying grids/factories
        shock_phys_burst = shock_hit * 0.28 * (1.0 - interlock)

        month_nat = 0.0
        month_ai = 0.0
        month_scrap_capex = 0.0

        for sid, _name, gva, base_haz, ai_mro_cov, phys_sens, fin_sens, deps in SECTORS:
            st = state[sid]
            stress = 1.0 + 0.55 * (1.0 - st["healthy"])

            # 1. Natural wear-and-tear faults
            nat_fail = min(0.30, st["healthy"] * base_haz * stress)

            # 2. AI-Induced Physical Breakage ("AI breaking things")
            # Every 1% of undetected physical error creates ~0.065 monthly breakage faults on sensitive physical sectors!
            ai_break_rate = (eff_phys_err * 6.8 * phys_sens) + (shock_phys_burst * phys_sens)
            ai_fail = min(0.45, st["healthy"] * ai_break_rate)

            total_fail = min(st["healthy"], nat_fail + ai_fail)
            st["healthy"] = max(0.0, st["healthy"] - total_fail)

            month_nat += nat_fail * gva
            month_ai += ai_fail * gva

            # AI self-repair degrades during a correlated cyber/model outage or high error rate
            ai_mro_eff = ai_mro_cov * (1.0 - 0.80 * shock_hit) * max(0.35, 1.0 - 3.5 * eff_soft_err)
            ai_rep = total_fail * ai_mro_eff
            non_ai = total_fail - ai_rep
            st["healthy"] = min(1.0, st["healthy"] + ai_rep)

            if is_scrap:
                # Automated Scrap-and-Replace (Greenfield Robot-Native, 99.2% swappable, matching Sim 2)
                swap_eff = 0.992 * (1.0 - 0.75 * shock_hit)
                swapped = non_ai * swap_eff
                st["healthy"] = min(1.0, st["healthy"] + swapped)
                st["backlog"] += (non_ai - swapped)
                # Scrap tax grows directly with AI-induced breakage!
                month_scrap_capex += swapped * gva * 5.2
            else:
                st["backlog"] += non_ai
                # 3% targeted human MRO crew sized for ~1.45x natural non-AI faults (1.9x wrench time)
                human_cap = base_haz * (1.0 - ai_mro_cov) * 1.55 * h_mro_frac
                h_rep = min(st["backlog"], human_cap)
                st["backlog"] = max(0.0, st["backlog"] - h_rep)
                st["healthy"] = min(1.0, st["healthy"] + h_rep)

            # Upstream Leontief dependency contagion
            dep_f = 1.0
            for d in deps:
                dep_f = min(dep_f, 0.22 + 0.78 * state[d]["out"])

            # Direct output loss from silent AI misallocation/rework + active cyber outage
            soft_waste = min(0.55, eff_soft_err * (2.6 + 1.4 * fin_sens))
            cyber_down = shock_hit * (0.65 if sid in ("digital_ai", "finance_re", "logistics") else 0.42)
            st["out"] = max(0.02, min(1.0, st["healthy"] * dep_f * (1.0 - soft_waste) * (1.0 - cyber_down)))

        gross_gdp = sum(state[s[0]]["out"] * s[2] for s in SECTORS) * 100.0
        base_capex = 0.184 if not is_scrap else 0.365
        # Extra rework & repair CapEx from AI breaking things
        ai_damage_capex = min(0.28, month_ai * 2.4 + month_scrap_capex)
        capex_share = min(0.75, base_capex + verify_capex + ai_damage_capex)
        # Normalize Net GDP so baseline 100 Gross at 18.4% CapEx -> 100.0 Net GDP
        net_gdp = gross_gdp * (1.0 - capex_share) / (1.0 - 0.184)

        # Banking CET1 impact from undetected automated financial errors + correlated cyber outages
        # Baseline UK bank monthly pre-provision profit ~£2.6B; undetected AI finance errors cause operational & credit losses
        pre_prov = 2.6 * (gross_gdp / 100.0)
        ai_fin_loss = (eff_soft_err * 380.0) + (shock_hit * 48.0 * (1.0 - 0.55 * audit_catch))
        net_bank = pre_prov - ai_fin_loss
        if net_bank > 0 and (cet1_bn / rwa_bn) > 0.145:
            cet1_bn += net_bank * 0.20
        else:
            cet1_bn = max(-312.0, cet1_bn + net_bank)
        cet1_ratio = (cet1_bn / rwa_bn) * 100.0

        # Public Legitimacy erodes when AI breaks physical services, harms patients, or crashes banks
        err_trust_hit = eff_soft_err * 420.0 + month_ai * 160.0 + shock_hit * 28.0
        tgt_legit = max(12.0, min(93.0, 91.5 - err_trust_hit - max(0.0, (90.0 - gross_gdp) * 0.75)))
        legitimacy += (tgt_legit - legitimacy) * 0.18

        tot_nat_faults += month_nat
        tot_ai_faults += month_ai
        tot_capex_share += capex_share

        gross_series.append(gross_gdp)
        net_series.append(net_gdp)
        ai_fault_share_series.append((month_ai / max(1e-6, month_nat + month_ai)) * 100.0)
        cet1_series.append(cet1_ratio)
        legit_series.append(legitimacy)

    # Trailing 12-month steady-state averages (Year 10)
    yr10_gross = sum(gross_series[-12:]) / 12.0
    yr10_net = sum(net_series[-12:]) / 12.0
    min_gross = min(gross_series)
    min_net = min(net_series)
    min_cet1 = min(cet1_series)
    end_legit = sum(legit_series[-12:]) / 12.0
    avg_capex = (tot_capex_share / months) * 100.0
    ai_fault_pct = (tot_ai_faults / max(1e-6, tot_nat_faults + tot_ai_faults)) * 100.0
    # Cumulative output lost during 24-mo cyber shock window, in % of 1 Annual GDP (matching Sim 4)
    shock_gdp_yr_lost = 0.0
    if cyber_shock_month is not None:
        pre = sum(gross_series[cyber_shock_month - 6 : cyber_shock_month]) / 6.0
        for mm in range(cyber_shock_month, min(months, cyber_shock_month + 24)):
            shock_gdp_yr_lost += max(0.0, pre - gross_series[mm]) / 12.0

    return {
        "yr10_gross": round(yr10_gross, 2),
        "yr10_net": round(yr10_net, 2),
        "min_gross": round(min_gross, 2),
        "min_net": round(min_net, 2),
        "min_cet1": round(min_cet1, 2),
        "end_legit": round(end_legit, 2),
        "avg_capex_pct": round(avg_capex, 2),
        "ai_fault_share_pct": round(ai_fault_pct, 2),
        "shock_gdp_yr_lost": round(shock_gdp_yr_lost, 2),
        "gross_series": gross_series,
        "net_series": net_series,
        "cet1_series": cet1_series,
    }


def write_svg_chart1(exp7a: dict):
    """Chart 1: AI Accuracy Phase Transition — Year-10 Net GDP vs AI Operational Accuracy."""
    W, H = 900, 480
    ml, mr, mt, mb = 78, 36, 68, 74
    pw, ph = W - ml - mr, H - mt - mb
    accs = exp7a["accuracies"]
    # Non-linear x positions so 90 -> 99.95 spreads cleanly
    x_pos = [ml + (i / (len(accs) - 1)) * pw for i in range(len(accs))]
    sy = lambda v: mt + ph - (max(0.0, min(105.0, v)) / 105.0) * ph

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect width="{W}" height="{H}" fill="#0b1222"/>',
        f'<text x="{W/2}" y="30" text-anchor="middle" fill="#f8fafc" font-family="Segoe UI,sans-serif" font-size="18" font-weight="700">Simulation 7A: The AI Breakage Cliff — Net GDP vs. AI Operational Accuracy</text>',
        f'<text x="{W/2}" y="51" text-anchor="middle" fill="#94a3b8" font-family="Segoe UI,sans-serif" font-size="12">When AI breaks physical infrastructure, raw accuracy &lt;98.5% overwhelms a 3% human MRO crew unless hardware interlocks &amp; verification exist</text>',
    ]
    # Grid
    for yv in [0, 20, 40, 60, 80, 100]:
        y = sy(yv)
        lines.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{W-mr}" y2="{y:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lines.append(f'<text x="{ml-10}" y="{y+4:.1f}" text-anchor="end" fill="#94a3b8" font-family="Segoe UI,sans-serif" font-size="11">{yv}%</text>')
    for i, a in enumerate(accs):
        x = x_pos[i]
        lines.append(f'<line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{mt+ph}" stroke="#1e293b" stroke-width="1" stroke-dasharray="3,4"/>')
        lines.append(f'<text x="{x:.1f}" y="{mt+ph+20}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI,sans-serif" font-size="11">{a*100:.2f}%</text>')

    lines.append(f'<text x="{ml + pw/2}" y="{H-18}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI,sans-serif" font-size="12" font-weight="600">Raw AI Operational Accuracy (% of Actions Without Error)</text>')
    lines.append(f'<text x="22" y="{mt+ph/2}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI,sans-serif" font-size="12" font-weight="600" transform="rotate(-90 22 {mt+ph/2})">Year-10 Net GDP (% of Ideal Baseline)</text>')

    # Series
    for aid, acfg in ARCHITECTURES.items():
        vals = [exp7a["rows"][aid][f"{a:.4f}"]["yr10_net"] for a in accs]
        pts = " ".join(f"{x_pos[i]:.1f},{sy(vals[i]):.1f}" for i in range(len(accs)))
        lines.append(f'<polyline fill="none" stroke="{acfg["color"]}" stroke-width="3" points="{pts}"/>')
        for i, v in enumerate(vals):
            lines.append(f'<circle cx="{x_pos[i]:.1f}" cy="{sy(v):.1f}" r="4.2" fill="{acfg["color"]}" stroke="#0b1222" stroke-width="1.5"/>')

    # Legend box (top-left inside chart)
    lx, ly = ml + 14, mt + 10
    lines.append(f'<rect x="{lx}" y="{ly}" width="415" height="92" rx="7" fill="#0f172a" fill-opacity="0.92" stroke="#334155"/>')
    for idx, (aid, acfg) in enumerate(ARCHITECTURES.items()):
        yy = ly + 20 + idx * 20
        lines.append(f'<line x1="{lx+12}" y1="{yy-4}" x2="{lx+34}" y2="{yy-4}" stroke="{acfg["color"]}" stroke-width="3"/>')
        lines.append(f'<text x="{lx+42}" y="{yy}" fill="#e2e8f0" font-family="Segoe UI,sans-serif" font-size="11.5">{acfg["label"]}</text>')

    lines.append("</svg>")
    (OUT_DIR / "chart1_accuracy_breakage_cliff.svg").write_text("\n".join(lines), encoding="utf-8")


def write_svg_chart2(exp7b: dict):
    """Chart 2: Correlated 'AI CrowdStrike' Zero-Day Cyber/Model Outage at Month 36."""
    W, H = 900, 480
    ml, mr, mt, mb = 78, 36, 68, 70
    pw, ph = W - ml - mr, H - mt - mb
    # Plot Months 24 to 72 (Years 2 to 6) around Month 36 shock
    m0, m1 = 24, 72
    sx = lambda m: ml + ((m - m0) / (m1 - m0)) * pw
    sy = lambda v: mt + ph - (max(0.0, min(105.0, v)) / 105.0) * ph

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect width="{W}" height="{H}" fill="#0b1222"/>',
        f'<text x="{W/2}" y="30" text-anchor="middle" fill="#f8fafc" font-family="Segoe UI,sans-serif" font-size="18" font-weight="700">Simulation 7B: Correlated "AI CrowdStrike" Zero-Day Outage (99.0% Accuracy)</text>',
        f'<text x="{W/2}" y="51" text-anchor="middle" fill="#94a3b8" font-family="Segoe UI,sans-serif" font-size="12">Month 36 faulty weight update / cyber exploit hits monoculture (85% share) vs. 4-model diverse verified stack (24% share)</text>',
    ]
    # Shock shaded band
    lines.append(f'<rect x="{sx(36):.1f}" y="{mt}" width="{sx(38)-sx(36):.1f}" height="{ph}" fill="#f43f5e" fill-opacity="0.18"/>')
    lines.append(f'<text x="{sx(37):.1f}" y="{mt+16}" text-anchor="middle" fill="#fda4af" font-family="Segoe UI,sans-serif" font-size="10.5" font-weight="700">ZERO-DAY</text>')

    for yv in [0, 20, 40, 60, 80, 100]:
        y = sy(yv)
        lines.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{W-mr}" y2="{y:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lines.append(f'<text x="{ml-10}" y="{y+4:.1f}" text-anchor="end" fill="#94a3b8" font-family="Segoe UI,sans-serif" font-size="11">{yv}%</text>')
    for mo in range(m0, m1 + 1, 6):
        x = sx(mo)
        lines.append(f'<line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{mt+ph}" stroke="#1e293b" stroke-width="1" stroke-dasharray="3,4"/>')
        lines.append(f'<text x="{x:.1f}" y="{mt+ph+20}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI,sans-serif" font-size="11">Yr {mo/12:.1f}</text>')

    lines.append(f'<text x="{ml+pw/2}" y="{H-18}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI,sans-serif" font-size="12" font-weight="600">Simulation Timeline (Shock Injected at Year 3.0)</text>')
    lines.append(f'<text x="22" y="{mt+ph/2}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI,sans-serif" font-size="12" font-weight="600" transform="rotate(-90 22 {mt+ph/2})">Gross Economic Output (% Baseline)</text>')

    for aid, acfg in ARCHITECTURES.items():
        series = exp7b[aid]["gross_series"]
        pts = " ".join(f"{sx(m):.1f},{sy(series[m]):.1f}" for m in range(m0, m1 + 1))
        lines.append(f'<polyline fill="none" stroke="{acfg["color"]}" stroke-width="3" points="{pts}"/>')
        tr = exp7b[aid]["min_gross"]
        lost = exp7b[aid]["shock_gdp_yr_lost"]
        # Annotate trough
        m_min = min(range(36, 46), key=lambda k: series[k])
        lines.append(f'<circle cx="{sx(m_min):.1f}" cy="{sy(series[m_min]):.1f}" r="4.5" fill="{acfg["color"]}" stroke="#fff" stroke-width="1.2"/>')

    lx, ly = W - mr - 410, mt + ph - 102
    lines.append(f'<rect x="{lx}" y="{ly}" width="402" height="94" rx="7" fill="#0f172a" fill-opacity="0.93" stroke="#334155"/>')
    for idx, (aid, acfg) in enumerate(ARCHITECTURES.items()):
        yy = ly + 20 + idx * 20
        tr = exp7b[aid]["min_gross"]
        cet = exp7b[aid]["min_cet1"]
        lines.append(f'<line x1="{lx+10}" y1="{yy-4}" x2="{lx+30}" y2="{yy-4}" stroke="{acfg["color"]}" stroke-width="3"/>')
        lines.append(f'<text x="{lx+36}" y="{yy}" fill="#e2e8f0" font-family="Segoe UI,sans-serif" font-size="10.8">{acfg["label"].split(" (")[0]} — Trough {tr:.1f}% | Min CET1 {cet:.1f}%</text>')

    lines.append("</svg>")
    (OUT_DIR / "chart2_monoculture_cyber_shock.svg").write_text("\n".join(lines), encoding="utf-8")


def write_svg_chart3(exp7c: dict):
    """Chart 3: Verification Frontier — Net GDP vs Human Audit & Verification Stack across AI accuracies."""
    W, H = 900, 480
    ml, mr, mt, mb = 78, 36, 68, 72
    pw, ph = W - ml - mr, H - mt - mb
    audits = exp7c["audits"]
    sx = lambda v: ml + (v / max(audits)) * pw
    sy = lambda v: mt + ph - (max(20.0, min(102.0, v)) - 20.0) / 82.0 * ph

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        f'<rect width="{W}" height="{H}" fill="#0b1222"/>',
        f'<text x="{W/2}" y="30" text-anchor="middle" fill="#f8fafc" font-family="Segoe UI,sans-serif" font-size="18" font-weight="700">Simulation 7C: The Verification Bottleneck — Human Auditors vs. Net GDP</text>',
        f'<text x="{W/2}" y="51" text-anchor="middle" fill="#94a3b8" font-family="Segoe UI,sans-serif" font-size="12">With hardware interlocks + multi-model diversity (3% CapEx), 1.0–1.5% human verification stewards unlock peak Net GDP &amp; Bank Solvency</text>',
    ]
    for yv in [20, 40, 60, 80, 100]:
        y = sy(yv)
        lines.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{W-mr}" y2="{y:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lines.append(f'<text x="{ml-10}" y="{y+4:.1f}" text-anchor="end" fill="#94a3b8" font-family="Segoe UI,sans-serif" font-size="11">{yv}%</text>')
    for a in audits:
        x = sx(a)
        lines.append(f'<line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{mt+ph}" stroke="#1e293b" stroke-width="1" stroke-dasharray="3,4"/>')
        lines.append(f'<text x="{x:.1f}" y="{mt+ph+20}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI,sans-serif" font-size="11">{a:.1f}%</text>')

    lines.append(f'<text x="{ml+pw/2}" y="{H-18}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI,sans-serif" font-size="12" font-weight="600">Human Verification &amp; Red-Team Audit Stewards (% of Workforce)</text>')
    lines.append(f'<text x="22" y="{mt+ph/2}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI,sans-serif" font-size="12" font-weight="600" transform="rotate(-90 22 {mt+ph/2})">Year-10 Net GDP (% Baseline, Net of Audit Wage &amp; Compute Overhead)</text>')

    acc_meta = [
        ("0.995", "99.5% Raw AI Accuracy (Frontier Verified)", "#10b981"),
        ("0.980", "98.0% Raw AI Accuracy (Strong Production)", "#38bdf8"),
        ("0.950", "95.0% Raw AI Accuracy (Fallible General AI)", "#f59e0b"),
        ("0.920", "92.0% Raw AI Accuracy (Noisy Unconstrained)", "#f43f5e"),
    ]
    for key, lbl, col in acc_meta:
        vals = exp7c["curves"][key]
        pts = " ".join(f"{sx(audits[i]):.1f},{sy(vals[i]):.1f}" for i in range(len(audits)))
        lines.append(f'<polyline fill="none" stroke="{col}" stroke-width="3" points="{pts}"/>')
        for i, v in enumerate(vals):
            lines.append(f'<circle cx="{sx(audits[i]):.1f}" cy="{sy(v):.1f}" r="4.2" fill="{col}" stroke="#0b1222" stroke-width="1.5"/>')

    lx, ly = W - mr - 365, mt + ph - 102
    lines.append(f'<rect x="{lx}" y="{ly}" width="356" height="94" rx="7" fill="#0f172a" fill-opacity="0.93" stroke="#334155"/>')
    for idx, (_k, lbl, col) in enumerate(acc_meta):
        yy = ly + 20 + idx * 20
        lines.append(f'<line x1="{lx+12}" y1="{yy-4}" x2="{lx+34}" y2="{yy-4}" stroke="{col}" stroke-width="3"/>')
        lines.append(f'<text x="{lx+42}" y="{yy}" fill="#e2e8f0" font-family="Segoe UI,sans-serif" font-size="11.2">{lbl}</text>')

    lines.append("</svg>")
    (OUT_DIR / "chart3_verification_frontier.svg").write_text("\n".join(lines), encoding="utf-8")


def main():
    # Experiment 7A: AI Accuracy Phase Transition
    accuracies = [0.90, 0.92, 0.94, 0.96, 0.975, 0.985, 0.99, 0.995, 0.999]
    exp7a = {"accuracies": accuracies, "rows": {aid: {} for aid in ARCHITECTURES}}
    csv_rows = []
    print("=== EXPERIMENT 7A: AI ACCURACY PHASE TRANSITION (YEAR-10 NET GDP / AI FAULT SHARE / MIN CET1) ===")
    for aid, acfg in ARCHITECTURES.items():
        print(f"\n[{acfg['label']}]")
        for a in accuracies:
            r = run_scenario(acfg, ai_accuracy=a, cyber_shock_month=None)
            exp7a["rows"][aid][f"{a:.4f}"] = {k: v for k, v in r.items() if not k.endswith("_series")}
            csv_rows.append({
                "architecture": aid, "accuracy_pct": round(a * 100, 2),
                "yr10_gross": r["yr10_gross"], "yr10_net": r["yr10_net"],
                "ai_fault_share_pct": r["ai_fault_share_pct"], "avg_capex_pct": r["avg_capex_pct"],
                "min_cet1": r["min_cet1"], "end_legit": r["end_legit"],
            })
            if a in (0.92, 0.96, 0.985, 0.99, 0.999):
                print(
                    f"  Acc {a*100:5.2f}% | Gross:{r['yr10_gross']:5.1f} Net:{r['yr10_net']:5.1f}% | "
                    f"AI-Broken Faults:{r['ai_fault_share_pct']:4.1f}% | CapEx:{r['avg_capex_pct']:4.1f}% | "
                    f"MinCET1:{r['min_cet1']:5.1f}% | Legit:{r['end_legit']:4.1f}"
                )

    with (OUT_DIR / "exp7a_accuracy_sweep.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(csv_rows[0].keys()))
        w.writeheader()
        w.writerows(csv_rows)

    # Experiment 7B: Correlated "AI CrowdStrike" Cyber/Model Outage at Month 36 (at 99.0% accuracy)
    print("\n=== EXPERIMENT 7B: CORRELATED 'AI CROWDSTRIKE' ZERO-DAY OUTAGE (MONTH 36, 99.0% ACC) ===")
    exp7b = {}
    for aid, acfg in ARCHITECTURES.items():
        r = run_scenario(acfg, ai_accuracy=0.99, cyber_shock_month=36)
        exp7b[aid] = r
        print(
            f"  {acfg['label']:65s} | Trough Gross:{r['min_gross']:5.1f}% | Lost:%GDP-Yr {r['shock_gdp_yr_lost']:5.1f}% | "
            f"MinCET1:{r['min_cet1']:5.1f}% | Yr10 Net:{r['yr10_net']:5.1f}%"
        )

    # Experiment 7C: Verification Overhead Frontier (Audit Crew % vs Net GDP net of audit wage cost)
    print("\n=== EXPERIMENT 7C: VERIFICATION FRONTIER (AUDIT STEWARD % WITH INTERLOCKS + MULTI-MODEL) ===")
    audits = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0]
    exp7c = {"audits": audits, "curves": {}}
    base_v = dict(ARCHITECTURES["full_verification"])
    for acc_str in ["0.995", "0.980", "0.950", "0.920"]:
        a = float(acc_str)
        vals = []
        for au in audits:
            cfg = dict(base_v, audit_crew_pct=au, verify_capex=0.025 + 0.008 * au)
            r = run_scenario(cfg, ai_accuracy=a, cyber_shock_month=36)
            vals.append(r["yr10_net"])
        exp7c["curves"][acc_str] = vals
        best_idx = max(range(len(audits)), key=lambda i: vals[i])
        print(f"  Raw Acc {a*100:5.1f}% => Best Audit Crew: {audits[best_idx]:.1f}% (Yr10 Net GDP: {vals[best_idx]:.1f}% vs 0% Audit: {vals[0]:.1f}%)")

    summary = {
        "exp7a": exp7a,
        "exp7b": {k: {kk: vv for kk, vv in v.items() if not kk.endswith("_series")} for k, v in exp7b.items()},
        "exp7c": exp7c,
    }
    (OUT_DIR / "sim07_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    write_svg_chart1(exp7a)
    write_svg_chart2(exp7b)
    write_svg_chart3(exp7c)
    print("\nSaved CSV, JSON, and 3 SVG charts to", OUT_DIR)


if __name__ == "__main__":
    main()
