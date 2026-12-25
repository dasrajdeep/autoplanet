"""
AutoPlanet — Simulation 6: The Voluntary Human-Authenticity Economy,
Unpaid Care Dividend & Sovereign Democratic Legitimacy (SIC I, O, P, Q, R, S, T)
=================================================================================
Completes the full 20-industry UK SIC 2007 coverage of AutoPlanet by quantifying
the non-technical preference, care, legal-liability, and democratic-legitimacy
dynamics of a post-labor sovereign economy (2026 -> 2041, 60 quarters).

Empirical UK Calibration (ONS):
  - Baseline UK disposable-income Gini coefficient: 0.35 (35%)
  - ONS Household Satellite Account (SIC T unpaid work): £1,550B (~52% UK GDP):
      * Domestic transport & chores (automatable): ~£550B
      * Unpaid childcare (~£380B) & adult/elder care (~£185B+) + kinship/civic: ~£1,000B
  - Paid Authenticity & Sovereign Sectors baseline employment (~35% UK workforce):
      Health/Care (Q), Education (P), Hospitality (I), Arts/Sport (R),
      Personal/Civic (S), Public Admin/Defence/Justice (O).
  - Coupled directly to Simulations 1-5:
      * Technical MRO minimum: 3.0% workforce (Sim 1-2)
      * Three-Layer Hybrid RCLS: 125.4 vs Laissez-Faire 26.8 (Sim 3)
      * HMRC payroll-tax leverage drops 56.4% -> ~5% as wages vanish (Sim 3)

Experiments:
  6A. 5 Complete Societal Architectures Head-to-Head (15-Year Transition):
        1. laissez_faire_oligarchy     (Sim 3 Policy 1 + unverified AI slop + robot policing)
        2. paternalistic_state_ai      (State command + revocable UBI + weak citizen ownership)
        3. zero_human_technocracy      (0% human stewards in courts/defense/policing + high UBI)
        4. hybrid_passive_consumer     (Sim 3 Hybrid + Bank Bridge, NO Proof-of-Humanity/Civic locks)
        5. constitutional_ai_republic  (Full AutoPlanet Optimum: Hybrid + Inalienable SWF + PoH + Brakes)
  6B. The "Chess Paradox" Sweep: Proof-of-Humanity Verification (0%->100%) x Origin Preference.
  6C. Inversion of "No Taxation Without Representation": Payroll Tax Erosion vs Constitutional Equity Locks.
"""

from __future__ import annotations

import csv
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

OUT_DIR = Path(__file__).resolve().parent / "outputs"


@dataclass
class SocietySpec:
    id: str
    name: str
    # Macro & Technical anchors coupled from Simulations 1-5:
    yr15_rcls_97: float               # Real Citizen Living Standard of 97% (2026 = 100)
    yr15_real_gdp: float              # Real GDP index (2026 = 100)
    essential_mro_pct: float          # % of workforce retained in technical MRO (3.0% vs 0.0%)
    sovereign_stewards_pct: float     # % of workforce in human courts/policing/defense/fiduciary (0.0 - 1.5%)
    inalienable_swf_ownership: float  # 0..1 degree of individual, non-revocable citizen equity ownership
    constitutional_assembly: float    # 0..1 binding human citizen oversight over AI objective weights
    human_command_brakes: float       # 0..1 human-in-the-loop brakes on policing/lethal/nuclear force
    strict_liability_bonding: float   # 0..1 mandatory capital-bonded legal liability for autonomous AI firms
    proof_of_humanity_trust: float    # 0..1 verified provenance & physical-venue protection for human origin
    origin_preference_strength: float # 0..1 cultural weight citizens place on authentic human presence
    civic_commons_invest: float       # 0..1 investment in local civic clubs, care networks & third places
    state_redistribution: float = 0.0 # 0..1 state-level income compression (lowers Gini even without citizen equity!)


SOCIETIES: List[SocietySpec] = [
    SocietySpec(
        id="laissez_faire_oligarchy",
        name="1. Laissez-Faire Techno-Oligarchy",
        yr15_rcls_97=26.8,
        yr15_real_gdp=107.7,
        essential_mro_pct=2.4,        # Brain drain reduced 3% -> 2.4%
        sovereign_stewards_pct=0.5,
        inalienable_swf_ownership=0.0,
        constitutional_assembly=0.10,
        human_command_brakes=0.25,    # Heavy robotic policing over impoverished population
        strict_liability_bonding=0.20,
        proof_of_humanity_trust=0.15,
        origin_preference_strength=0.60,
        civic_commons_invest=0.05,
    ),
    SocietySpec(
        id="paternalistic_state_ai",
        name="2. Paternalistic State AI Welfare (Revocable Stipend)",
        yr15_rcls_97=93.4,
        yr15_real_gdp=79.6,
        essential_mro_pct=2.8,
        sovereign_stewards_pct=1.0,
        inalienable_swf_ownership=0.05,  # State owns assets; citizen stipends are revocable!
        constitutional_assembly=0.25,
        human_command_brakes=0.60,
        strict_liability_bonding=0.50,
        proof_of_humanity_trust=0.30,
        origin_preference_strength=0.60,
        civic_commons_invest=0.45,
        state_redistribution=0.85,    # State compresses income Gini even though citizens lack political ownership!
    ),
    SocietySpec(
        id="zero_human_technocracy",
        name="3. 0%-Human Autonomous Technocracy (No Human Stewards)",
        yr15_rcls_97=95.0,               # High Greenfield+VLA UBI, zero human stewards
        yr15_real_gdp=118.0,
        essential_mro_pct=0.0,
        sovereign_stewards_pct=0.0,      # AI runs courts, policing, defense & objective weights!
        inalienable_swf_ownership=0.25,
        constitutional_assembly=0.0,
        human_command_brakes=0.0,        # Full autonomous defense & policing -> Flash-War & consent crisis!
        strict_liability_bonding=0.20,   # Liability black hole (no human fiduciary stewards)
        proof_of_humanity_trust=0.20,
        origin_preference_strength=0.60,
        civic_commons_invest=0.20,
        state_redistribution=0.70,    # Technocratic UBI compresses cash Gini while removing human sovereignty
    ),
    SocietySpec(
        id="hybrid_passive_consumer",
        name="4. Three-Layer Hybrid — Passive Consumption (No PoH/Civic)",
        yr15_rcls_97=125.4,
        yr15_real_gdp=149.7,
        essential_mro_pct=3.0,
        sovereign_stewards_pct=1.0,
        inalienable_swf_ownership=0.55,
        constitutional_assembly=0.35,
        human_command_brakes=0.75,
        strict_liability_bonding=0.65,
        proof_of_humanity_trust=0.15,    # Unlabeled AI slop crowds out human creators!
        origin_preference_strength=0.65,
        civic_commons_invest=0.20,
    ),
    SocietySpec(
        id="constitutional_ai_republic",
        name="5. Constitutional Human-Centered AI Republic (Full Optimum)",
        yr15_rcls_97=125.4,
        yr15_real_gdp=149.7,
        essential_mro_pct=3.0,
        sovereign_stewards_pct=1.5,      # Judiciary, citizen assemblies, military/policing brakes, fiduciaries
        inalienable_swf_ownership=0.95,  # Non-revocable personal citizen SWF equity shares
        constitutional_assembly=0.90,    # Binding democratic control over AI objective weights
        human_command_brakes=0.95,       # Peelian policing by consent + human nuclear/lethal authority
        strict_liability_bonding=0.95,   # Capital-bonded AI firms + named human fiduciary stewards
        proof_of_humanity_trust=0.90,    # Cryptographic provenance + protected live physical venues
        origin_preference_strength=0.75, # Engel's Law shifts rich dividend spending to human origin
        civic_commons_invest=0.90,       # Local third places, care networks & family commons
    ),
]


def logistic(t: float, mid: float, k: float) -> float:
    return 1.0 / (1.0 + math.exp(-k * (t - mid)))


def run_society_sim(spec: SocietySpec, years: int = 15) -> dict:
    """
    15-year quarterly societal equilibrium model integrating:
      1. Engel's Law + Chess Paradox Voluntary Human-Authenticity Economy (SIC I, P, Q, R, S)
      2. Unpaid Household Care & Drudgery-Liberation Dividend (SIC T, £1.55T baseline)
      3. Disposable-Income Inequality (Gini coefficient, UK 2026 baseline = 0.35)
      4. Inversion of "No Taxation Without Representation" -> Democratic Bargaining Power
      5. Flash-War / Policing-Consent / Goodhart Objective-Drift Systemic Risk
      6. Overall Sovereign Legitimacy & Societal Stability Score (0-100)
    """
    quarters = years * 4
    dt = 0.25

    hist: Dict[str, List[float]] = {
        "year": [],
        "voluntary_auth_emp_pct": [],    # % of adults voluntarily working in Human-Authenticity Economy
        "total_human_active_pct": [],    # Essential MRO + Sovereign Stewards + Voluntary Authenticity
        "auth_economy_gdp_share": [],    # % of total real GDP from Verified-Human Authenticity sectors
        "unpaid_care_welfare_idx": [],   # SIC T quality-adjusted family care & freed-time index (2026=100)
        "gini": [],                      # Disposable income Gini (0.35 baseline; lower = more equal)
        "democratic_leverage": [],       # 0-100 citizen structural bargaining power over sovereign state
        "flashwar_revolt_risk_yr": [],   # Annual % risk of Flash-War / Policing Revolt / Goodhart capture
        "legitimacy_score": [],          # 0-100 composite Sovereign Legitimacy & Societal Stability
    }

    cum_catastrophe_prob = 0.0

    for q in range(quarters + 1):
        t = q * dt

        auto = (logistic(t, 6.5, 0.55) - logistic(0.0, 6.5, 0.55)) / (
            logistic(15.0, 6.5, 0.55) - logistic(0.0, 6.5, 0.55)
        )
        auto = max(0.0, min(1.0, auto))

        rcls = 100.0 + (spec.yr15_rcls_97 - 100.0) * auto

        # 1. Engel's Law Discretionary Surplus & Voluntary Human-Authenticity Economy (SIC I, P, Q, R, S)
        # In 2026, ~62% of household budget goes to basics (food/energy/housing/goods).
        # As AI deflates reproducible basics by ~45%, basic share drops -> surplus discretionary income surges
        # ONLY IF citizens actually have high RCLS (>80)!
        discretionary_power = max(0.0, (rcls - 45.0) / 80.0)  # ~0.69 in 2026; ~1.01 at RCLS=125; 0.0 at RCLS=27

        # Chess Paradox Demand: Citizens spend discretionary income on verified-human live sport,
        # music, bedside care, youth mentoring & craft hospitality when Proof-of-Humanity is trustworthy!
        # Without PoH, cheap synthetic AI slop captures 75%+ of cultural/service spend.
        authenticity_demand_factor = (
            discretionary_power
            * spec.origin_preference_strength
            * (0.20 + 0.80 * spec.proof_of_humanity_trust)
            * (0.75 + 0.35 * spec.civic_commons_invest)
        )

        # Equilibrium voluntary human-authenticity workforce (% of working-age population, FTE-equivalent):
        # Scales from ~0% voluntary post-labor overlay in 2026 up to ~12-16% in high-RCLS PoH Republic,
        # vs ~1-3% in impoverished oligarchy or AI-slop passive society!
        voluntary_auth_pct = auto * min(20.0, 18.5 * authenticity_demand_factor)

        # Essential MRO + Sovereign Stewards (at full automation; blended during transition)
        ess_mro = spec.essential_mro_pct * auto + 3.0 * (1.0 - auto)
        sov_stw = spec.sovereign_stewards_pct * auto + 1.5 * (1.0 - auto)
        # Paid legacy jobs fade out as auto -> 1.0; track active post-labor human roles
        active_postlabor_roles = ess_mro + sov_stw + voluntary_auth_pct
        total_employed_pct = (1.0 - auto) * 95.5 + auto * active_postlabor_roles

        # Share of Real GDP generated by Verified-Human Authenticity sectors (high-margin craft/care/live)
        # At RCLS=125 with PoH, Baumol/authenticity premiums make this 11-15% of Real GDP!
        auth_gdp_share = auto * min(22.0, 16.5 * authenticity_demand_factor * (1.0 + 0.15 * spec.origin_preference_strength))

        # 2. Unpaid Household Care & Drudgery-Liberation Dividend (SIC T, £1.55T baseline = 100.0)
        # Two components:
        # (a) AI/AVs automate up to 80% of £550B domestic chores/errands (universal convenience gain)
        # (b) Freed time allows families to expand high-value childcare & eldercare (+35%) ONLY when
        #     materially secure (not scrambling in poverty) & supported by local civic commons!
        drudgery_liberation = 18.0 * auto
        care_reclamation = 34.0 * auto * min(1.2, max(0.0, (rcls - 40.0) / 75.0)) * (0.65 + 0.45 * spec.civic_commons_invest)
        unpaid_care_idx = 100.0 + drudgery_liberation + care_reclamation

        # 3. Disposable-Income Inequality (UK 2026 Gini = 0.35)
        # Either inalienable citizen equity OR state UBI redistribution compresses income Gini;
        # ONLY Laissez-Faire & weak-SWF private oligarchies explode Gini toward 0.75-0.80!
        effective_redistribution = max(spec.inalienable_swf_ownership, spec.state_redistribution)
        capital_concentration_push = 0.40 * auto * (1.0 - 0.90 * effective_redistribution)
        poverty_push = 0.14 * auto * max(0.0, (90.0 - rcls) / 65.0)
        auth_equalizer = 0.04 * (voluntary_auth_pct / 15.0)
        gini = max(0.24, min(0.80, 0.35 + capital_concentration_push + poverty_push - 0.06 * auto * effective_redistribution - auth_equalizer))

        # 4. Inversion of "No Taxation Without Representation" -> Democratic Bargaining Power (0-100)
        # Realistic ceiling ~90 (no real-world democracy achieves 100/100 frictionless alignment!)
        legacy_payroll_leverage = 72.0 * (1.0 - 0.88 * auto)
        constitutional_leverage = auto * (
            36.0 * spec.inalienable_swf_ownership
            + 28.0 * spec.constitutional_assembly
            + 18.0 * spec.human_command_brakes
            + 5.0 * min(1.0, spec.sovereign_stewards_pct / 1.5)
        )
        democratic_leverage = max(5.0, min(94.0, legacy_payroll_leverage + constitutional_leverage))

        # 5. Systemic Sovereign Failure Risks (Annualized % probability of Flash-War, Policing Revolt,
        #    Legal-Liability Collapse, or Goodhart Objective Capture)
        flashwar_risk = auto * (12.0 * ((1.0 - spec.human_command_brakes) ** 1.6))
        poverty_unrest = max(0.0, (75.0 - rcls) / 50.0)
        revolt_risk = auto * (14.0 * (poverty_unrest ** 1.3) + 6.5 * (1.0 - spec.human_command_brakes) * (1.0 - spec.inalienable_swf_ownership))
        goodhart_liability_risk = auto * (
            5.5 * (1.0 - spec.strict_liability_bonding)
            + 6.5 * (1.0 - spec.constitutional_assembly) * (1.0 - 0.5 * spec.inalienable_swf_ownership)
        )
        annual_catastrophe_risk_pct = min(45.0, 0.8 + flashwar_risk + revolt_risk + goodhart_liability_risk)
        q_prob = min(0.25, (annual_catastrophe_risk_pct / 100.0) * dt)
        cum_catastrophe_prob = 1.0 - (1.0 - cum_catastrophe_prob) * (1.0 - q_prob)

        # 6. Civic Meaning / Anti-Anomie Index (0-100)
        meaning_index = min(94.0, (
            32.0 * min(1.15, rcls / 100.0)
            + 30.0 * min(1.0, (voluntary_auth_pct / 13.0) * auto + (1.0 - auto) * 0.72)
            + 18.0 * min(1.0, (unpaid_care_idx - 85.0) / 65.0)
            + 14.0 * (spec.civic_commons_invest * auto + 0.5 * (1.0 - auto))
        ))

        # 7. Composite Sovereign Legitimacy & Societal Stability Score (0-100)
        material_score = min(95.0, max(0.0, (rcls / 125.0) * 95.0))
        equality_score = max(0.0, min(95.0, (0.75 - gini) / 0.48 * 95.0))
        safety_score = max(0.0, 96.0 - annual_catastrophe_risk_pct * 3.0)
        legitimacy = (
            0.25 * material_score
            + 0.25 * democratic_leverage
            + 0.20 * meaning_index
            + 0.15 * equality_score
            + 0.15 * safety_score
        )

        hist["year"].append(round(t, 2))
        hist["voluntary_auth_emp_pct"].append(voluntary_auth_pct)
        hist["total_human_active_pct"].append(total_employed_pct)
        hist["auth_economy_gdp_share"].append(auth_gdp_share)
        hist["unpaid_care_welfare_idx"].append(unpaid_care_idx)
        hist["gini"].append(gini)
        hist["democratic_leverage"].append(democratic_leverage)
        hist["flashwar_revolt_risk_yr"].append(annual_catastrophe_risk_pct)
        hist["legitimacy_score"].append(legitimacy)

    return {
        "id": spec.id,
        "name": spec.name,
        "yr15_rcls_97": spec.yr15_rcls_97,
        "yr15_ess_and_stewards_pct": round(spec.essential_mro_pct + spec.sovereign_stewards_pct, 1),
        "yr15_voluntary_auth_pct": round(hist["voluntary_auth_emp_pct"][-1], 1),
        "yr15_total_human_active_pct": round(hist["total_human_active_pct"][-1], 1),
        "yr15_auth_gdp_share_pct": round(hist["auth_economy_gdp_share"][-1], 1),
        "yr15_unpaid_care_idx": round(hist["unpaid_care_welfare_idx"][-1], 1),
        "yr15_gini": round(hist["gini"][-1], 3),
        "yr15_democratic_leverage": round(hist["democratic_leverage"][-1], 1),
        "yr15_annual_crisis_risk_pct": round(hist["flashwar_revolt_risk_yr"][-1], 1),
        "cum_15y_sovereign_crisis_prob_pct": round(cum_catastrophe_prob * 100.0, 1),
        "yr15_legitimacy_score": round(hist["legitimacy_score"][-1], 1),
        "history": hist,
    }


def write_svg_line_chart(
    filepath: Path,
    title: str,
    subtitle: str,
    x_label: str,
    y_label: str,
    series: List[Tuple[str, str, List[Tuple[float, float]]]],
    x_min: float,
    x_max: float,
    y_min: float,
    y_max: float,
    y_suffix: str = "",
    ref_lines: List[Tuple[float, str, str]] | None = None,
) -> None:
    W, H = 940, 540
    ML, MR, MT, MB = 80, 36, 78, 72
    PW = W - ML - MR
    PH = H - MT - MB

    def sx(x: float) -> float:
        return ML + ((x - x_min) / max(1e-9, (x_max - x_min))) * PW

    def sy(y: float) -> float:
        clamped = max(y_min, min(y_max, y))
        return MT + PH - ((clamped - y_min) / max(1e-9, (y_max - y_min))) * PH

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<rect width="100%" height="100%" fill="#0f172a"/>',
        f'<text x="{ML}" y="34" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="17.5" font-weight="700">{title}</text>',
        f'<text x="{ML}" y="56" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12.2">{subtitle}</text>',
    ]

    for k in range(6):
        yv = y_min + (y_max - y_min) * k / 5.0
        py = sy(yv)
        lines.append(f'<line x1="{ML}" y1="{py:.1f}" x2="{ML+PW}" y2="{py:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lines.append(f'<text x="{ML-10}" y="{py+4:.1f}" text-anchor="end" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">{yv:.0f}{y_suffix}</text>')

    for k in range(6):
        xv = x_min + (x_max - x_min) * k / 5.0
        px = sx(xv)
        lines.append(f'<line x1="{px:.1f}" y1="{MT}" x2="{px:.1f}" y2="{MT+PH}" stroke="#1e293b" stroke-width="1"/>')
        lbl = f"{xv:.0f}" if abs(xv - round(xv)) < 1e-6 else f"{xv:.1f}"
        lines.append(f'<text x="{px:.1f}" y="{MT+PH+22}" text-anchor="middle" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">{lbl}</text>')

    lines.append(f'<rect x="{ML}" y="{MT}" width="{PW}" height="{PH}" fill="none" stroke="#334155" stroke-width="1.2"/>')
    lines.append(f'<text x="{ML+PW/2:.1f}" y="{H-18}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="600">{x_label}</text>')
    lines.append(f'<text x="24" y="{MT+PH/2:.1f}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="600" transform="rotate(-90 24 {MT+PH/2:.1f})">{y_label}</text>')

    if ref_lines:
        for ry, rlabel, rcolor in ref_lines:
            if y_min <= ry <= y_max:
                py = sy(ry)
                lines.append(f'<line x1="{ML}" y1="{py:.1f}" x2="{ML+PW}" y2="{py:.1f}" stroke="{rcolor}" stroke-width="1.3" stroke-dasharray="6,4"/>')
                lines.append(f'<text x="{ML+PW-6}" y="{py-6:.1f}" text-anchor="end" fill="{rcolor}" font-family="Segoe UI, Arial, sans-serif" font-size="11">{rlabel}</text>')

    for name, color, pts in series:
        path_d = " ".join(f"{'M' if i == 0 else 'L'} {sx(x):.1f} {sy(y):.1f}" for i, (x, y) in enumerate(pts))
        lines.append(f'<path d="{path_d}" fill="none" stroke="{color}" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>')
        if len(pts) <= 15:
            for x, y in pts:
                lines.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="3.6" fill="{color}"/>')

    lx, ly = ML + 14, MT + 18
    for idx, (name, color, _) in enumerate(series):
        row_y = ly + idx * 20
        lines.append(f'<line x1="{lx}" y1="{row_y}" x2="{lx+22}" y2="{row_y}" stroke="{color}" stroke-width="3"/>')
        lines.append(f'<text x="{lx+28}" y="{row_y+4}" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="11.6">{name}</text>')

    lines.append("</svg>")
    filepath.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # =========================================================================
    # EXPERIMENT 6A: 5 Societal Architectures Head-to-Head (Year 15 Equilibrium)
    # =========================================================================
    res_6a = {s.id: run_society_sim(s) for s in SOCIETIES}
    print("=== EXPERIMENT 6A: POST-LABOR SOCIETAL EQUILIBRIUM & SOVEREIGN LEGITIMACY (Year 15) ===")
    print(
        f"{'Society Architecture':56s} | {'Auth%':>5s} | {'TotH%':>5s} | {'CareIdx':>7s} | "
        f"{'Gini':>5s} | {'DemLev':>6s} | {'15yRisk':>7s} | {'Legit':>5s}"
    )
    for s in SOCIETIES:
        r = res_6a[s.id]
        print(
            f"{s.name:56s} | {r['yr15_voluntary_auth_pct']:4.1f}% | {r['yr15_total_human_active_pct']:4.1f}% | "
            f"{r['yr15_unpaid_care_idx']:7.1f} | {r['yr15_gini']:5.3f} | {r['yr15_democratic_leverage']:6.1f} | "
            f"{r['cum_15y_sovereign_crisis_prob_pct']:6.1f}% | {r['yr15_legitimacy_score']:5.1f}"
        )

    # =========================================================================
    # EXPERIMENT 6B: The "Chess Paradox" Sweep (Proof-of-Humanity x Origin Preference)
    # =========================================================================
    print("\n=== EXPERIMENT 6B: THE CHESS PARADOX SWEEP (Proof-of-Humanity Trust 0% -> 100%) ===")
    base_rep = next(s for s in SOCIETIES if s.id == "constitutional_ai_republic")
    poh_levels = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    pref_levels = [0.35, 0.65, 0.90]
    exp6b = []
    for pref in pref_levels:
        for poh in poh_levels:
            sp = SocietySpec(**{**base_rep.__dict__, "proof_of_humanity_trust": poh, "origin_preference_strength": pref})
            r = run_society_sim(sp)
            row = {
                "origin_pref_pct": round(pref * 100),
                "poh_trust_pct": round(poh * 100),
                "voluntary_auth_pct": r["yr15_voluntary_auth_pct"],
                "auth_gdp_share_pct": r["yr15_auth_gdp_share_pct"],
                "legitimacy_score": r["yr15_legitimacy_score"],
            }
            exp6b.append(row)
            if poh in (0.0, 0.4, 0.8, 1.0):
                print(
                    f"  OriginPref={row['origin_pref_pct']:2d}% | PoH={row['poh_trust_pct']:3d}% | "
                    f"Voluntary Auth Pop={row['voluntary_auth_pct']:4.1f}% | Auth GDP Share={row['auth_gdp_share_pct']:4.1f}% | "
                    f"Legitimacy={row['legitimacy_score']:4.1f}"
                )

    # =========================================================================
    # EXPERIMENT 6C: Inversion of "No Taxation Without Representation"
    # =========================================================================
    print("\n=== EXPERIMENT 6C: DEMOCRATIC BARGAINING POWER vs INALIENABLE CITIZEN EQUITY ===")
    exp6c = []
    eq_levels = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    for asm in [0.15, 0.90]:
        mode = "Constitutional Citizen Assembly (90%)" if asm > 0.5 else "Weak Parliamentary Oversight (15%)"
        for eq in eq_levels:
            sp = SocietySpec(**{
                **base_rep.__dict__,
                "inalienable_swf_ownership": eq,
                "constitutional_assembly": asm,
            })
            r = run_society_sim(sp)
            row = {
                "assembly_mode": "strong" if asm > 0.5 else "weak",
                "inalienable_equity_pct": round(eq * 100),
                "democratic_leverage": r["yr15_democratic_leverage"],
                "gini": r["yr15_gini"],
                "cum_15y_crisis_prob_pct": r["cum_15y_sovereign_crisis_prob_pct"],
                "legitimacy_score": r["yr15_legitimacy_score"],
            }
            exp6c.append(row)
            print(
                f"  {mode:38s} | CitizenSWF={row['inalienable_equity_pct']:3d}% | "
                f"DemLeverage={row['democratic_leverage']:4.1f} | Gini={row['gini']:.3f} | "
                f"15yCrisisProb={row['cum_15y_crisis_prob_pct']:4.1f}% | Legitimacy={row['legitimacy_score']:4.1f}"
            )

    # Generate SVG Charts
    colors = {
        "laissez_faire_oligarchy": "#f43f5e",
        "paternalistic_state_ai": "#f59e0b",
        "zero_human_technocracy": "#a855f7",
        "hybrid_passive_consumer": "#38bdf8",
        "constitutional_ai_republic": "#10b981",
    }

    write_svg_line_chart(
        OUT_DIR / "chart1_sovereign_legitimacy.svg",
        "Simulation 6A: Sovereign Legitimacy & Societal Stability Score (2026 -> 2041)",
        "Integrates Material RCLS, Democratic Leverage, Civic Meaning, Gini Equality & Flash-War/Revolt Safety",
        "Years Elapsed (0% -> 97% Production Automation)",
        "Sovereign Legitimacy & Stability Score (0-100)",
        [
            (s.name, colors[s.id], list(zip(res_6a[s.id]["history"]["year"], res_6a[s.id]["history"]["legitimacy_score"])))
            for s in SOCIETIES
        ],
        x_min=0, x_max=15, y_min=0, y_max=100, y_suffix="",
        ref_lines=[
            (72, "2026 Democratic Baseline (~72)", "#64748b"),
            (45, "Severe Civic Unrest / Legitimacy Crisis (<45)", "#ef4444"),
        ],
    )

    write_svg_line_chart(
        OUT_DIR / "chart2_chess_paradox_authenticity.svg",
        "Simulation 6B: The Chess Paradox — Voluntary Human-Authenticity Economy Size",
        "Adult population voluntarily working in care, mentoring, live arts/sport & craft hospitality (RCLS=125.4)",
        "Proof-of-Humanity Provenance & Live-Venue Trust (%)",
        "Voluntary Human-Authenticity Workforce (% of Adults)",
        [
            ("Strong Human-Origin Preference (90%)", "#10b981",
             [(r["poh_trust_pct"], r["voluntary_auth_pct"]) for r in exp6b if r["origin_pref_pct"] == 90]),
            ("Moderate Human-Origin Preference (65%)", "#38bdf8",
             [(r["poh_trust_pct"], r["voluntary_auth_pct"]) for r in exp6b if r["origin_pref_pct"] == 65]),
            ("Weak Preference / High Synthetic Substitution (35%)", "#f59e0b",
             [(r["poh_trust_pct"], r["voluntary_auth_pct"]) for r in exp6b if r["origin_pref_pct"] == 35]),
        ],
        x_min=0, x_max=100, y_min=0, y_max=20, y_suffix="%",
        ref_lines=[(3, "Technical Physical MRO Minimum (3%)", "#94a3b8")],
    )

    write_svg_line_chart(
        OUT_DIR / "chart3_democratic_leverage_inversion.svg",
        "Simulation 6C: Solving the 'No Taxation Without Representation' Inversion",
        "Payroll-tax leverage drops 56% -> 5%; restoring Democratic Bargaining Power via Inalienable Citizen SWF",
        "Inalienable Individual Citizen SWF Ownership (%)",
        "Year-15 Democratic Bargaining Power (0-100)",
        [
            ("With Binding Constitutional Citizen Assembly (90%)", "#10b981",
             [(r["inalienable_equity_pct"], r["democratic_leverage"]) for r in exp6c if r["assembly_mode"] == "strong"]),
            ("With Weak Legacy Parliamentary Oversight (15%)", "#f43f5e",
             [(r["inalienable_equity_pct"], r["democratic_leverage"]) for r in exp6c if r["assembly_mode"] == "weak"]),
        ],
        x_min=0, x_max=100, y_min=0, y_max=100, y_suffix="",
        ref_lines=[
            (72, "2026 Payroll-Tax Democratic Baseline (72)", "#38bdf8"),
            (40, "Oligarchic / Technocratic Capture Zone (<40)", "#ef4444"),
        ],
    )

    summary_6a = {k: {mk: mv for mk, mv in v.items() if mk != "history"} for k, v in res_6a.items()}
    with open(OUT_DIR / "sim06_summary.json", "w", encoding="utf-8") as f:
        json.dump({"exp6a": summary_6a, "exp6b_chess_paradox": exp6b, "exp6c_democratic_leverage": exp6c}, f, indent=2)

    with open(OUT_DIR / "exp6a_societies.csv", "w", newline="", encoding="utf-8") as f:
        fields = list(next(iter(summary_6a.values())).keys())
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for v in summary_6a.values():
            writer.writerow(v)


if __name__ == "__main__":
    main()
