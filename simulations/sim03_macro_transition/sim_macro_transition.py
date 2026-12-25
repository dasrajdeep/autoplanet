"""
AutoPlanet — Simulation 3: 15-Year Macro Transition, Capital Flight & Sovereign Solvency
========================================================================================
Models a 15-year (60-quarter) macroeconomic transition of a UK-archetype politically
autonomous region moving from 100% human employment down toward the Simulation 2
physical optimum (`Modular Redesign + 3% Targeted Human Crew`) inside an open,
multi-region AI-trading world.

Empirical Calibration (ONS / HMRC / OBR 2025/26):
  - Baseline GDP = 100.0; Labor Share = 54%; Capital Share = 46%.
  - Household Consumption = 62%; GFCF = 17.5%; Core Gov Spending = 21%.
  - HMRC Legacy Tax Base (~36% GDP): Payroll (Income Tax + NICs) ~20.3%,
    VAT ~7.0%, Corp Tax ~3.9%, Excise/Other ~4.8%.
  - Starting Sovereign Debt-to-GDP = 100%; baseline gilt yield = 4.2%.
  - Two-Basket CPI: 62% AI-Reproducible Goods (deflationary) vs. 38% Fixed-Supply
    Land/Housing/Human-Care Goods (Baumol scarcity inflationary).

Experiments:
  3A. 5 Policy Regimes Head-to-Head (15-Year Transition):
        1. laissez_faire        — Legacy UK tax system, no redistribution
        2. naive_ai_tax         — 60% mobile AI/corp profit tax + 55% elite tax -> UBI
        3. immobile_tax_only    — LVT + Energy/Grid tolls + Destination VAT -> UBI
        4. three_layer_hybrid   — Immobile taxes + Early Global Citizen SWF (UBE) + Commons
        5. state_command_ai     — Full state ownership of domestic AI/robots
  3B. Transition Timing Trap: Delaying Sovereign Equity Fund launch (Yr 0, 4, 8, 12).
  3C. 3% Elite Crew Brain-Drain Sweep: Effective tax rate (15% -> 70%) vs Sim-1 MRO cliff.
"""

from __future__ import annotations

import csv
import json
import math
import statistics
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

OUT_DIR = Path(__file__).resolve().parent / "outputs"


@dataclass
class PolicySpec:
    id: str
    name: str
    corp_tax_rate: float             # Tax on mobile AI/corporate profits (rival regions = 0.18)
    elite_income_tax: float          # Effective tax on scarce 3% human crew (rival regions = 0.20)
    lvt_target_gdp: float            # Target Land Value Tax & seabed/spectrum rents (% GDP)
    energy_toll_target_gdp: float    # Target grid/port/energy toll (% GDP)
    dest_vat_rate: float             # Destination VAT / protocol border consumption tax rate
    swf_seed_start_yr: float         # Year when non-debt Sovereign Equity seeding starts (99 = never)
    swf_annual_equity_capture: float # Annual global AI equity % captured via warrants/estates
    swf_target_equity_cap: float     # Max diversified equity ownership share
    state_owned_ai: bool             # Full nationalization of domestic AI/robotics
    commons_housing_policy: float    # 0..1 strength of municipal commons + LVT housing expansion
    ubi_payout_mode: str             # "none", "fiscal_surplus", "target_floor"


POLICIES: List[PolicySpec] = [
    PolicySpec(
        id="laissez_faire",
        name="1. Laissez-Faire (Legacy Tax System)",
        corp_tax_rate=0.25,
        elite_income_tax=0.42,
        lvt_target_gdp=0.0,
        energy_toll_target_gdp=0.0,
        dest_vat_rate=0.12,   # Effective VAT share of consumption (~7% GDP / 62% C)
        swf_seed_start_yr=99.0,
        swf_annual_equity_capture=0.0,
        swf_target_equity_cap=0.0,
        state_owned_ai=False,
        commons_housing_policy=0.0,
        ubi_payout_mode="none",
    ),
    PolicySpec(
        id="naive_ai_tax",
        name="2. Naive High AI/Corp Profit Tax -> UBI",
        corp_tax_rate=0.60,   # Massive mobile tax differential vs 18% rival AI regions!
        elite_income_tax=0.55,
        lvt_target_gdp=0.02,
        energy_toll_target_gdp=0.02,
        dest_vat_rate=0.14,
        swf_seed_start_yr=99.0,
        swf_annual_equity_capture=0.0,
        swf_target_equity_cap=0.0,
        state_owned_ai=False,
        commons_housing_policy=0.10,
        ubi_payout_mode="target_floor",
    ),
    PolicySpec(
        id="immobile_tax_only",
        name="3. Immobile Taxes Only (LVT+Tolls+DestVAT)",
        corp_tax_rate=0.18,   # Matches rival AI regions -> zero mobile tax flight
        elite_income_tax=0.26,
        lvt_target_gdp=0.11,
        energy_toll_target_gdp=0.07,
        dest_vat_rate=0.26,   # High Destination Protocol VAT
        swf_seed_start_yr=99.0,
        swf_annual_equity_capture=0.0,
        swf_target_equity_cap=0.0,
        state_owned_ai=False,
        commons_housing_policy=0.45,
        ubi_payout_mode="fiscal_surplus",
    ),
    PolicySpec(
        id="three_layer_hybrid",
        name="4. Three-Layer Hybrid (Immobile+SWF+Commons)",
        corp_tax_rate=0.18,
        elite_income_tax=0.25,
        lvt_target_gdp=0.09,
        energy_toll_target_gdp=0.05,
        dest_vat_rate=0.22,
        swf_seed_start_yr=0.0,
        swf_annual_equity_capture=0.032,  # Warrants on grid/spectrum/data + estate equity
        swf_target_equity_cap=0.40,       # Reaches ~40% global-equivalent AI capital claim
        state_owned_ai=False,
        commons_housing_policy=0.85,      # Modular housing + municipal utility commons
        ubi_payout_mode="fiscal_surplus",
    ),
    PolicySpec(
        id="state_command_ai",
        name="5. State-Owned Command AI Economy",
        corp_tax_rate=0.0,    # State directly collects domestic AI surplus
        elite_income_tax=0.32,
        lvt_target_gdp=0.06,
        energy_toll_target_gdp=0.04,
        dest_vat_rate=0.15,
        swf_seed_start_yr=99.0,
        swf_annual_equity_capture=0.0,
        swf_target_equity_cap=0.0,
        state_owned_ai=True,
        commons_housing_policy=0.80,
        ubi_payout_mode="fiscal_surplus",
    ),
]


def logistic(t: float, midpoint: float, steepness: float) -> float:
    return 1.0 / (1.0 + math.exp(-steepness * (t - midpoint)))


def run_macro_transition(
    policy: PolicySpec,
    years: int = 15,
    rival_corp_tax: float = 0.18,
    rival_elite_tax: float = 0.20,
) -> dict:
    """
    Quarterly (dt = 0.25 yr) stock-flow consistent transition model over 15 years.
    """
    quarters = years * 4
    dt = 0.25

    # Initial macroeconomic states (normalized to 2026 UK Baseline Real GDP = 100.0)
    dom_capital = 1.00            # Domestic productive AI/robotic capital stock index
    tech_frontier = 1.00          # Domestic TFP index (rival world grows at 2.6%/yr)
    rival_frontier = 1.00
    debt_gdp_abs = 100.0          # Starting UK public debt = 100% of 2026 GDP
    swf_equity_share = 0.02       # Small initial sovereign stake (2%)
    elite_retention = 1.00        # Fraction of needed 3% human MRO/care crew retained in UK (1.0 = full 3%)
    price_repro = 1.00            # Basket A: AI-reproducible goods (62% weight)
    price_scarce = 1.00           # Basket B: Fixed-supply land/housing/human care (38% weight)
    gilt_yield = 0.042            # Starting UK gilt yield (4.2%)
    demand_gap_drag = 1.00        # Keynesian demand-shortfall drag on domestic consumer sectors

    # Baseline 2026 worker real disposable income per capita (97% group starts at 100.0)
    # In 2026: Labor share = 54.0, Payroll tax ~20.3 -> After-tax labor income = 33.7 + transfers ~10.3 = 44.0
    # Across 97% population (roughly 97% of 44.0 = 42.68 baseline real purchasing power units)
    baseline_97_real_income = 42.7

    history: Dict[str, List[float]] = {
        "year": [],
        "real_gdp": [],
        "net_gdp": [],
        "debt_to_gdp": [],
        "gilt_yield": [],
        "capital_index": [],
        "elite_retention": [],
        "rcls_97": [],            # Real Citizen Living Standard of displaced 97% (2026 = 100)
        "price_repro": [],
        "price_scarce": [],
        "cpi": [],
        "tax_plus_swf_gdp": [],
        "ubi_gdp": [],
        "deficit_gdp": [],
    }

    gilt_crisis_triggered = False

    for q in range(quarters + 1):
        t = q * dt

        # 1. AI Automation Diffusion S-Curve (0% at t=0 -> 97% jobs displaced by t=12..15)
        # Reaches 50% displacement around Year 6.5, ~95% by Year 12.5
        auto_progress = (logistic(t, 6.5, 0.55) - logistic(0.0, 6.5, 0.55)) / (
            logistic(15.0, 6.5, 0.55) - logistic(0.0, 6.5, 0.55)
        )
        auto_progress = max(0.0, min(1.0, auto_progress))
        displaced_share = 0.97 * auto_progress       # Share of original workforce displaced
        legacy_employed_share = max(0.0, 0.97 - displaced_share)

        # Policy ramp-in (takes ~3 years to phase in LVT/Destination VAT/Commons politically)
        policy_ramp = min(1.0, t / 3.0)

        # 2. Innovation Frontier & Capital Flight Dynamics
        rival_frontier *= (1.0 + 0.026 * dt)
        if policy.state_owned_ai:
            # State command AI innovates slower (1.1%/yr vs 2.6% rival) -> gradual export competitiveness erosion
            tech_growth = 0.011
            # Initial nationalization exit shock in Years 0-2 as foreign private capital leaves
            if t < 2.0:
                dom_capital *= (1.0 - 0.08 * dt)
            else:
                # State reinvests steadily domestically (no private capital flight)
                dom_capital *= (1.0 + 0.018 * dt)
        else:
            # Competitive private/hybrid AI innovation matches or slightly exceeds rival frontier
            # High energy tolls slightly dampen energy-intensive compute/factory growth
            energy_drag = max(0.0, (policy.energy_toll_target_gdp * policy_ramp - 0.05) * 0.12)
            tech_growth = max(0.015, 0.026 - energy_drag)

            # Mobile Capital Flight: triggered when UK corporate/AI profit tax exceeds rival regions (18%)
            # Scales up strongly as AI share of capital rises (digital/compute capital is hyper-mobile!)
            tax_gap = max(0.0, policy.corp_tax_rate - rival_corp_tax)
            # Also penalized if gilt yields spike (sovereign crisis scares away CapEx!)
            crisis_flight = max(0.0, (gilt_yield - 0.075) * 1.4)
            # Baseline AI CapEx expansion (+2.8%/yr) minus mobile capital flight
            mobility = 0.25 + 0.75 * auto_progress
            flight_rate = (0.38 * (tax_gap ** 1.35) * mobility) + crisis_flight
            dom_capital *= (1.0 + (0.028 - flight_rate) * dt)
            dom_capital = max(0.30, min(1.85, dom_capital))

        tech_frontier *= (1.0 + tech_growth * dt)
        # Export competitiveness factor relative to rival AI regions (open-economy UK trade penalty if lagging!)
        competitiveness = min(1.05, (tech_frontier / rival_frontier) ** 0.85)

        # 3. 3% Elite Human Crew Retention (Coupled directly to Sim 1 MRO Cliff!)
        # As automation rises, rival AI regions aggressively poach scarce human MRO technicians & stewards.
        elite_tax_gap = max(0.0, policy.elite_income_tax - rival_elite_tax)
        poaching_pressure = (0.20 + 0.80 * auto_progress) * max(0.0, elite_tax_gap - 0.06)
        target_retention = max(0.25, 1.0 - 1.35 * poaching_pressure)
        elite_retention += (target_retention - elite_retention) * 0.35 * dt

        # Sim 1 MRO Uptime Curve: Full 3% crew (retention=1.0) holds ~99% uptime;
        # dropping below ~0.75 retention (~2.25% crew) triggers nonlinear MRO decay!
        if elite_retention >= 0.85:
            mro_uptime_mult = 0.995 - 0.04 * (1.0 - elite_retention)
        elif elite_retention >= 0.50:
            mro_uptime_mult = 0.989 - 0.38 * (0.85 - elite_retention)
        else:
            mro_uptime_mult = max(0.25, 0.856 - 1.10 * (0.50 - elite_retention))

        # 4. Productive Supply & Real GDP
        # From Sim 2: Modular + 3% Crew structural supply factor at full automation = ~0.902 before TFP/CapEx growth
        structural_sim2_factor = 1.0 - 0.098 * auto_progress
        potential_supply = 100.0 * (dom_capital ** 0.55) * (tech_frontier ** 0.75) * competitiveness * structural_sim2_factor * mro_uptime_mult

        # Real GDP = Potential Supply * Keynesian Demand Utilization Factor
        real_gdp = potential_supply * demand_gap_drag
        capex_gdp = real_gdp * (0.175 + 0.009 * auto_progress)  # Sim 2: 18.4% CapEx/GDP for Modular+3%
        net_gdp = real_gdp - capex_gdp

        # 5. Factor Income Split (Labor Share collapses from 54% -> ~11% concentrated in 3% elite crew!)
        # Legacy employed workers shrink from 54% -> 0%; Elite 3% scarcity wages rise from ~3% -> ~11% of GDP
        legacy_labor_share = 0.51 * (1.0 - auto_progress)
        elite_labor_share = 0.03 + 0.08 * auto_progress * elite_retention
        total_labor_share = legacy_labor_share + elite_labor_share
        capital_share = 1.0 - total_labor_share

        # 6. Sovereign Wealth Fund (Global Citizen Equity) Accumulation
        if t >= policy.swf_seed_start_yr and swf_equity_share < policy.swf_target_equity_cap:
            # Non-debt capture via grid/spectrum/data warrants & estate equity transfers
            # Harder to capture equity LATE once AI capital has already concentrated & digitized!
            late_penalty = max(0.25, 1.0 - 0.70 * auto_progress) if policy.swf_seed_start_yr > 2.0 else 1.0
            swf_equity_share = min(
                policy.swf_target_equity_cap,
                swf_equity_share + policy.swf_annual_equity_capture * late_penalty * dt,
            )

        # Global diversified SWF tracks RIVAL global AI frontier (immune to UK domestic capital flight!)
        global_ai_return_pool = 100.0 * (rival_frontier ** 1.15) * (0.46 + 0.42 * auto_progress)
        # Effective net equity dividend yield distributed to citizens/state (~42% payout ratio of capital income)
        swf_dividend_gdp = swf_equity_share * global_ai_return_pool * 0.42

        # 7. Sovereign Fiscal Revenues
        # Legacy payroll taxes shrink automatically as legacy labor vanishes!
        rev_payroll_legacy = real_gdp * legacy_labor_share * 0.375
        rev_payroll_elite = real_gdp * elite_labor_share * policy.elite_income_tax
        # Corporate tax with realistic OECD/BEPS offshore profit-shifting Laffer curve:
        # When UK corp/AI tax exceeds rival regions, mobile IP/compute profits shift offshore.
        tax_gap_rev = max(0.0, policy.corp_tax_rate - rival_corp_tax)
        taxable_profit_share = 0.55 / (1.0 + 3.5 * tax_gap_rev * (0.30 + 0.70 * auto_progress))
        rev_corp = 0.0 if policy.state_owned_ai else (real_gdp * capital_share * taxable_profit_share * policy.corp_tax_rate)
        # Under State Command AI, state captures ~52% of domestic capital share directly (after reinvestment)
        rev_state_ai = (real_gdp * capital_share * 0.52) if policy.state_owned_ai else 0.0

        # Immobile bases (phased in over first 3 years)
        rev_lvt = real_gdp * policy.lvt_target_gdp * policy_ramp
        rev_energy_toll = real_gdp * policy.energy_toll_target_gdp * policy_ramp
        rev_other = real_gdp * (0.048 * (1.0 - 0.45 * auto_progress))  # Fuel duty shrinks with EVs

        # Estimate household consumption for Destination VAT (solved cleanly using prior-step consumption ratio)
        # First compute pre-VAT non-dividend household income
        after_tax_legacy_wages = real_gdp * legacy_labor_share * (1.0 - 0.375)
        after_tax_elite_wages = real_gdp * elite_labor_share * (1.0 - policy.elite_income_tax)
        # Domestic private capital owners consume ~18% of their after-tax capital income locally
        private_cap_income = 0.0 if policy.state_owned_ai else real_gdp * capital_share * (1.0 - taxable_profit_share * policy.corp_tax_rate)
        private_owner_cons = private_cap_income * 0.18

        # Core sovereign spending (NHS, defense, courts, basic admin) + debt interest
        # AI trims admin slightly, while Baumol care keeps core spending around ~19.5% of baseline/GDP
        core_gov_spend = real_gdp * (0.21 - 0.015 * auto_progress)
        debt_interest = debt_gdp_abs * gilt_yield

        # Preliminary VAT estimate (iterated once for stock-flow consistency)
        est_ubi = 0.0
        for _ in range(2):
            # Household spending: 97% group (legacy wages + UBI + SWF citizen dividend) has high MPC (0.90)
            # Elite 3% crew has lower MPC (0.55)
            hh_97_nom_income = after_tax_legacy_wages + est_ubi + swf_dividend_gdp
            hh_consumption = 0.90 * hh_97_nom_income + 0.55 * after_tax_elite_wages + private_owner_cons
            # Effective Destination Protocol VAT rate ramps in
            eff_vat_rate = 0.12 + (policy.dest_vat_rate - 0.12) * policy_ramp
            rev_vat = hh_consumption * eff_vat_rate

            total_gov_rev = (
                rev_payroll_legacy + rev_payroll_elite + rev_corp + rev_state_ai +
                rev_lvt + rev_energy_toll + rev_other + rev_vat
            )

            # Determine UBI / Citizen Transfer payout (separate from direct SWF Citizen Equity Dividend!)
            if policy.ubi_payout_mode == "none":
                # Baseline legacy welfare/pensions (~9% GDP) remain, no new AI dividend
                est_ubi = real_gdp * 0.09
            elif policy.ubi_payout_mode == "target_floor":
                # Political promise: guarantee 97% citizens a fixed 2026-real UBI floor (~32 real units)
                # even if domestic GDP shrinks due to capital flight!
                est_ubi = 9.0 + 23.0 * auto_progress
            else:  # "fiscal_surplus": fiscally disciplined sovereign dividend (targets <= 2.5% deficit)
                available_for_ubi = total_gov_rev - core_gov_spend - debt_interest + 0.020 * real_gdp
                est_ubi = max(real_gdp * 0.09, available_for_ubi)

        # Finalize spending, deficit & sovereign debt evolution
        total_gov_spend = core_gov_spend + debt_interest + est_ubi
        deficit_abs = total_gov_spend - total_gov_rev
        deficit_pct_gdp = deficit_abs / max(1.0, real_gdp)

        debt_gdp_abs = max(10.0, debt_gdp_abs + deficit_abs * dt)
        debt_to_gdp = debt_gdp_abs / max(1.0, real_gdp)

        # Gilt Vigilante Risk Premium (bond markets reprice UK sovereign solvency!)
        # If Debt/GDP > 115% or Deficit > 5%, yields rise sharply (Liz Truss / gilt crisis mechanic)
        excess_debt = max(0.0, debt_to_gdp - 1.15)
        excess_def = max(0.0, deficit_pct_gdp - 0.045)
        target_yield = 0.038 + 0.045 * (excess_debt ** 1.35) + 0.28 * (excess_def ** 1.2)
        target_yield = min(0.18, target_yield)
        gilt_yield += (target_yield - gilt_yield) * 0.50 * dt
        if gilt_yield > 0.09 or debt_to_gdp > 1.80:
            gilt_crisis_triggered = True

        # 8. Keynesian Aggregate Demand Utilization Feedback
        # Baseline UK economy clears at ~82.5% Net Demand (62% HH Cons + 20.5% Gov) + 17.5% CapEx.
        # In a post-labor economy, Machine-to-Machine CapEx + Exports absorb PART of a consumer
        # demand collapse (Post-Labor Decoupling), but domestic consumer/retail/real-estate sectors
        # still suffer a real utilization drag if HH consumption collapses far below 50% of GDP!
        cons_share_of_supply = hh_consumption / max(1.0, potential_supply)
        if cons_share_of_supply < 0.48:
            shortfall = 0.48 - cons_share_of_supply
            # ~55% of shortfall hits domestic real GDP; ~45% pivots to machine-to-machine CapEx/exports
            target_drag = max(0.55, 1.0 - 0.85 * shortfall)
        else:
            target_drag = 1.0
        demand_gap_drag += (target_drag - demand_gap_drag) * 0.60 * dt

        # 9. Two-Speed Price Split (Robot Deflation vs. Baumol Land & 3%-Human Scarcity Inflation!)
        # Basket A (62%): AI-reproducible goods deflate with tech frontier & automation
        price_repro = max(0.45, 1.0 / (1.0 + 0.45 * auto_progress * (tech_frontier ** 0.7)))

        # Basket B (38%): Fixed-supply urban land, housing & scarce human care inflate when
        # nominal citizen demand rises AND human care labor gets scarcer — UNLESS dampened by
        # LVT + modular housing (`BUILD-02`) + municipal commons (`commons_housing_policy`)!
        demand_pressure = max(0.0, (hh_consumption / 62.0) - 0.85)
        scarcity_pressure = 0.42 * auto_progress + 0.35 * demand_pressure
        # LVT + commons/prefab housing suppresses up to 75% of speculative land/housing inflation
        dampener = 1.0 - 0.72 * policy.commons_housing_policy * policy_ramp
        # Also if elite_retention drops, scarce human care/MRO prices surge even more
        care_squeeze = 0.25 * max(0.0, 1.0 - elite_retention)
        price_scarce = 1.0 + (scarcity_pressure * dampener) + care_squeeze

        cpi = 0.62 * price_repro + 0.38 * price_scarce

        # 10. Real Citizen Living Standard (RCLS) for the 97% population (2026 = 100.0)
        # Note: VAT reduces net real purchasing power of nominal cash income by (1 / (1 + eff_vat_rate))
        # Normalized to 2026 baseline VAT (12%) so VAT increases show up honestly in citizen living standards!
        vat_price_factor = (1.0 + eff_vat_rate) / 1.12
        hh_97_total_cash = after_tax_legacy_wages + est_ubi + swf_dividend_gdp
        rcls_97 = (hh_97_total_cash / (cpi * vat_price_factor)) / baseline_97_real_income * 100.0

        # Record quarterly state
        history["year"].append(round(t, 2))
        history["real_gdp"].append(real_gdp)
        history["net_gdp"].append(net_gdp)
        history["debt_to_gdp"].append(debt_to_gdp * 100.0)
        history["gilt_yield"].append(gilt_yield * 100.0)
        history["capital_index"].append(dom_capital * 100.0)
        history["elite_retention"].append(elite_retention * 100.0)
        history["rcls_97"].append(rcls_97)
        history["price_repro"].append(price_repro * 100.0)
        history["price_scarce"].append(price_scarce * 100.0)
        history["cpi"].append(cpi * 100.0)
        history["tax_plus_swf_gdp"].append((total_gov_rev + swf_dividend_gdp) / max(1.0, real_gdp) * 100.0)
        history["ubi_gdp"].append((est_ubi + swf_dividend_gdp) / max(1.0, real_gdp) * 100.0)
        history["deficit_gdp"].append(deficit_pct_gdp * 100.0)

    return {
        "policy_id": policy.id,
        "policy_name": policy.name,
        "yr15_real_gdp": history["real_gdp"][-1],
        "yr15_net_gdp": history["net_gdp"][-1],
        "yr15_rcls_97": history["rcls_97"][-1],
        "min_rcls_97": min(history["rcls_97"]),
        "yr15_debt_to_gdp": history["debt_to_gdp"][-1],
        "peak_gilt_yield": max(history["gilt_yield"]),
        "yr15_capital_index": history["capital_index"][-1],
        "yr15_elite_retention": history["elite_retention"][-1],
        "yr15_price_repro": history["price_repro"][-1],
        "yr15_price_scarce": history["price_scarce"][-1],
        "yr15_cpi": history["cpi"][-1],
        "yr15_total_transfers_gdp": history["ubi_gdp"][-1],
        "yr15_swf_equity_pct": swf_equity_share * 100.0,
        "gilt_crisis": gilt_crisis_triggered,
        "history": history,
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
    y_suffix: str = "%",
    ref_lines: List[Tuple[float, str, str]] | None = None,
) -> None:
    W, H = 940, 540
    ML, MR, MT, MB = 82, 36, 78, 72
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
        f'<text x="{ML}" y="34" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700">{title}</text>',
        f'<text x="{ML}" y="56" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="13">{subtitle}</text>',
    ]

    for k in range(6):
        yv = y_min + (y_max - y_min) * k / 5.0
        py = sy(yv)
        lines.append(f'<line x1="{ML}" y1="{py:.1f}" x2="{ML+PW}" y2="{py:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lbl = f"{yv:.0f}{y_suffix}"
        lines.append(f'<text x="{ML-10}" y="{py+4:.1f}" text-anchor="end" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">{lbl}</text>')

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
                lines.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="3.8" fill="{color}"/>')

    lx, ly = ML + 14, MT + 18
    for idx, (name, color, _) in enumerate(series):
        row_y = ly + idx * 20
        lines.append(f'<line x1="{lx}" y1="{row_y}" x2="{lx+22}" y2="{row_y}" stroke="{color}" stroke-width="3"/>')
        lines.append(f'<text x="{lx+28}" y="{row_y+4}" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="12">{name}</text>')

    lines.append("</svg>")
    filepath.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # =========================================================================
    # EXPERIMENT 3A: 5 Policy Regimes Head-to-Head (15-Year Transition)
    # =========================================================================
    res_3a = {p.id: run_macro_transition(p) for p in POLICIES}

    print("=== EXPERIMENT 3A: 15-YEAR MACRO TRANSITION (97% AI DISPLACEMENT, 2026 -> 2041) ===")
    print(
        f"{'Policy':44s} | {'Yr15 GDP':>8s} | {'97% RCLS':>8s} | {'Debt/GDP':>8s} | "
        f"{'MaxGilt':>7s} | {'CapIdx':>6s} | {'3%Keep':>6s} | {'P_Scarc':>7s} | {'Crisis':>6s}"
    )
    for p in POLICIES:
        r = res_3a[p.id]
        print(
            f"{p.name:44s} | {r['yr15_real_gdp']:8.1f} | {r['yr15_rcls_97']:8.1f} | "
            f"{r['yr15_debt_to_gdp']:7.1f}% | {r['peak_gilt_yield']:6.2f}% | "
            f"{r['yr15_capital_index']:5.1f}% | {r['yr15_elite_retention']:5.1f}% | "
            f"{r['yr15_price_scarce']:6.1f}% | {str(r['gilt_crisis']):>6s}"
        )

    # =========================================================================
    # EXPERIMENT 3B: Transition Timing Trap (Delaying Sovereign Equity Seeding)
    # =========================================================================
    print("\n=== EXPERIMENT 3B: TRANSITION TIMING TRAP (Three-Layer Hybrid SWF Start Year) ===")
    base_hybrid = next(p for p in POLICIES if p.id == "three_layer_hybrid")
    res_3b = []
    for start_yr in [0, 3, 6, 9, 12]:
        p_mod = PolicySpec(**{**base_hybrid.__dict__, "swf_seed_start_yr": float(start_yr)})
        r = run_macro_transition(p_mod)
        row = {
            "swf_start_year": start_yr,
            "yr15_swf_equity_pct": r["yr15_swf_equity_pct"],
            "yr15_real_gdp": r["yr15_real_gdp"],
            "yr15_rcls_97": r["yr15_rcls_97"],
            "yr15_debt_to_gdp": r["yr15_debt_to_gdp"],
            "peak_gilt_yield": r["peak_gilt_yield"],
        }
        res_3b.append(row)
        print(
            f"  SWF Start Year={start_yr:2d} | Yr15 SWF Equity={row['yr15_swf_equity_pct']:4.1f}% | "
            f"Yr15 GDP={row['yr15_real_gdp']:5.1f} | 97% Living Std={row['yr15_rcls_97']:5.1f} | "
            f"Debt/GDP={row['yr15_debt_to_gdp']:5.1f}% | Peak Gilt={row['peak_gilt_yield']:4.2f}%"
        )

    # =========================================================================
    # EXPERIMENT 3C: 3% Elite Crew Brain-Drain Sweep (Effective Tax Rate 15% -> 70%)
    # =========================================================================
    print("\n=== EXPERIMENT 3C: 3% ELITE CREW BRAIN-DRAIN SWEEP (Three-Layer Hybrid, Rival=20%) ===")
    res_3c = []
    for tax_pct in [15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 70]:
        p_mod = PolicySpec(**{**base_hybrid.__dict__, "elite_income_tax": tax_pct / 100.0})
        r = run_macro_transition(p_mod)
        row = {
            "elite_tax_pct": tax_pct,
            "yr15_elite_retention": r["yr15_elite_retention"],
            "yr15_real_gdp": r["yr15_real_gdp"],
            "yr15_rcls_97": r["yr15_rcls_97"],
            "yr15_price_scarce": r["yr15_price_scarce"],
            "yr15_debt_to_gdp": r["yr15_debt_to_gdp"],
        }
        res_3c.append(row)
        print(
            f"  EliteTax={tax_pct:2d}% | Crew Retained={row['yr15_elite_retention']:5.1f}% | "
            f"Yr15 GDP={row['yr15_real_gdp']:5.1f} | 97% Living Std={row['yr15_rcls_97']:5.1f} | "
            f"Scarcity CPI={row['yr15_price_scarce']:5.1f}% | Debt/GDP={row['yr15_debt_to_gdp']:5.1f}%"
        )

    # Charts
    colors = {
        "laissez_faire": "#94a3b8",
        "naive_ai_tax": "#f43f5e",
        "immobile_tax_only": "#f59e0b",
        "three_layer_hybrid": "#10b981",
        "state_command_ai": "#38bdf8",
    }

    write_svg_line_chart(
        OUT_DIR / "chart1_citizen_living_standard.svg",
        "Simulation 3A: Real Citizen Living Standard of the Displaced 97% (2026 = 100)",
        "Accounts for Two-Basket CPI (AI deflation vs. Baumol land/care inflation) & VAT | 15-Year UK Transition",
        "Years Elapsed (0% -> 97% Automation)",
        "Real Citizen Living Standard Index (2026 = 100)",
        [
            (p.name, colors[p.id], list(zip(res_3a[p.id]["history"]["year"], res_3a[p.id]["history"]["rcls_97"])))
            for p in POLICIES
        ],
        x_min=0, x_max=15, y_min=0, y_max=160, y_suffix="",
        ref_lines=[(100, "2026 Median Worker Baseline (100)", "#cbd5e1"), (60, "Severe Poverty / Unrest Risk (60)", "#ef4444")],
    )

    write_svg_line_chart(
        OUT_DIR / "chart2_sovereign_debt_solvency.svg",
        "Simulation 3B: UK Sovereign Debt-to-GDP Trajectory Across Fiscal Regimes",
        "Starting Debt = 100% GDP | Bond vigilante yield spike triggered when deficits/debt lose credibility",
        "Years Elapsed",
        "Sovereign Debt-to-GDP (%)",
        [
            (p.name, colors[p.id], list(zip(res_3a[p.id]["history"]["year"], res_3a[p.id]["history"]["debt_to_gdp"])))
            for p in POLICIES
        ],
        x_min=0, x_max=15, y_min=50, y_max=300, y_suffix="%",
        ref_lines=[(100, "2026 Starting Debt (100%)", "#64748b"), (180, "Sovereign Gilt Crisis Zone (180%)", "#ef4444")],
    )

    write_svg_line_chart(
        OUT_DIR / "chart3_brain_drain_cliff.svg",
        "Simulation 3C: The 3% Elite Crew Brain-Drain Paradox (Sim 1 MRO Coupling)",
        "Taxing the scarce 3% human MRO/care crew above rival AI regions (20%) triggers emigration & GDP loss",
        "Effective Tax Rate on 3% Human Crew (%)",
        "Year-15 Index (GDP & 97% Living Standard, 2026 = 100)",
        [
            ("Year-15 Real GDP (2026 = 100)", "#38bdf8", [(r["elite_tax_pct"], r["yr15_real_gdp"]) for r in res_3c]),
            ("97% Real Citizen Living Standard (2026 = 100)", "#10b981", [(r["elite_tax_pct"], r["yr15_rcls_97"]) for r in res_3c]),
            ("3% Human Crew Retained (%)", "#f43f5e", [(r["elite_tax_pct"], r["yr15_elite_retention"]) for r in res_3c]),
        ],
        x_min=15, x_max=70, y_min=20, y_max=150, y_suffix="",
        ref_lines=[(100, "2026 Baseline (100)", "#64748b")],
    )

    # Save JSON + CSV
    summary_3a = {k: {mk: mv for mk, mv in v.items() if mk != "history"} for k, v in res_3a.items()}
    with open(OUT_DIR / "sim03_summary.json", "w", encoding="utf-8") as f:
        json.dump({"exp3a": summary_3a, "exp3b_timing": res_3b, "exp3c_brain_drain": res_3c}, f, indent=2)

    with open(OUT_DIR / "exp3a_policies.csv", "w", newline="", encoding="utf-8") as f:
        fields = list(next(iter(summary_3a.values())).keys())
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for v in summary_3a.values():
            writer.writerow(v)


if __name__ == "__main__":
    main()
