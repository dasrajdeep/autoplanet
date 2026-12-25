"""
AutoPlanet — Simulation 5: Financial & Real Estate Balance-Sheet Transition (SIC K, L)
======================================================================================
Models the 15-year quarterly (2026 -> 2041) balance-sheet stress across UK commercial
banks, residential mortgages, commercial real estate (CRE), pension funds (DB/DC),
and insurance underwriting as 97% of wage employment is displaced by AI.

Empirical UK Calibration (Bank of England / FCA / ONS / PPF):
  - Residential Mortgage Book: £1,750B (~91% of UK household debt; 2-5 yr UK fixed resets)
  - UK Housing Stock Market Value: £8,500B (avg house ~£273k; avg LTV ~48%, high-LTV tail 22%)
  - Commercial Real Estate (CRE) Bank Loans: £250B (offices & high-street retail exposed to AI)
  - Corporate / SME Legacy Bank Loans: £450B
  - Sovereign Gilt Holdings on Bank Balance Sheets: £350B
  - UK Banking Sector CET1 Capital: £470B on £3,120B Risk-Weighted Assets -> 15.1% CET1 Ratio
      * BoE regulatory buffer threshold: 10.5% CET1
      * Systemic banking stress threshold: 9.5% CET1
      * Resolution / insolvency threshold: 7.0% CET1
  - UK Pension Assets: £3,200B (~£1,400B Private DB w/ LDI gilt exposure, ~£700B Private DC,
    ~£1,100B Public/Other)

Experiments:
  5A. 5 Financial Transition Architectures Head-to-Head (15-Year Quarterly):
        1. laissez_faire_unmanaged      (Wage collapse + CRE crash + 9.4% gilt shock)
        2. naive_ai_tax_gilt_crash      (Capital flight + 16.8% gilt/LDI meltdown)
        3. hybrid_fast_lvt_no_bridge    (Sim 3 winning fiscal policy WITHOUT bank/mortgage bridge!)
        4. hybrid_managed_transition    (12-yr deferred LVT + Dividend-backed refinancing + CRE rezoning)
        5. sovereign_mortgage_jubilee   (Shared-equity mortgage swap into Citizen Housing Trust)
  5B. LVT Phase-In Speed vs. UK Bank CET1 & Negative Equity Sweep (1 yr -> 15 yrs, w/ & w/o deferral).
  5C. Pension & Insurance Structural Recomposition (DB Funding, DC Extinction -> SWF, Liability Shift).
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
class FinTransitionSpec:
    id: str
    name: str
    # Coupled macro trajectory anchors from Simulation 3:
    yr15_hh97_cash_ratio: float      # Year-15 cash income of 97% households relative to 2026 (1.0 = parity)
    peak_gilt_yield: float           # Peak UK gilt yield during transition (0.042 = calm, 0.168 = crisis)
    lvt_gdp_target: float            # Target LVT (% of GDP)
    lvt_phase_years: float           # Years over which residential LVT phases in
    lvt_deferral_enabled: bool       # Allow existing mortgaged owners to defer LVT until sale/estate
    dividend_underwriting: bool      # BoE/FCA rule permitting UBI/SWF cash flows for mortgage refi
    cre_rezoning_support: float      # 0..1 speed of rezoning empty offices/retail to housing/compute
    mortgage_jubilee_share: float    # Fraction of stressed mortgages swapped into Sovereign Shared Equity
    global_equity_growth_yr: float   # Annual real return on global AI equities (pension/SWF assets)


ARCHITECTURES: List[FinTransitionSpec] = [
    FinTransitionSpec(
        id="laissez_faire_unmanaged",
        name="1. Laissez-Faire Unmanaged (Sim 3 Policy 1)",
        yr15_hh97_cash_ratio=0.28,
        peak_gilt_yield=0.094,
        lvt_gdp_target=0.00,
        lvt_phase_years=15.0,
        lvt_deferral_enabled=False,
        dividend_underwriting=False,
        cre_rezoning_support=0.10,
        mortgage_jubilee_share=0.0,
        global_equity_growth_yr=0.065,
    ),
    FinTransitionSpec(
        id="naive_ai_tax_gilt_crash",
        name="2. Naive 60% AI Tax (Gilt & LDI Meltdown)",
        yr15_hh97_cash_ratio=0.72,
        peak_gilt_yield=0.168,
        lvt_gdp_target=0.02,
        lvt_phase_years=3.0,
        lvt_deferral_enabled=False,
        dividend_underwriting=False,
        cre_rezoning_support=0.10,
        mortgage_jubilee_share=0.0,
        global_equity_growth_yr=0.055,
    ),
    FinTransitionSpec(
        id="hybrid_fast_lvt_no_bridge",
        name="3. Three-Layer Hybrid — Fast 3-Yr LVT (No Bank Bridge)",
        yr15_hh97_cash_ratio=1.22,
        peak_gilt_yield=0.045,
        lvt_gdp_target=0.09,
        lvt_phase_years=3.0,      # Fast 3-year LVT slams capitalized land values!
        lvt_deferral_enabled=False,
        dividend_underwriting=False,  # Legacy mortgage rules reject non-wage dividends at 2-5 yr refi!
        cre_rezoning_support=0.20,
        mortgage_jubilee_share=0.0,
        global_equity_growth_yr=0.070,
    ),
    FinTransitionSpec(
        id="hybrid_managed_transition",
        name="4. Three-Layer Hybrid — Managed Balance-Sheet Bridge",
        yr15_hh97_cash_ratio=1.22,
        peak_gilt_yield=0.043,
        lvt_gdp_target=0.09,
        lvt_phase_years=12.0,     # Gradual 12-year residential phase-in
        lvt_deferral_enabled=True,    # Equity deferral option prevents forced cash-flow foreclosure
        dividend_underwriting=True,   # BoE/FCA accepts Citizen SWF/UBI cash flow at mortgage resets
        cre_rezoning_support=0.75,    # Fast conversion of obsolete offices to housing/edge compute
        mortgage_jubilee_share=0.0,
        global_equity_growth_yr=0.070,
    ),
    FinTransitionSpec(
        id="sovereign_mortgage_jubilee",
        name="5. Sovereign Shared-Equity Mortgage Jubilee",
        yr15_hh97_cash_ratio=1.20,
        peak_gilt_yield=0.056,    # Slight gilt yield bump from +£350B one-off sovereign swap
        lvt_gdp_target=0.09,
        lvt_phase_years=6.0,
        lvt_deferral_enabled=True,
        dividend_underwriting=True,
        cre_rezoning_support=0.75,
        mortgage_jubilee_share=0.55,  # State absorbs 55% of high-LTV mortgages into Citizen Housing Trust
        global_equity_growth_yr=0.070,
    ),
]


def logistic(t: float, mid: float, k: float) -> float:
    return 1.0 / (1.0 + math.exp(-k * (t - mid)))


def run_finance_sim(spec: FinTransitionSpec, years: int = 15) -> dict:
    """
    15-year quarterly balance-sheet simulation grounded in BoE/FCA/ONS UK banking,
    housing, CRE, pension, and insurance stocks (in £ Billions, 2026 real terms).
    """
    quarters = years * 4
    dt = 0.25

    # Initial UK Balance-Sheet Stocks (£ Billions)
    uk_gdp_bn = 2750.0            # ~£2.75T UK nominal GDP baseline
    cet1_bn = 470.0               # BoE actual UK commercial bank CET1 capital
    rwa_bn = 3120.0               # BoE actual Risk-Weighted Assets -> 15.06% CET1
    res_mortgage_bn = 1750.0      # BoE/FCA actual residential mortgage stock
    cre_loans_bn = 250.0          # Commercial real estate bank loan book
    corp_sme_loans_bn = 450.0     # Legacy corporate/SME loans (partly exposed to disrupted SMEs)
    bank_gilts_bn = 350.0         # Sovereign gilt holdings on bank balance sheets

    # UK Pension stocks (£ Billions)
    db_assets_bn = 1400.0
    db_liab_bn = 1350.0           # Slightly overfunded entering 2026 (~103.7% funding ratio)
    dc_assets_bn = 700.0          # Private DC workplace pots

    # Price indices (2026 = 100.0)
    house_price_idx = 100.0
    cre_price_idx = 100.0

    # Cumulative losses tracked (£B)
    cum_res_loss_bn = 0.0
    cum_cre_loss_bn = 0.0
    cum_corp_loss_bn = 0.0
    cum_gilt_loss_bn = 0.0
    jubilee_sovereign_cost_bn = 0.0
    jubilee_executed = False

    # Insurance premium shares (normalized to 100 = 2026 UK non-life insurance market)
    # 2026 split: 45% Motor/Employer/Personal Liability, 35% Property/Weather, 20% Commercial/Cyber
    ins_legacy_motor_emp = 45.0
    ins_weather_prop = 35.0
    ins_ai_cyber_systemic = 20.0

    hist: Dict[str, List[float]] = {
        "year": [],
        "cet1_ratio_pct": [],
        "cet1_bn": [],
        "house_price_idx": [],
        "cre_price_idx": [],
        "neg_equity_pct": [],       # % of mortgaged UK households in negative equity
        "res_default_rate_pct": [], # Annualized residential mortgage default rate
        "db_funding_ratio_pct": [],
        "dc_annual_inflow_bn": [],
        "bank_bailout_need_bn": [],
    }

    min_cet1_ratio = 15.06
    banking_stress = False         # CET1 < 9.5%
    banking_insolvency = False     # CET1 < 7.0%
    ldi_crisis = False             # DB funding < 75% or gilt spike > 10%
    peak_neg_equity_pct = 1.5

    prev_gilt_yield = 0.042

    for q in range(quarters + 1):
        t = q * dt

        # 1. Automation Diffusion S-Curve (matches Simulation 3: 0% -> 97% by Yr 15)
        auto = (logistic(t, 6.5, 0.55) - logistic(0.0, 6.5, 0.55)) / (
            logistic(15.0, 6.5, 0.55) - logistic(0.0, 6.5, 0.55)
        )
        auto = max(0.0, min(1.0, auto))

        # Gilt yield path (rises smoothly toward peak around Yr 9-12 in crisis regimes)
        gilt_ramp = logistic(t, 8.5, 0.65)
        gilt_yield = 0.042 + (spec.peak_gilt_yield - 0.042) * gilt_ramp
        dgilt = gilt_yield - prev_gilt_yield
        prev_gilt_yield = gilt_yield

        # Household 97% cash income ratio trajectory (1.0 in 2026 -> spec.yr15_hh97_cash_ratio)
        hh_income_ratio = 1.0 + (spec.yr15_hh97_cash_ratio - 1.0) * auto

        # 2. LVT Phase-in & Capitalization Into Residential House Prices
        # Real-world economics: An annual LVT on land (~55% of UK house value) capitalizes at ~15-18x
        # into lower upfront land prices! 9% GDP LVT capitalizes into ~28% lower nominal house prices
        # UNLESS softened by gradual phase-in + equity deferral!
        lvt_progress = min(1.0, t / max(0.5, spec.lvt_phase_years))
        eff_lvt_gdp = spec.lvt_gdp_target * lvt_progress
        deferral_softener = 0.50 if spec.lvt_deferral_enabled else 1.0
        # Fast phase-in causes an additional market-panic liquidity overshoot in land pricing
        speed_overshoot = 1.0 + (0.28 * max(0.0, (6.0 - spec.lvt_phase_years) / 5.0) if not spec.lvt_deferral_enabled else 0.0)
        lvt_price_hit = (eff_lvt_gdp / 0.09) * 0.28 * deferral_softener * speed_overshoot

        # Income/demand + mortgage-rate effect on house prices
        rate_hit = max(0.0, (gilt_yield - 0.042) * 3.2)
        income_effect = 0.55 * (hh_income_ratio - 1.0)
        prefab_supply_hit = 0.10 * auto if spec.lvt_gdp_target > 0.05 else 0.0

        # Target house price index
        target_hpi = 100.0 * max(0.35, 1.0 + income_effect - lvt_price_hit - rate_hit - prefab_supply_hit)
        # Markets capitalize announced tax & rate shocks quickly (within ~1-2 years)
        house_price_idx += (target_hpi - house_price_idx) * 1.15 * dt

        # 3. Commercial Real Estate (CRE) Valuation Collapse (Offices & High-Street Retail!)
        cre_structural_drop = 0.68 * auto * (1.0 - 0.55 * spec.cre_rezoning_support)
        target_cre = 100.0 * max(0.25, 1.0 - cre_structural_drop - rate_hit * 0.8)
        cre_price_idx += (target_cre - cre_price_idx) * 0.85 * dt

        # 4. Sovereign Shared-Equity Mortgage Jubilee (if enabled, triggers around Year 4 as automation accelerates)
        if spec.mortgage_jubilee_share > 0.0 and not jubilee_executed and t >= 4.0:
            # State buys out high-LTV / vulnerable mortgages at par from banks into a Citizen Housing Trust
            swapped_bn = res_mortgage_bn * spec.mortgage_jubilee_share * 0.36  # ~36% of book is high-LTV/vulnerable
            res_mortgage_bn -= swapped_bn
            rwa_bn -= swapped_bn * 0.35  # Residential mortgages carry ~35% risk weight
            jubilee_sovereign_cost_bn = swapped_bn
            jubilee_executed = True

        # 5. Negative Equity & Residential Mortgage Defaults (UK 2-5 Year Fixed-Rate Refinancing Cliff!)
        # In 2026 UK, ~22% of mortgaged borrowers sit at 75-95% LTV; as HPI drops, negative equity surges
        hpi_drop = max(0.0, (100.0 - house_price_idx) / 100.0)
        neg_equity_pct = min(75.0, 1.5 + 145.0 * (hpi_drop ** 1.35))
        if spec.mortgage_jubilee_share > 0.0 and jubilee_executed:
            neg_equity_pct *= (1.0 - 0.65 * spec.mortgage_jubilee_share)
        peak_neg_equity_pct = max(peak_neg_equity_pct, neg_equity_pct)

        # Drivers of quarterly residential mortgage default:
        # (a) Cash-flow affordability squeeze (income collapse + mortgage rate jump)
        income_shortfall = max(0.0, 0.92 - hh_income_ratio)
        rate_squeeze = max(0.0, gilt_yield - 0.055)
        # (b) UK Refinancing Cliff! Every year ~28% of UK mortgages reset off 2-5 yr fixes.
        # If legacy banks refuse to underwrite non-wage UBI/SWF dividends (`not dividend_underwriting`),
        # displaced borrowers rolling off fixes get trapped on punitive SVR rates & default!
        refi_cliff_stress = 0.0 if spec.dividend_underwriting else (0.45 * auto * (0.35 + 0.65 * min(1.0, hpi_drop * 2.5)))
        # (c) Un-deferred residential LVT cash-flow squeeze on mortgaged owners
        lvt_cash_squeeze = 0.0 if spec.lvt_deferral_enabled else (eff_lvt_gdp * 1.4)

        ann_res_default = (
            0.004  # Baseline 0.4% UK arrears/default
            + 0.24 * (income_shortfall ** 1.2)
            + 0.65 * rate_squeeze
            + 0.11 * refi_cliff_stress
            + 0.22 * lvt_cash_squeeze * (0.25 + 0.75 * hpi_drop)
        )
        # Jubilee shields the riskiest mortgage tail
        if spec.mortgage_jubilee_share > 0.0 and jubilee_executed:
            ann_res_default *= (1.0 - 0.60 * spec.mortgage_jubilee_share)
        ann_res_default = min(0.30, ann_res_default)

        # Loss Given Default (LGD) strictly bounded by physical collateral recovery (cannot exceed 55% on UK homes)
        res_lgd = min(0.55, 0.10 + 0.95 * hpi_drop)
        # Strict loan-book accounting: defaulted principal exits the book once (cannot default twice!)
        q_res_defaulted_principal = min(res_mortgage_bn, res_mortgage_bn * (ann_res_default * dt))
        q_res_loss = q_res_defaulted_principal * res_lgd

        # 6. CRE & Legacy SME Corporate Loan Losses (strict principal conservation)
        cre_drop = max(0.0, (100.0 - cre_price_idx) / 100.0)
        ann_cre_default = min(0.32, 0.01 + 0.30 * (cre_drop ** 1.25) + 0.45 * rate_squeeze)
        cre_lgd = min(0.68, 0.22 + 0.85 * cre_drop)
        q_cre_defaulted_principal = min(cre_loans_bn, cre_loans_bn * (ann_cre_default * dt))
        q_cre_loss = q_cre_defaulted_principal * cre_lgd

        # Legacy SME/Corporate disruption (white-collar/retail SMEs disrupted mid-transition)
        mid_transition_wave = 4.0 * auto * (1.0 - auto)
        ann_corp_default = min(0.22, 0.012 + 0.055 * mid_transition_wave + 0.40 * rate_squeeze)
        q_corp_defaulted_principal = min(corp_sme_loans_bn, corp_sme_loans_bn * (ann_corp_default * dt))
        q_corp_loss = q_corp_defaulted_principal * 0.45

        # 7. Bank Sovereign Gilt Portfolio Mark-to-Market Shock (duration ~6 yrs on £350B)
        q_gilt_loss = max(0.0, bank_gilts_bn * 6.0 * dgilt * 0.65)
        bank_gilts_bn = max(100.0, bank_gilts_bn - q_gilt_loss)

        # 8. Bank Pre-Provision Operating Profit (BoE empirical UK banking net pre-provision profit ~£32B/yr,
        # compressed as non-performing loans stop paying interest & AI fintech erodes retail NIMs!)
        npl_income_drag = max(0.30, 1.0 - 2.8 * ann_res_default - 0.9 * ann_cre_default)
        pre_prov_profit_q = (32.0 * dt) * max(0.45, 1.0 - 0.32 * auto) * max(0.45, hh_income_ratio) * npl_income_drag

        # Update CET1 Capital & RWAs (strict principal exit + Basel IRB collateral RWA inflation)
        total_q_loss = q_res_loss + q_cre_loss + q_corp_loss + q_gilt_loss
        net_q_earnings = pre_prov_profit_q - total_q_loss
        if net_q_earnings > 0 and (cet1_bn / max(1.0, rwa_bn)) > 0.13:
            cet1_bn += net_q_earnings * 0.30
        else:
            cet1_bn += net_q_earnings

        res_mortgage_bn = max(0.0, res_mortgage_bn - q_res_defaulted_principal)
        cre_loans_bn = max(0.0, cre_loans_bn - q_cre_defaulted_principal)
        corp_sme_loans_bn = max(0.0, corp_sme_loans_bn - q_corp_defaulted_principal)
        # Surviving loan RWA shrinks only partially with write-offs, while falling collateral inflates Basel IRB risk weights!
        rwa_inflation = 1.0 + 0.85 * hpi_drop + 0.35 * cre_drop
        eff_rwa_bn = max(2100.0, rwa_bn * rwa_inflation)
        cet1_ratio_pct = (cet1_bn / eff_rwa_bn) * 100.0

        min_cet1_ratio = min(min_cet1_ratio, cet1_ratio_pct)
        if cet1_ratio_pct < 9.5:
            banking_stress = True
        if cet1_ratio_pct < 7.0:
            banking_insolvency = True

        # Capital injection needed to restore banks to BoE 10.5% regulatory floor
        bailout_need_bn = max(0.0, 0.105 * eff_rwa_bn - cet1_bn)

        cum_res_loss_bn += q_res_loss
        cum_cre_loss_bn += q_cre_loss
        cum_corp_loss_bn += q_corp_loss
        cum_gilt_loss_bn += q_gilt_loss

        # 9. UK Pension Sector Dynamics (DB Leveraged LDI + DC Payroll-Contribution Extinction!)
        # DB Assets: ~55% gilts/LDI derivatives, ~25% global equities, ~20% alt/CRE
        db_gilt_ret = (gilt_yield * dt) - (11.0 * dgilt * 0.85)
        db_eq_ret = spec.global_equity_growth_yr * dt
        db_cre_ret = -0.35 * max(0.0, cre_drop) * dt
        db_assets_bn *= (1.0 + 0.55 * db_gilt_ret + 0.25 * db_eq_ret + 0.20 * db_cre_ret)
        # DB liabilities (real inflation-linked pension obligations): moderate discount sensitivity,
        # capped because sovereign gilt crises carry inflation expectations!
        eff_disc_shift = min(0.005, max(-0.005, dgilt * 0.45))
        db_liab_bn *= (1.0 + 0.032 * dt - 8.0 * eff_disc_shift)
        # 2022-Style LDI Margin-Call Fire-Sale Destruction when gilt yields surge above 7%!
        if gilt_yield > 0.070 and dgilt > 0.001:
            ldi_haircut = min(0.12, 6.5 * dgilt * (1.0 + (gilt_yield - 0.070) * 8.0))
            db_assets_bn *= (1.0 - ldi_haircut)
        db_funding_pct = (db_assets_bn / max(100.0, db_liab_bn)) * 100.0
        if db_funding_pct < 80.0 or gilt_yield > 0.090:
            ldi_crisis = True

        # Private DC Workplace Pensions: ~£110B/yr baseline payroll auto-enrolment inflows vanish as wages fall!
        dc_annual_inflow_bn = 110.0 * (1.0 - 0.94 * auto)
        dc_assets_bn = dc_assets_bn * (1.0 + (0.65 * spec.global_equity_growth_yr + 0.35 * gilt_yield) * dt) + (dc_annual_inflow_bn - 35.0) * dt

        # 10. UK Insurance Underwriting Recomposition (Motor/Employer shrinks; Cyber/AI/Weather Tail surges)
        ins_legacy_motor_emp = 45.0 * (1.0 - 0.78 * auto)
        ins_weather_prop = 35.0 * (1.0 + 0.35 * auto)
        ins_ai_cyber_systemic = 20.0 * (1.0 + 2.60 * auto)

        hist["year"].append(round(t, 2))
        hist["cet1_ratio_pct"].append(cet1_ratio_pct)
        hist["cet1_bn"].append(cet1_bn)
        hist["house_price_idx"].append(house_price_idx)
        hist["cre_price_idx"].append(cre_price_idx)
        hist["neg_equity_pct"].append(neg_equity_pct)
        hist["res_default_rate_pct"].append(ann_res_default * 100.0)
        hist["db_funding_ratio_pct"].append(db_funding_pct)
        hist["dc_annual_inflow_bn"].append(dc_annual_inflow_bn)
        hist["bank_bailout_need_bn"].append(bailout_need_bn)

    total_credit_gilt_losses = cum_res_loss_bn + cum_cre_loss_bn + cum_corp_loss_bn + cum_gilt_loss_bn
    peak_bailout_bn = max(hist["bank_bailout_need_bn"])
    total_fiscal_intervention_gdp = ((peak_bailout_bn + jubilee_sovereign_cost_bn) / uk_gdp_bn) * 100.0

    return {
        "id": spec.id,
        "name": spec.name,
        "min_cet1_pct": round(min_cet1_ratio, 2),
        "yr15_cet1_pct": round(hist["cet1_ratio_pct"][-1], 2),
        "min_hpi": round(min(hist["house_price_idx"]), 1),
        "yr15_hpi": round(hist["house_price_idx"][-1], 1),
        "yr15_cre": round(hist["cre_price_idx"][-1], 1),
        "peak_neg_equity_pct": round(peak_neg_equity_pct, 1),
        "peak_res_default_pct": round(max(hist["res_default_rate_pct"]), 2),
        "cum_res_loss_bn": round(cum_res_loss_bn, 1),
        "cum_cre_loss_bn": round(cum_cre_loss_bn, 1),
        "cum_gilt_loss_bn": round(cum_gilt_loss_bn, 1),
        "total_bank_losses_bn": round(total_credit_gilt_losses, 1),
        "peak_bailout_bn": round(peak_bailout_bn, 1),
        "jubilee_cost_bn": round(jubilee_sovereign_cost_bn, 1),
        "sovereign_intervention_pct_gdp": round(total_fiscal_intervention_gdp, 1),
        "banking_stress": banking_stress,
        "banking_insolvency": banking_insolvency,
        "ldi_crisis": ldi_crisis,
        "yr15_db_funding_pct": round(hist["db_funding_ratio_pct"][-1], 1),
        "yr15_dc_inflow_bn": round(hist["dc_annual_inflow_bn"][-1], 1),
        "yr15_insurance_mix": {
            "legacy_motor_employer": round(ins_legacy_motor_emp, 1),
            "weather_property": round(ins_weather_prop, 1),
            "ai_cyber_systemic": round(ins_ai_cyber_systemic, 1),
        },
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
    y_suffix: str = "%",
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
        f'<text x="{ML}" y="34" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="18" font-weight="700">{title}</text>',
        f'<text x="{ML}" y="56" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12.5">{subtitle}</text>',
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
        lines.append(f'<text x="{lx+28}" y="{row_y+4}" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="11.8">{name}</text>')

    lines.append("</svg>")
    filepath.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # =========================================================================
    # EXPERIMENT 5A: 5 Financial Transition Architectures Head-to-Head
    # =========================================================================
    res_5a = {a.id: run_finance_sim(a) for a in ARCHITECTURES}
    print("=== EXPERIMENT 5A: UK BANKING & REAL ESTATE BALANCE-SHEET TRANSITION (2026 -> 2041) ===")
    print(
        f"{'Architecture':55s} | {'MinCET1':>7s} | {'MinHPI':>6s} | {'NegEq%':>6s} | "
        f"{'TotLoss':>8s} | {'Bailout':>8s} | {'IntvGDP':>7s} | {'Insolv':>6s}"
    )
    for a in ARCHITECTURES:
        r = res_5a[a.id]
        print(
            f"{a.name:55s} | {r['min_cet1_pct']:6.2f}% | {r['min_hpi']:6.1f} | {r['peak_neg_equity_pct']:5.1f}% | "
            f"£{r['total_bank_losses_bn']:6.0f}B | £{r['peak_bailout_bn']:6.0f}B | "
            f"{r['sovereign_intervention_pct_gdp']:6.1f}% | {str(r['banking_insolvency']):>6s}"
        )

    # =========================================================================
    # EXPERIMENT 5B: LVT Phase-In Speed & Deferral Sweep (Under Three-Layer Hybrid)
    # =========================================================================
    print("\n=== EXPERIMENT 5B: LVT PHASE-IN SPEED vs UK BANK CET1 & NEGATIVE EQUITY ===")
    base_h = next(a for a in ARCHITECTURES if a.id == "hybrid_managed_transition")
    exp5b = []
    phase_years_list = [1, 2, 3, 5, 8, 12, 15]
    for defer in [False, True]:
        for div_uw in [False, True]:
            if defer != div_uw:
                continue  # Compare Unbridged (defer=F, div=F) vs Bridged (defer=T, div=T) cleanly
            label = "Bridged (Deferral + Div-Refi)" if defer else "Unbridged (Immediate LVT + Legacy Refi)"
            for py in phase_years_list:
                sp = FinTransitionSpec(**{
                    **base_h.__dict__,
                    "lvt_phase_years": float(py),
                    "lvt_deferral_enabled": defer,
                    "dividend_underwriting": div_uw,
                })
                r = run_finance_sim(sp)
                row = {
                    "mode": "bridged" if defer else "unbridged",
                    "lvt_phase_years": py,
                    "min_cet1_pct": r["min_cet1_pct"],
                    "peak_neg_equity_pct": r["peak_neg_equity_pct"],
                    "total_bank_losses_bn": r["total_bank_losses_bn"],
                    "peak_bailout_bn": r["peak_bailout_bn"],
                }
                exp5b.append(row)
                print(
                    f"  {label:40s} | Phase={py:2d}yr | MinCET1={row['min_cet1_pct']:5.2f}% | "
                    f"NegEq={row['peak_neg_equity_pct']:4.1f}% | Losses=£{row['total_bank_losses_bn']:5.0f}B | Bailout=£{row['peak_bailout_bn']:4.0f}B"
                )

    # =========================================================================
    # EXPERIMENT 5C: Pension & Insurance Structural Recomposition Summary
    # =========================================================================
    print("\n=== EXPERIMENT 5C: UK PENSION & INSURANCE TRANSITION (Year 15) ===")
    for a in ARCHITECTURES:
        r = res_5a[a.id]
        ins = r["yr15_insurance_mix"]
        print(
            f"  {a.id:28s} | DB Funding={r['yr15_db_funding_pct']:5.1f}% (LDI Crisis={str(r['ldi_crisis']):5s}) | "
            f"DC Payroll Inflow=£{r['yr15_dc_inflow_bn']:4.1f}B/yr (down from £110B) | "
            f"Ins Mix [Motor/Emp={ins['legacy_motor_employer']}, Weather={ins['weather_property']}, AI/Cyber={ins['ai_cyber_systemic']}]"
        )

    # Charts
    colors = {
        "laissez_faire_unmanaged": "#94a3b8",
        "naive_ai_tax_gilt_crash": "#f43f5e",
        "hybrid_fast_lvt_no_bridge": "#f59e0b",
        "hybrid_managed_transition": "#10b981",
        "sovereign_mortgage_jubilee": "#38bdf8",
    }

    write_svg_line_chart(
        OUT_DIR / "chart1_bank_cet1_solvency.svg",
        "Simulation 5A: UK Commercial Banking CET1 Capital Ratio Across Transitions",
        "BoE baseline: £470B CET1 on £3.12T RWAs (15.1%) | £1.75T mortgages + £250B CRE + £350B gilts",
        "Years Elapsed (2026 -> 2041, 0% -> 97% AI Displacement)",
        "UK Banking Sector CET1 Ratio (%)",
        [
            (a.name, colors[a.id], list(zip(res_5a[a.id]["history"]["year"], res_5a[a.id]["history"]["cet1_ratio_pct"])))
            for a in ARCHITECTURES
        ],
        x_min=0, x_max=15, y_min=0, y_max=18, y_suffix="%",
        ref_lines=[
            (10.5, "BoE Regulatory Buffer (10.5%)", "#38bdf8"),
            (7.0, "Bank Resolution / Insolvency Threshold (7.0%)", "#ef4444"),
        ],
    )

    write_svg_line_chart(
        OUT_DIR / "chart2_housing_and_negative_equity.svg",
        "Simulation 5B: UK Mortgaged Households in Negative Equity (%)",
        "Capitalization of 9%-GDP LVT + mortgage refi cliff vs. Managed Balance-Sheet Bridge",
        "Years Elapsed (2026 -> 2041)",
        "Mortgaged UK Households in Negative Equity (%)",
        [
            (a.name, colors[a.id], list(zip(res_5a[a.id]["history"]["year"], res_5a[a.id]["history"]["neg_equity_pct"])))
            for a in ARCHITECTURES
        ],
        x_min=0, x_max=15, y_min=0, y_max=60, y_suffix="%",
        ref_lines=[(15, "2008-Scale Housing Stress (~15%)", "#f59e0b")],
    )

    write_svg_line_chart(
        OUT_DIR / "chart3_lvt_phasein_bank_frontier.svg",
        "Simulation 5C: LVT Phase-In Speed vs. Minimum UK Bank CET1 Ratio",
        "Under Three-Layer Hybrid (9% GDP LVT) | Proving why fiscal policy requires a financial bridge",
        "Residential LVT Phase-In Duration (Years)",
        "Minimum UK Bank CET1 Ratio Over 15 Years (%)",
        [
            ("Bridged (LVT Equity Deferral + Dividend Refi Mandate)", "#10b981",
             [(r["lvt_phase_years"], r["min_cet1_pct"]) for r in exp5b if r["mode"] == "bridged"]),
            ("Unbridged (Immediate Cash LVT + Legacy Wage Refi Rules)", "#f43f5e",
             [(r["lvt_phase_years"], r["min_cet1_pct"]) for r in exp5b if r["mode"] == "unbridged"]),
        ],
        x_min=1, x_max=15, y_min=4, y_max=16, y_suffix="%",
        ref_lines=[
            (10.5, "BoE Regulatory Buffer (10.5%)", "#38bdf8"),
            (7.0, "Insolvency Threshold (7.0%)", "#ef4444"),
        ],
    )

    # Save JSON + CSV
    summary_5a = {k: {mk: mv for mk, mv in v.items() if mk != "history"} for k, v in res_5a.items()}
    with open(OUT_DIR / "sim05_summary.json", "w", encoding="utf-8") as f:
        json.dump({"exp5a": summary_5a, "exp5b_lvt_phasein": exp5b}, f, indent=2)

    with open(OUT_DIR / "exp5a_finance.csv", "w", newline="", encoding="utf-8") as f:
        fields = [k for k in next(iter(summary_5a.values())).keys() if k != "yr15_insurance_mix"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for v in summary_5a.values():
            writer.writerow({k: v[k] for k in fields})


if __name__ == "__main__":
    main()
