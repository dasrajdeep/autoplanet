"""
AutoPlanet — Simulation 4: Disaggregated Manufacturing Chokepoints &
Inter-Regional AI Trade Protocol (SIC C + EXT)
====================================================================
Addresses the aggregate-import blind spot discovered in Simulation 2C by
explicitly modeling four empirically grounded, zero-substitutability UK
supply-chain chokepoints across a 4-region AI-trading world:

  1. Leading-Edge Semiconductors / AI GPUs (CHIPS): ~0% domestic UK fab;
     78% East Asia Fab Hub; 22% Allied Secondary; 3-5 yr fab build ($20B+);
     high obsolescence (~22%/yr hardware turnover in AI compute clusters).
  2. Rare-Earth Permanent Magnets / NdFeB (RARE_EARTH): ~0% domestic UK
     midstream separation/magnets; 85% Eurasia Midstream Monopoly; 7-15 yr
     mine-to-magnet (3-5 yr allied separation + urban recycling); essential
     for robotic actuators, EV freight, and offshore wind turbines.
  3. Grain-Oriented Electrical Steel (GOES): ~10% domestic UK; 55% East Asia,
     45% Allied; essential for HV power grid transformers & motors.
  4. Active Pharmaceutical Ingredients & Pure Chemicals (APIs): ~15% domestic
     UK; 65% Eurasia/Asia, 35% Allied; critical for NHS/Health & Water plants.

Experiments:
  4A. Single-Chokepoint 2-Year Embargo (90-100% cut in Years 2-4):
        Compares `Modular + 3% Human Crew` vs `Greenfield 0%-Human Scrap-and-Replace`
        (testing whether Scrap-and-Replace drains chokepoint stockpiles faster!).
  4B. Dual-Chokepoint Geopolitical Flashpoint (Indo-Pacific / Midstream Crisis):
        Simultaneous 85% Chips + 85% Rare Earths + 70% APIs cutoff for 24 months
        across 4 UK Resilience Architectures:
          - jit_status_quo (2-3 mo JIT inventory, 0% urban recycling)
          - strategic_stockpile_18m (18-mo stockpile + obsolescence carrying cost)
          - friendshoring_circular (allied multi-sourcing + 55-65% urban recycling + 12-mo buffer)
          - domestic_autarky_reshoring (UK builds own fab/refinery/GOES/API over 4-8 yrs)
  4C. Inter-Regional AI Trade Protocol Comparison:
        - sovereign_fiat_fx (FX shock + sanctions freeze risk + VAT leakage)
        - ai_clearinghouse_mwh_flop (Energy/Compute basket + cryptographic Dest-VAT + IoT Oracles)
        - bilateral_barter_swaps (high matching friction, low freeze risk)
  4D. Sovereignty Insurance Frontier: Peacetime Net GDP Cost vs Crisis Trough GDP.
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
class ChokepointSpec:
    id: str
    name: str
    domestic_base_share: float     # UK baseline domestic share (0.0 - 0.15)
    east_asia_share: float         # Share supplied by East Asia Fab Hub
    eurasia_share: float           # Share supplied by Eurasia Midstream Monopoly
    allied_share: float            # Share supplied by Allied Bloc (US/EU/AU/NO)
    jit_stockpile_months: float    # Baseline just-in-time buffer (months of normal demand)
    annual_turnover_rate: float    # Fraction of active installed UK stock needing replacement/yr
    obsolescence_rate: float       # Annual value/usability decay of sitting stockpiles
    reshoring_build_years: float   # Empirical years to build sovereign UK capacity
    reshoring_capex_gdp_yr: float  # Annual % of GDP CapEx during reshoring buildout
    max_urban_recycling: float     # Max share recoverable via circular urban mining/recycling
    # Sector sensitivity weights (how sharply a shortage of this chokepoint degrades each UK macro pillar)
    hit_digital: float
    hit_energy: float
    hit_robotics_mfg: float
    hit_health_water: float


CHOKEPOINTS: List[ChokepointSpec] = [
    ChokepointSpec(
        id="CHIPS",
        name="Leading-Edge Semiconductors (AI GPUs)",
        domestic_base_share=0.00,  # UK has ARM design, ~0% leading-edge foundry
        east_asia_share=0.78,
        eurasia_share=0.04,
        allied_share=0.18,
        jit_stockpile_months=2.5,
        annual_turnover_rate=0.25, # 4-year server/AI accelerator lifecycle
        obsolescence_rate=0.18,    # Sitting GPUs lose frontier competitiveness fast!
        reshoring_build_years=4.5, # Empirical: 3-5 yrs + $20-25B per fab
        reshoring_capex_gdp_yr=0.018,
        max_urban_recycling=0.12,  # Can salvage/refurbish boards, cannot recycle into new 2nm silicon
        hit_digital=0.95,
        hit_energy=0.25,
        hit_robotics_mfg=0.65,
        hit_health_water=0.20,
    ),
    ChokepointSpec(
        id="RARE_EARTH",
        name="Rare-Earth Permanent Magnets (NdFeB)",
        domestic_base_share=0.00,  # UK 100% import-dependent on finished NdFeB magnets
        east_asia_share=0.08,
        eurasia_share=0.84,
        allied_share=0.08,
        jit_stockpile_months=2.0,
        annual_turnover_rate=0.16, # Robotic actuators, EV freight motors, wind generators
        obsolescence_rate=0.01,    # Magnets store almost indefinitely!
        reshoring_build_years=7.0, # Empirical: 7-15 yrs mine-to-magnet (6-7 yrs separation+magnet)
        reshoring_capex_gdp_yr=0.007,
        max_urban_recycling=0.62,  # High circular recovery possible from scrapped EVs/robots/turbines!
        hit_digital=0.15,
        hit_energy=0.55,           # Offshore wind turbines & grid actuators
        hit_robotics_mfg=0.92,     # Core actuator bottleneck for every robot & autonomous vehicle!
        hit_health_water=0.20,
    ),
    ChokepointSpec(
        id="GOES",
        name="Grain-Oriented Electrical Steel (Transformers)",
        domestic_base_share=0.10,
        east_asia_share=0.48,
        eurasia_share=0.17,
        allied_share=0.25,
        jit_stockpile_months=3.0,
        annual_turnover_rate=0.11, # HV grid transformers & large industrial motors (spiked by storms)
        obsolescence_rate=0.005,
        reshoring_build_years=4.0,
        reshoring_capex_gdp_yr=0.005,
        max_urban_recycling=0.45,  # Re-core / salvage from retired transformers
        hit_digital=0.25,
        hit_energy=0.95,           # Direct choke on power grid transformers!
        hit_robotics_mfg=0.40,
        hit_health_water=0.35,
    ),
    ChokepointSpec(
        id="APIS",
        name="Active Pharmaceutical Ingredients & Pure Chemicals",
        domestic_base_share=0.15,
        east_asia_share=0.10,
        eurasia_share=0.58,        # China + India API concentration
        allied_share=0.17,
        jit_stockpile_months=2.0,
        annual_turnover_rate=0.85, # Consumed continuously (drugs + water purification chemicals)!
        obsolescence_rate=0.25,    # Shelf-life expiry requires active stockpile rotation
        reshoring_build_years=3.5,
        reshoring_capex_gdp_yr=0.006,
        max_urban_recycling=0.05,  # Consumed chemically, cannot be recycled
        hit_digital=0.05,
        hit_energy=0.10,
        hit_robotics_mfg=0.25,     # Ultra-pure fab/industrial chemicals
        hit_health_water=0.95,     # Direct hit on NHS & water treatment!
    ),
]


@dataclass
class ResilienceStrategy:
    id: str
    name: str
    target_stockpile_months: float   # Strategic stockpile target (months of baseline demand)
    friendshoring_boost: float       # Reallocates monopoly exposure toward Allied Bloc (0..1)
    recycling_deployment: float      # Fraction of max_urban_recycling deployed (0..1)
    reshoring_enabled: bool          # Builds domestic UK capacity over empirical build years
    annual_insurance_cost_gdp: float # Standing OpEx/subsidy cost (% GDP) for diversification/recycling


STRATEGIES: List[ResilienceStrategy] = [
    ResilienceStrategy(
        id="jit_status_quo",
        name="1. JIT Status Quo (2-3 mo Buffer, No Recycling)",
        target_stockpile_months=2.5,
        friendshoring_boost=0.0,
        recycling_deployment=0.0,
        reshoring_enabled=False,
        annual_insurance_cost_gdp=0.000,
    ),
    ResilienceStrategy(
        id="strategic_stockpile_18m",
        name="2. Strategic Stockpile (18-Month Reserve)",
        target_stockpile_months=18.0,
        friendshoring_boost=0.10,
        recycling_deployment=0.15,
        reshoring_enabled=False,
        annual_insurance_cost_gdp=0.014,  # Storage + chip/API rotation & obsolescence cost
    ),
    ResilienceStrategy(
        id="friendshoring_circular",
        name="3. Friendshoring + Circular Urban Recycling (12m Buf)",
        target_stockpile_months=12.0,
        friendshoring_boost=0.45,         # Realistic allied multi-sourcing cap (US/EU/AU/JP)
        recycling_deployment=0.90,        # Automated robotic disassembly/magnet recovery
        reshoring_enabled=False,
        annual_insurance_cost_gdp=0.022,  # Allied price premium + circular recovery plants
    ),
    ResilienceStrategy(
        id="domestic_autarky_reshoring",
        name="4. Full Domestic Autarky Reshoring (4-7 yr Build)",
        target_stockpile_months=12.0,
        friendshoring_boost=0.25,
        recycling_deployment=0.75,
        reshoring_enabled=True,           # Builds UK fab, rare-earth plant, GOES mill, API plants
        annual_insurance_cost_gdp=0.032,  # Permanent scale-inefficiency + operating subsidy
    ),
]


@dataclass
class TradeProtocolSpec:
    id: str
    name: str
    tx_friction_gdp: float           # Transaction/matching overhead (% GDP)
    dest_vat_leakage: float          # Share of Destination Protocol VAT evaded/uncollected
    fx_crisis_amp: float             # Amplification of import/cost shock during geopolitical crisis
    sanctions_freeze_risk: float     # Additional import disruption during crisis from payment-rail freeze
    oracle_tamper_loss: float        # Physical-oracle cargo verification leakage (% trade value)


PROTOCOLS: List[TradeProtocolSpec] = [
    TradeProtocolSpec(
        id="sovereign_fiat_fx",
        name="A. Sovereign Fiat + Floating FX (Status Quo)",
        tx_friction_gdp=0.008,
        dest_vat_leakage=0.18,       # Offshore digital AI evasion without protocol-level tax hooks
        fx_crisis_amp=1.22,          # GBP depreciation + correspondent bank friction during crisis
        sanctions_freeze_risk=0.15,  # Payment rail / reserve freeze friction
        oracle_tamper_loss=0.012,
    ),
    TradeProtocolSpec(
        id="ai_clearinghouse_mwh_flop",
        name="B. Multilateral Energy/Compute Clearinghouse (ATP)",
        tx_friction_gdp=0.003,       # Automated sub-second M2M settlement
        dest_vat_leakage=0.03,       # Cryptographic Destination VAT collected natively at settlement!
        fx_crisis_amp=1.03,          # Indexed to MWh + FLOP-hr + commodity basket (no FX panic)
        sanctions_freeze_risk=0.02,  # Neutral multilateral clearing (still bound by physical ports!)
        oracle_tamper_loss=0.004,    # Tamper-evident IoT + AI port X-ray physical oracles
    ),
    TradeProtocolSpec(
        id="bilateral_barter_swaps",
        name="C. Fragmented Bilateral Barter / Offtake Swaps",
        tx_friction_gdp=0.042,       # High double-coincidence & bilateral negotiation overhead
        dest_vat_leakage=0.08,
        fx_crisis_amp=1.08,
        sanctions_freeze_risk=0.04,
        oracle_tamper_loss=0.015,
    ),
]


def run_chokepoint_sim(
    economy_arch: str = "modular_3pct_crew",  # "modular_3pct_crew" or "greenfield_0pct_scrap"
    strategy: ResilienceStrategy = STRATEGIES[0],
    protocol: TradeProtocolSpec = PROTOCOLS[1],
    embargo_regions: Dict[str, float] | None = None,  # e.g. {"east_asia": 0.95} or {"eurasia": 0.90}
    embargo_chokepoints: Dict[str, float] | None = None,  # Direct per-chokepoint import cut
    embargo_start_month: int = 24,
    embargo_duration_months: int = 24,
    months: int = 120,  # 10 years monthly resolution
) -> dict:
    """
    10-year monthly stock-flow simulation of UK's 4 zero-substitutability chokepoints,
    coupled directly to Simulation 2's hardware-burn rates and 4 macro UK pillars:
      - Digital/Finance/COORD (53.5% GVA)
      - Energy & Grid (3.1% GVA, strong upstream gate!)
      - Robotics/Mfg/Logistics/Construction (25.4% GVA)
      - Public Health, Water & Care (18.0% GVA)
    """
    # Coupling to Simulation 2:
    # Greenfield 0%-Human Scrap-and-Replace burns ~2.35x more physical hardware modules/yr
    # (and carries 43.9% CapEx/GDP vs 18.4% CapEx/GDP for Modular + 3% Crew!)
    if economy_arch == "modular_3pct_crew":
        base_gross_gdp = 90.2
        base_capex_share = 0.184
        hardware_burn_mult = 1.00
    elif economy_arch == "greenfield_0pct_scrap":
        base_gross_gdp = 89.2
        base_capex_share = 0.439
        hardware_burn_mult = 2.35  # Scrapping whole units burns 2.35x more chips, magnets & GOES!
    else:
        raise ValueError(f"Unknown economy_arch: {economy_arch}")

    # Track stockpiles (in months of baseline demand) and installed hardware health (0..1)
    stockpile: Dict[str, float] = {}
    installed_health: Dict[str, float] = {}
    for cp in CHOKEPOINTS:
        # Stockpile starts at strategy's target (scaled down slightly if JIT)
        init_months = cp.jit_stockpile_months if strategy.id == "jit_status_quo" else strategy.target_stockpile_months
        # Baseline demand scales with hardware_burn_mult for physical hardware (not pharma APIs!)
        burn_m = hardware_burn_mult if cp.id != "APIS" else 1.0
        # Physical stockpile measured in baseline-modular-demand months
        stockpile[cp.id] = init_months
        installed_health[cp.id] = 1.0

    gross_gdp_hist: List[float] = []
    net_gdp_hist: List[float] = []
    pillar_hist: Dict[str, List[float]] = {"digital": [], "energy": [], "robotics_mfg": [], "health_water": []}
    stock_hist: Dict[str, List[float]] = {cp.id: [] for cp in CHOKEPOINTS}
    collapse_month: int | None = None
    first_crisis_month: int | None = None  # First month Gross GDP < 80% of peacetime baseline

    for m in range(months):
        yr = m / 12.0
        in_embargo = (embargo_start_month <= m < embargo_start_month + embargo_duration_months)

        # Compute each chokepoint's monthly supply vs demand
        cp_shortfall_severity: Dict[str, float] = {}
        reshoring_capex_gdp = 0.0

        for cp in CHOKEPOINTS:
            burn_m = hardware_burn_mult if cp.id != "APIS" else 1.0
            # Monthly replacement demand (normalized to 1.0 = 1 month of modular_3pct_crew baseline demand)
            monthly_demand = 1.0 * burn_m

            # Compute effective regional import shares after friendshoring diversification
            dom_share = cp.domestic_base_share
            ea_share = cp.east_asia_share
            eu_share = cp.eurasia_share
            al_share = cp.allied_share

            if strategy.friendshoring_boost > 0.0:
                # Shift a fraction of concentrated East Asia / Eurasia dependence to Allied Bloc
                shift_ea = max(0.0, ea_share - 0.25) * strategy.friendshoring_boost
                shift_eu = max(0.0, eu_share - 0.20) * strategy.friendshoring_boost
                ea_share -= shift_ea
                eu_share -= shift_eu
                al_share += (shift_ea + shift_eu)

            # Circular urban mining / recycling reduces net virgin import need (scales with active turnover!)
            recycling_supply = cp.max_urban_recycling * strategy.recycling_deployment * monthly_demand

            # Domestic autarky reshoring ramps up AFTER empirical build lag (3.5 - 7.0 years!)
            reshored_supply = 0.0
            if strategy.reshoring_enabled:
                if yr < cp.reshoring_build_years:
                    # Paying massive upfront CapEx during construction, ZERO output yet!
                    reshoring_capex_gdp += cp.reshoring_capex_gdp_yr
                else:
                    # Ramps smoothly over 18 months once built, reaching 75% domestic coverage
                    ramp = min(1.0, (yr - cp.reshoring_build_years) / 1.5)
                    reshored_supply = 0.75 * ramp * monthly_demand

            # Apply embargo cuts to regional imports if active
            ea_mult, eu_mult, al_mult = 1.0, 1.0, 1.0
            if in_embargo:
                if embargo_regions:
                    ea_mult = 1.0 - embargo_regions.get("east_asia", 0.0)
                    eu_mult = 1.0 - embargo_regions.get("eurasia", 0.0)
                    al_mult = 1.0 - embargo_regions.get("allied", 0.0)
                if embargo_chokepoints and cp.id in embargo_chokepoints:
                    # Direct cut on ALL foreign imports for this specific chokepoint
                    cut = embargo_chokepoints[cp.id]
                    ea_mult = min(ea_mult, 1.0 - cut)
                    eu_mult = min(eu_mult, 1.0 - cut)
                    al_mult = min(al_mult, 1.0 - cut)

            # Protocol payment-rail freeze risk during crisis trims residual foreign import flow
            proto_import_mult = (1.0 - protocol.sanctions_freeze_risk) if in_embargo else 1.0
            proto_import_mult *= (1.0 - protocol.oracle_tamper_loss)

            foreign_avail_frac = (ea_share * ea_mult + eu_share * eu_mult + al_share * al_mult) * proto_import_mult
            # Normal foreign supply scales up to cover (monthly_demand - domestic - recycling - reshored)
            # Foreign surge capacity when non-embargoed allies exist is capped at 1.25x normal share
            dom_supply = dom_share * monthly_demand + recycling_supply + reshored_supply
            max_foreign_supply = foreign_avail_frac * 1.15 * monthly_demand

            total_inflow = min(monthly_demand * 1.25, dom_supply + max_foreign_supply)

            # Update stockpile (including obsolescence decay of sitting reserves)
            obsol_loss = stockpile[cp.id] * (cp.obsolescence_rate / 12.0)
            stockpile[cp.id] = max(0.0, stockpile[cp.id] - obsol_loss)

            # Try to meet monthly_demand from inflow + stockpile
            available_this_month = total_inflow + stockpile[cp.id]
            supplied = min(monthly_demand, available_this_month)
            surplus = max(0.0, total_inflow - monthly_demand)
            drawdown = max(0.0, monthly_demand - total_inflow)

            if drawdown > 0.0:
                stockpile[cp.id] = max(0.0, stockpile[cp.id] - drawdown)
            else:
                # Slowly refill stockpile back toward strategy target during peacetime
                cap_target = cp.jit_stockpile_months if strategy.id == "jit_status_quo" else strategy.target_stockpile_months
                stockpile[cp.id] = min(cap_target, stockpile[cp.id] + surplus)

            # Installed fleet health dynamics:
            # Each month, `annual_turnover_rate / 12 * burn_m` of installed hardware fails/is consumed.
            # Fulfillment ratio = supplied / monthly_demand.
            # If fulfillment < 1.0, installed health decays at the turnover rate!
            # If fulfillment == 1.0 and health < 1.0, extra inflow slowly rebuilds health!
            monthly_turnover = min(0.35, (cp.annual_turnover_rate / 12.0) * burn_m)
            fulfillment = supplied / max(1e-6, monthly_demand)

            if fulfillment < 1.0:
                # Net loss of active installed hardware / APIs
                installed_health[cp.id] = max(0.05, installed_health[cp.id] - monthly_turnover * (1.0 - fulfillment))
            else:
                # Recovery when supply is restored
                recovery_rate = monthly_turnover * 1.4
                installed_health[cp.id] = min(1.0, installed_health[cp.id] + recovery_rate * (1.0 - installed_health[cp.id]))

            cp_shortfall_severity[cp.id] = 1.0 - installed_health[cp.id]
            stock_hist[cp.id].append(stockpile[cp.id] / burn_m)  # Effective months of reserve left!

        # Translate chokepoint health into UK's 4 macro economic pillars (multiplicative Leontief impact!)
        # 1. Energy & Grid (3.1% GVA, but gates EVERYTHING else!)
        energy_out = 1.0
        for cp in CHOKEPOINTS:
            energy_out *= (1.0 - cp.hit_energy * cp_shortfall_severity[cp.id])

        # 2. Digital / Finance / COORD (53.5% GVA) — depends directly on CHIPS + Energy!
        digital_out = 1.0
        for cp in CHOKEPOINTS:
            digital_out *= (1.0 - cp.hit_digital * cp_shortfall_severity[cp.id])
        digital_out *= (0.15 + 0.85 * energy_out)  # Data centers require power

        # 3. Robotics / Mfg / Logistics / Construction (25.4% GVA) — depends on RARE_EARTH + CHIPS + Energy + Digital!
        rob_out = 1.0
        for cp in CHOKEPOINTS:
            rob_out *= (1.0 - cp.hit_robotics_mfg * cp_shortfall_severity[cp.id])
        rob_out *= (0.20 + 0.80 * energy_out) * (0.45 + 0.55 * digital_out)

        # 4. Health, Water & Care (18.0% GVA) — depends on APIs + Energy + Water/GOES!
        health_out = 1.0
        for cp in CHOKEPOINTS:
            health_out *= (1.0 - cp.hit_health_water * cp_shortfall_severity[cp.id])
        health_out *= (0.25 + 0.75 * energy_out)

        # Aggregate UK Real Gross GDP (scaled to Simulation 2's baseline Gross GDP)
        raw_gdp_mult = 0.031 * energy_out + 0.535 * digital_out + 0.254 * rob_out + 0.180 * health_out

        # Protocol transaction friction & crisis FX cost amplification
        proto_drag = 1.0 - protocol.tx_friction_gdp
        if in_embargo:
            # FX depreciation / payment shock amplifies import squeeze
            crisis_extra_drag = (1.0 - raw_gdp_mult) * (protocol.fx_crisis_amp - 1.0)
            raw_gdp_mult = max(0.05, raw_gdp_mult - crisis_extra_drag)

        gross_gdp = base_gross_gdp * raw_gdp_mult * proto_drag

        # Total CapEx + Resilience Insurance + Reshoring CapEx -> Net Disposable GDP (normalized to 82.5 human baseline)
        total_capex_share = base_capex_share + strategy.annual_insurance_cost_gdp + reshoring_capex_gdp
        net_gdp = max(0.0, gross_gdp * (1.0 - total_capex_share))
        net_gdp_rel = (net_gdp / 82.5) * 100.0

        gross_gdp_hist.append(gross_gdp)
        net_gdp_hist.append(net_gdp_rel)
        pillar_hist["energy"].append(energy_out * 100.0)
        pillar_hist["digital"].append(digital_out * 100.0)
        pillar_hist["robotics_mfg"].append(rob_out * 100.0)
        pillar_hist["health_water"].append(health_out * 100.0)

        if first_crisis_month is None and gross_gdp < base_gross_gdp * 0.80:
            first_crisis_month = m - embargo_start_month
        if collapse_month is None and gross_gdp < 50.0:
            collapse_month = m - embargo_start_month

    peacetime_gross = gross_gdp_hist[12]  # Month 12 (pre-embargo steady state)
    peacetime_net_rel = net_gdp_hist[12]
    trough_gross = min(gross_gdp_hist[embargo_start_month : embargo_start_month + embargo_duration_months + 12])
    trough_net_rel = min(net_gdp_hist[embargo_start_month : embargo_start_month + embargo_duration_months + 12])
    yr10_gross = gross_gdp_hist[-1]
    yr10_net_rel = net_gdp_hist[-1]

    # Cumulative lost GDP-years across the embargo & recovery window (Months 24..72)
    lost_gdp_pct_yrs = sum(max(0.0, peacetime_gross - g) for g in gross_gdp_hist[24:72]) / 12.0

    # Destination Protocol VAT revenue retention (links directly to Sim 3 fiscal solvency!)
    # Baseline Destination VAT in Sim 3 Three-Layer Hybrid ~14% GDP; leakage directly erodes sovereign solvency
    dest_vat_captured_pct = (1.0 - protocol.dest_vat_leakage) * 100.0

    return {
        "economy_arch": economy_arch,
        "strategy_id": strategy.id,
        "strategy_name": strategy.name,
        "protocol_id": protocol.id,
        "protocol_name": protocol.name,
        "peacetime_gross": peacetime_gross,
        "peacetime_net_rel": peacetime_net_rel,
        "trough_gross": trough_gross,
        "trough_net_rel": trough_net_rel,
        "trough_pct_of_peace": (trough_gross / max(1e-6, peacetime_gross)) * 100.0,
        "yr10_gross": yr10_gross,
        "yr10_net_rel": yr10_net_rel,
        "months_to_crisis_80": first_crisis_month,
        "months_to_collapse_50": collapse_month,
        "lost_gdp_pct_years": lost_gdp_pct_yrs,
        "dest_vat_captured_pct": dest_vat_captured_pct,
        "trough_pillars": {k: min(v[24:60]) for k, v in pillar_hist.items()},
        "gross_series": gross_gdp_hist,
        "net_series": net_gdp_hist,
        "pillar_series": pillar_hist,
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
    shaded_x: Tuple[float, float, str] | None = None,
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

    if shaded_x:
        x0, x1, slabel = shaded_x
        px0, px1 = sx(x0), sx(x1)
        lines.append(f'<rect x="{px0:.1f}" y="{MT}" width="{px1-px0:.1f}" height="{PH}" fill="#ef4444" fill-opacity="0.10"/>')
        lines.append(f'<text x="{(px0+px1)/2:.1f}" y="{MT+16}" text-anchor="middle" fill="#fca5a5" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="600">{slabel}</text>')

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

    lx, ly = ML + 14, MT + 30
    for idx, (name, color, _) in enumerate(series):
        row_y = ly + idx * 20
        lines.append(f'<line x1="{lx}" y1="{row_y}" x2="{lx+22}" y2="{row_y}" stroke="{color}" stroke-width="3"/>')
        lines.append(f'<text x="{lx+28}" y="{row_y+4}" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="11.8">{name}</text>')

    lines.append("</svg>")
    filepath.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    years_axis = [m / 12.0 for m in range(120)]

    # =========================================================================
    # EXPERIMENT 4A: Single-Chokepoint 2-Year Embargo (Modular+3% vs Greenfield 0% Scrap)
    # =========================================================================
    print("=== EXPERIMENT 4A: SINGLE-CHOKEPOINT 2-YEAR 95% IMPORT CUTOFF (JIT Status Quo) ===")
    print(f"{'Chokepoint':12s} | {'Arch':22s} | {'Peace GDP':>9s} | {'Trough':>7s} | {'Drop':>6s} | {'Mo<80%':>6s} | {'Mo<50%':>6s} | {'LostGDP-Yr':>10s}")
    exp4a = []
    series_4a_mod = {}
    series_4a_grn = {}

    for cp in CHOKEPOINTS:
        for arch in ["modular_3pct_crew", "greenfield_0pct_scrap"]:
            res = run_chokepoint_sim(
                economy_arch=arch,
                strategy=STRATEGIES[0],  # JIT Status Quo
                protocol=PROTOCOLS[1],   # AI Clearinghouse
                embargo_chokepoints={cp.id: 0.95},
                embargo_start_month=24,
                embargo_duration_months=24,
            )
            row = {
                "chokepoint": cp.id,
                "arch": arch,
                "peacetime_gross": round(res["peacetime_gross"], 2),
                "trough_gross": round(res["trough_gross"], 2),
                "trough_drop_pp": round(res["peacetime_gross"] - res["trough_gross"], 2),
                "months_to_crisis_80": res["months_to_crisis_80"],
                "months_to_collapse_50": res["months_to_collapse_50"],
                "lost_gdp_pct_years": round(res["lost_gdp_pct_years"], 1),
                "trough_pillars": {k: round(v, 1) for k, v in res["trough_pillars"].items()},
            }
            exp4a.append(row)
            if arch == "modular_3pct_crew":
                series_4a_mod[cp.id] = res["gross_series"]
            else:
                series_4a_grn[cp.id] = res["gross_series"]

            m80 = str(row["months_to_crisis_80"]) if row["months_to_crisis_80"] is not None else "None"
            m50 = str(row["months_to_collapse_50"]) if row["months_to_collapse_50"] is not None else "None"
            print(
                f"{cp.id:12s} | {arch:22s} | {row['peacetime_gross']:8.1f}% | {row['trough_gross']:6.1f}% | "
                f"-{row['trough_drop_pp']:4.1f}% | {m80:>6s} | {m50:>6s} | {row['lost_gdp_pct_years']:9.1f}%"
            )

    # =========================================================================
    # EXPERIMENT 4B: Dual-Chokepoint Geopolitical Flashpoint (East Asia 90% + Eurasia 85% Cut, 24 mo)
    # =========================================================================
    print("\n=== EXPERIMENT 4B: DUAL-CHOKEPOINT FLASHPOINT (East Asia 90% + Eurasia 85% Cut, 24 Months) ===")
    print(f"{'Strategy':50s} | {'Arch':14s} | {'PeaceNet*':>9s} | {'TroughGr':>8s} | {'TroughNet*':>10s} | {'LostGDP-Yr':>10s}")
    exp4b = []
    series_4b_mod = {}
    series_4b_grn = {}

    # Dual flashpoint includes realistic 20% allied rationing / global shipping disruption
    flashpoint_cut = {"east_asia": 0.90, "eurasia": 0.85, "allied": 0.20}
    for strat in STRATEGIES:
        for arch in ["modular_3pct_crew", "greenfield_0pct_scrap"]:
            res = run_chokepoint_sim(
                economy_arch=arch,
                strategy=strat,
                protocol=PROTOCOLS[1],
                embargo_regions=flashpoint_cut,
                embargo_start_month=24,
                embargo_duration_months=24,
            )
            row = {
                "strategy_id": strat.id,
                "strategy_name": strat.name,
                "arch": arch,
                "peacetime_gross": round(res["peacetime_gross"], 2),
                "peacetime_net_rel": round(res["peacetime_net_rel"], 2),
                "trough_gross": round(res["trough_gross"], 2),
                "trough_net_rel": round(res["trough_net_rel"], 2),
                "yr10_net_rel": round(res["yr10_net_rel"], 2),
                "months_to_collapse_50": res["months_to_collapse_50"],
                "lost_gdp_pct_years": round(res["lost_gdp_pct_years"], 1),
                "trough_pillars": {k: round(v, 1) for k, v in res["trough_pillars"].items()},
            }
            exp4b.append(row)
            if arch == "modular_3pct_crew":
                series_4b_mod[strat.id] = res["gross_series"]
            else:
                series_4b_grn[strat.id] = res["gross_series"]
            short_arch = "Mod+3% Crew" if arch == "modular_3pct_crew" else "Grn 0% Scrap"
            print(
                f"{strat.name:50s} | {short_arch:14s} | {row['peacetime_net_rel']:8.1f}% | "
                f"{row['trough_gross']:7.1f}% | {row['trough_net_rel']:9.1f}% | {row['lost_gdp_pct_years']:9.1f}%"
            )

    # =========================================================================
    # EXPERIMENT 4C: Inter-Regional AI Trade Protocol Comparison (Under Flashpoint Shock)
    # =========================================================================
    print("\n=== EXPERIMENT 4C: AI TRADE PROTOCOL COMPARISON (Friendshoring+Circular, Dual Flashpoint) ===")
    print(f"{'Protocol':50s} | {'PeaceNet*':>9s} | {'TroughGr':>8s} | {'DestVAT%':>8s} | {'LostGDP-Yr':>10s}")
    exp4c = []
    series_4c = {}
    for proto in PROTOCOLS:
        res = run_chokepoint_sim(
            economy_arch="modular_3pct_crew",
            strategy=STRATEGIES[2],  # Friendshoring + Circular
            protocol=proto,
            embargo_regions=flashpoint_cut,
            embargo_start_month=24,
            embargo_duration_months=24,
        )
        row = {
            "protocol_id": proto.id,
            "protocol_name": proto.name,
            "peacetime_net_rel": round(res["peacetime_net_rel"], 2),
            "trough_gross": round(res["trough_gross"], 2),
            "trough_net_rel": round(res["trough_net_rel"], 2),
            "dest_vat_captured_pct": round(res["dest_vat_captured_pct"], 1),
            "lost_gdp_pct_years": round(res["lost_gdp_pct_years"], 1),
        }
        exp4c.append(row)
        series_4c[proto.id] = res["gross_series"]
        print(
            f"{proto.name:50s} | {row['peacetime_net_rel']:8.1f}% | {row['trough_gross']:7.1f}% | "
            f"{row['dest_vat_captured_pct']:7.1f}% | {row['lost_gdp_pct_years']:9.1f}%"
        )

    # =========================================================================
    # GENERATE SVG CHARTS
    # =========================================================================
    write_svg_line_chart(
        OUT_DIR / "chart1_single_chokepoint_embargo.svg",
        "Simulation 4A: 2-Year 95% Single-Chokepoint Embargo (Modular+3% vs. Greenfield 0%)",
        "UK 0%-substitutability inputs (JIT Status Quo) | Scrap-and-Replace drains reserves 2.35x faster",
        "Years Elapsed (Embargo Active: Year 2.0 to Year 4.0)",
        "Real Gross GDP (% of 2026 Baseline)",
        [
            ("CHIPS Embargo — Modular + 3% Crew", "#38bdf8", list(zip(years_axis, series_4a_mod["CHIPS"]))),
            ("CHIPS Embargo — Greenfield 0% Scrap", "#f43f5e", list(zip(years_axis, series_4a_grn["CHIPS"]))),
            ("RARE EARTH Embargo — Modular + 3% Crew", "#10b981", list(zip(years_axis, series_4a_mod["RARE_EARTH"]))),
            ("RARE EARTH Embargo — Greenfield 0% Scrap", "#f59e0b", list(zip(years_axis, series_4a_grn["RARE_EARTH"]))),
            ("GOES (Transformers) — Greenfield 0% Scrap", "#a855f7", list(zip(years_axis, series_4a_grn["GOES"]))),
            ("APIs (Pharma/Water) — Modular + 3% Crew", "#94a3b8", list(zip(years_axis, series_4a_mod["APIS"]))),
        ],
        x_min=0, x_max=10, y_min=0, y_max=100,
        ref_lines=[(50, "50% Systemic Collapse", "#ef4444")],
        shaded_x=(2.0, 4.0, "24-Month Embargo Window"),
    )

    write_svg_line_chart(
        OUT_DIR / "chart2_dual_flashpoint_resilience.svg",
        "Simulation 4B: Dual-Chokepoint Flashpoint (East Asia 90% + Eurasia 85% Cut, 24 Mo)",
        "Comparing 4 UK Sovereign Resilience Strategies under Modular + 3% Crew vs. Greenfield 0% Scrap",
        "Years Elapsed (Dual Geopolitical Crisis: Year 2.0 to Year 4.0)",
        "Real Gross GDP (% of 2026 Baseline)",
        [
            ("1. JIT Status Quo (Mod+3% Crew)", "#f43f5e", list(zip(years_axis, series_4b_mod["jit_status_quo"]))),
            ("2. Strategic 18-Mo Stockpile (Mod+3% Crew)", "#f59e0b", list(zip(years_axis, series_4b_mod["strategic_stockpile_18m"]))),
            ("3. Friendshoring + Urban Recycling (Mod+3% Crew)", "#10b981", list(zip(years_axis, series_4b_mod["friendshoring_circular"]))),
            ("4. Domestic Autarky Reshoring (Mod+3% Crew)", "#38bdf8", list(zip(years_axis, series_4b_mod["domestic_autarky_reshoring"]))),
            ("3b. Friendshoring + Recycling (Greenfield 0% Scrap)", "#a855f7", list(zip(years_axis, series_4b_grn["friendshoring_circular"]))),
        ],
        x_min=0, x_max=10, y_min=0, y_max=100,
        ref_lines=[(80, "80% Resilience Floor", "#64748b"), (50, "50% Systemic Collapse", "#ef4444")],
        shaded_x=(2.0, 4.0, "Dual-Region Flashpoint"),
    )

    write_svg_line_chart(
        OUT_DIR / "chart3_trade_protocol_comparison.svg",
        "Simulation 4C: Inter-Regional AI Trade Protocols Under Dual-Chokepoint Flashpoint",
        "Friendshoring + Circular Recycling baseline | Comparing FX shocks, matching friction & VAT enforcement",
        "Years Elapsed (Dual Geopolitical Crisis: Year 2.0 to Year 4.0)",
        "Real Gross GDP (% of 2026 Baseline)",
        [
            ("B. Multilateral Energy/Compute Clearinghouse (97% VAT capture)", "#10b981", list(zip(years_axis, series_4c["ai_clearinghouse_mwh_flop"]))),
            ("A. Sovereign Fiat + Floating FX (82% VAT capture, FX shock)", "#f59e0b", list(zip(years_axis, series_4c["sovereign_fiat_fx"]))),
            ("C. Fragmented Bilateral Barter Swaps (High friction)", "#f43f5e", list(zip(years_axis, series_4c["bilateral_barter_swaps"]))),
        ],
        x_min=0, x_max=10, y_min=40, y_max=100,
        ref_lines=[(80, "80% Resilience Floor", "#64748b")],
        shaded_x=(2.0, 4.0, "Dual-Region Flashpoint"),
    )

    # Save JSON + CSV
    with open(OUT_DIR / "sim04_summary.json", "w", encoding="utf-8") as f:
        json.dump({"exp4a": exp4a, "exp4b": exp4b, "exp4c": exp4c}, f, indent=2)

    with open(OUT_DIR / "exp4b_resilience.csv", "w", newline="", encoding="utf-8") as f:
        fields = [k for k in exp4b[0].keys() if k != "trough_pillars"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in exp4b:
            writer.writerow({k: r[k] for k in fields})


if __name__ == "__main__":
    main()
