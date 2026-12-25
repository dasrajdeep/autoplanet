"""
AutoPlanet — Simulation 2: The "Scrap-and-Replace" Escape Hatch
================================================================
Tests whether a 0%-human AI-driven UK economy (with inter-regional AI trade)
can defeat the absorbing physical-MRO decay discovered in Simulation 1 by
replacing un-repairable broken assets with newly manufactured/imported modular
units rather than repairing them in place.

Physics & Empirical Calibration:
  - UK ONS GFCF baseline CapEx: ~17.5% of GDP (baseline Net GDP = 82.5% Gross).
  - Industrial repair-vs-replace cost ratios: in-place repairs cost 15-50% of
    replacement (modular replacement costs ~2.8x to 5.0x an in-place repair).
  - Strict physical slot conservation: Un-swappable T4 faults block their slot
    unless cleared by humans OR bypassed via finite parallel corridor capacity
    (only abundant in greenfield robot-native architectures).
  - Realistic UK hardware import dependence: ~75% of specialized replacement
    modules (chips, HV transformers, precision actuators) arrive via the
    Inter-Regional AI Trade Protocol, creating an explicit embargo vulnerability.
  - Task coverages directly ingested from `data/task_index.json`.

Experiments:
  2A. 10-Year (3,650-day) Zero-Human Survival across 4 regimes.
  2B. Scrap-Tax & Redundancy Buffer Tradeoff Sweep (Cost Multiplier x N+k Stockpile).
  2C. Geopolitical Trade-Protocol Embargo Stress Test (50% & 80% 1-yr import cut in Yr 3).
  2D. Economic Optimum Comparison: 0%-Human Scrap-and-Replace vs. 1% & 3% Human Crew.
"""

from __future__ import annotations

import csv
import json
import math
import random
import statistics
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

ROOT_DIR = Path(__file__).resolve().parents[2]
TASK_INDEX_PATH = ROOT_DIR / "data" / "task_index.json"
OUT_DIR = Path(__file__).resolve().parent / "outputs"


@dataclass
class SectorSpec:
    id: str
    name: str
    gva_weight: float
    workforce_share: float
    mro_workforce_share: float
    daily_base_hazard: float
    storm_sensitivity: float
    shock_t4_skew: float
    mro_task_ids: List[str]
    ops_task_ids: List[str]
    coord_task_ids: List[str]
    dependencies: Dict[str, float]
    buffer_days: float
    import_mitigation: float
    # Simulation 2 Scrap-and-Replace physics & economics:
    capital_intensity_gdp: float     # Sector baseline annual CapEx as share of GDP (sums to 0.175)
    replace_cost_mult: float         # Cost multiplier of modular swap vs in-place repair (2.8x - 5.0x)
    embodied_energy_factor: float    # Extra national energy load per swapped unit
    swap_lead_days_legacy: float     # Procurement/install lead time on legacy infra
    swap_lead_days_modular: float    # Lead time when modular skids + trade protocol work
    # Physical swapability: fraction of non-AI-repairable faults swappable robotically in-slot
    swap_feas_legacy: float
    swap_feas_modular: float
    swap_feas_greenfield: float
    # Max fraction of sector capacity that can be permanently bypassed ("abandon-in-place & build parallel")
    # before urban/civil corridors saturate over 10 years
    bypass_cap_legacy: float
    bypass_cap_modular: float
    bypass_cap_greenfield: float


SECTORS: List[SectorSpec] = [
    SectorSpec(
        id="energy",
        name="Energy & Power Grid",
        gva_weight=0.020,
        workforce_share=0.008,
        mro_workforce_share=0.22,
        daily_base_hazard=0.0022,
        storm_sensitivity=5.5,
        shock_t4_skew=0.88,
        mro_task_ids=["MRO-02", "MRO-03", "MRO-08", "MRO-10", "MRO-12"],
        ops_task_ids=["OPS-01"],
        coord_task_ids=["COORD-01"],
        dependencies={"digital_finance": 0.45, "logistics": 0.25},
        buffer_days=2.0,
        import_mitigation=0.10,
        capital_intensity_gdp=0.028,
        replace_cost_mult=3.5,
        embodied_energy_factor=0.040,
        swap_lead_days_legacy=120.0,
        swap_lead_days_modular=12.0,
        swap_feas_legacy=0.22,
        swap_feas_modular=0.82,
        swap_feas_greenfield=0.985,
        bypass_cap_legacy=0.08,
        bypass_cap_modular=0.35,
        bypass_cap_greenfield=2.50,  # Service tunnels + automated demolition/clearing
    ),
    SectorSpec(
        id="water",
        name="Water, Sewerage & Waste",
        gva_weight=0.011,
        workforce_share=0.006,
        mro_workforce_share=0.28,
        daily_base_hazard=0.0028,
        storm_sensitivity=3.5,
        shock_t4_skew=0.90,
        mro_task_ids=["MRO-02", "MRO-03", "MRO-09", "MRO-12"],
        ops_task_ids=["OPS-02"],
        coord_task_ids=["COORD-01"],
        dependencies={"energy": 0.85, "digital_finance": 0.25, "logistics": 0.20},
        buffer_days=2.5,
        import_mitigation=0.0,
        capital_intensity_gdp=0.016,
        replace_cost_mult=4.5,
        embodied_energy_factor=0.025,
        swap_lead_days_legacy=45.0,
        swap_lead_days_modular=10.0,
        swap_feas_legacy=0.18,
        swap_feas_modular=0.76,
        swap_feas_greenfield=0.980,
        bypass_cap_legacy=0.05,      # Victorian London streets leave little room to abandon & bypass
        bypass_cap_modular=0.28,
        bypass_cap_greenfield=2.00,  # Accessible modular utility tunnels
    ),
    SectorSpec(
        id="agri_mining",
        name="Agriculture & Extraction",
        gva_weight=0.018,
        workforce_share=0.015,
        mro_workforce_share=0.14,
        daily_base_hazard=0.0032,
        storm_sensitivity=3.0,
        shock_t4_skew=0.82,
        mro_task_ids=["MRO-02", "MRO-05", "MRO-07", "MRO-12"],
        ops_task_ids=["OPS-07", "OPS-08", "OPS-09", "OPS-11"],
        coord_task_ids=["COORD-02", "COORD-03"],
        dependencies={"energy": 0.60, "water": 0.55, "logistics": 0.50},
        buffer_days=14.0,
        import_mitigation=0.55,
        capital_intensity_gdp=0.012,
        replace_cost_mult=4.0,
        embodied_energy_factor=0.030,
        swap_lead_days_legacy=30.0,
        swap_lead_days_modular=7.0,
        swap_feas_legacy=0.55,
        swap_feas_modular=0.92,
        swap_feas_greenfield=0.992,
        bypass_cap_legacy=0.40,
        bypass_cap_modular=1.50,
        bypass_cap_greenfield=5.00,  # Mobile assets in open fields/mines easily parked/scrapped
    ),
    SectorSpec(
        id="manufacturing",
        name="Manufacturing",
        gva_weight=0.090,
        workforce_share=0.074,
        mro_workforce_share=0.10,
        daily_base_hazard=0.0038,
        storm_sensitivity=1.4,
        shock_t4_skew=0.75,
        mro_task_ids=["MRO-02", "MRO-04", "MRO-06", "MRO-10", "MRO-12"],
        ops_task_ids=["OPS-10", "OPS-13"],
        coord_task_ids=["COORD-07", "COORD-08"],
        dependencies={"energy": 0.90, "water": 0.45, "logistics": 0.70, "digital_finance": 0.55},
        buffer_days=10.0,
        import_mitigation=0.40,
        capital_intensity_gdp=0.032,
        replace_cost_mult=5.0,
        embodied_energy_factor=0.055,
        swap_lead_days_legacy=60.0,
        swap_lead_days_modular=10.0,
        swap_feas_legacy=0.42,
        swap_feas_modular=0.88,
        swap_feas_greenfield=0.988,
        bypass_cap_legacy=0.15,
        bypass_cap_modular=0.60,
        bypass_cap_greenfield=3.00,
    ),
    SectorSpec(
        id="construction",
        name="Construction & Civil Works",
        gva_weight=0.061,
        workforce_share=0.066,
        mro_workforce_share=0.12,
        daily_base_hazard=0.0030,
        storm_sensitivity=2.2,
        shock_t4_skew=0.85,
        mro_task_ids=["MRO-02", "MRO-05", "MRO-07", "MRO-12"],
        ops_task_ids=["BUILD-01", "BUILD-02", "BUILD-03", "BUILD-04", "BUILD-05", "BUILD-06"],
        coord_task_ids=["COORD-07", "COORD-08"],
        dependencies={"energy": 0.55, "manufacturing": 0.65, "logistics": 0.65},
        buffer_days=14.0,
        import_mitigation=0.15,
        capital_intensity_gdp=0.015,
        replace_cost_mult=4.0,
        embodied_energy_factor=0.030,
        swap_lead_days_legacy=35.0,
        swap_lead_days_modular=8.0,
        swap_feas_legacy=0.48,
        swap_feas_modular=0.90,
        swap_feas_greenfield=0.990,
        bypass_cap_legacy=0.25,
        bypass_cap_modular=0.90,
        bypass_cap_greenfield=4.00,
    ),
    SectorSpec(
        id="logistics",
        name="Logistics, Ports & Transport",
        gva_weight=0.085,
        workforce_share=0.088,
        mro_workforce_share=0.12,
        daily_base_hazard=0.0034,
        storm_sensitivity=2.8,
        shock_t4_skew=0.78,
        mro_task_ids=["MRO-02", "MRO-03", "MRO-04", "MRO-05", "MRO-11", "MRO-12"],
        ops_task_ids=["OPS-03", "OPS-04", "OPS-05", "OPS-06", "OPS-12"],
        coord_task_ids=["COORD-02", "COORD-03", "COORD-11"],
        dependencies={"energy": 0.80, "digital_finance": 0.65},
        buffer_days=5.0,
        import_mitigation=0.10,
        capital_intensity_gdp=0.026,
        replace_cost_mult=3.8,
        embodied_energy_factor=0.035,
        swap_lead_days_legacy=40.0,
        swap_lead_days_modular=7.0,
        swap_feas_legacy=0.52,
        swap_feas_modular=0.90,
        swap_feas_greenfield=0.990,
        bypass_cap_legacy=0.20,
        bypass_cap_modular=0.80,
        bypass_cap_greenfield=3.50,
    ),
    SectorSpec(
        id="digital_finance",
        name="Digital, Finance & Prof. Services",
        gva_weight=0.535,
        workforce_share=0.410,
        mro_workforce_share=0.06,
        daily_base_hazard=0.0025,
        storm_sensitivity=1.2,
        shock_t4_skew=0.35,
        mro_task_ids=["MRO-01", "MRO-02", "MRO-04", "MRO-12"],
        ops_task_ids=["COORD-04", "COORD-05", "COORD-06"],
        coord_task_ids=["COORD-03", "COORD-04", "COORD-05", "COORD-06", "COORD-07", "COORD-08"],
        dependencies={"energy": 0.92, "water": 0.25},
        buffer_days=3.0,
        import_mitigation=0.25,
        capital_intensity_gdp=0.030,
        replace_cost_mult=2.8,
        embodied_energy_factor=0.028,
        swap_lead_days_legacy=18.0,
        swap_lead_days_modular=3.0,
        swap_feas_legacy=0.78,
        swap_feas_modular=0.96,
        swap_feas_greenfield=0.997,
        bypass_cap_legacy=0.50,
        bypass_cap_modular=2.00,
        bypass_cap_greenfield=6.00,
    ),
    SectorSpec(
        id="public_care",
        name="Public, Health, Care & Consumer",
        gva_weight=0.180,
        workforce_share=0.333,
        mro_workforce_share=0.05,
        daily_base_hazard=0.0018,
        storm_sensitivity=1.6,
        shock_t4_skew=0.70,
        mro_task_ids=["MRO-01", "MRO-02", "MRO-04", "MRO-09", "MRO-12"],
        ops_task_ids=["OPS-14", "BUILD-08", "BUILD-09", "BUILD-10"],
        coord_task_ids=["COORD-09", "COORD-10", "COORD-12", "COORD-14"],
        dependencies={"energy": 0.85, "water": 0.75, "logistics": 0.55, "digital_finance": 0.50},
        buffer_days=5.0,
        import_mitigation=0.05,
        capital_intensity_gdp=0.016,
        replace_cost_mult=3.5,
        embodied_energy_factor=0.020,
        swap_lead_days_legacy=30.0,
        swap_lead_days_modular=8.0,
        swap_feas_legacy=0.35,
        swap_feas_modular=0.84,
        swap_feas_greenfield=0.980,
        bypass_cap_legacy=0.15,
        bypass_cap_modular=0.50,
        bypass_cap_greenfield=2.50,
    ),
]


def load_tasks() -> Dict[str, dict]:
    with open(TASK_INDEX_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return {t["id"]: t for t in data["tasks"]}


def task_coverage(task: dict, regime: str) -> float:
    sota = task["sota_ai_coverage"]
    mod = task["modular_redesign_ceiling"]
    if regime == "legacy_sota":
        return sota
    if regime == "modular_redesign":
        return mod
    if regime == "greenfield_robot_native":
        if task["category"] in ("OPS", "COORD"):
            boost = 0.15 if task["id"] == "COORD-14" else 0.50
            return min(0.995, mod + boost * (1.0 - mod))
        if task["category"] == "BUILD":
            boost = 0.25 if task["id"] in ("BUILD-09", "BUILD-10") else 0.65
            return min(0.99, mod + boost * (1.0 - mod))
        return min(0.99, mod + 0.30 * (1.0 - mod))
    if regime == "greenfield_plus_vla":
        boost = 0.25 if task["id"] == "COORD-14" else 0.78
        return min(0.997, mod + boost * (1.0 - mod))
    raise ValueError(f"Unknown regime: {regime}")


def compute_sector_params(tasks: Dict[str, dict], regime: str) -> Dict[str, dict]:
    diagnostic_ids = {"MRO-01", "MRO-02", "MRO-03"}
    params: Dict[str, dict] = {}
    for s in SECTORS:
        ops_cov = statistics.mean(task_coverage(tasks[tid], regime) for tid in s.ops_task_ids)
        coord_cov = statistics.mean(task_coverage(tasks[tid], regime) for tid in s.coord_task_ids)
        phys_mro = [task_coverage(tasks[tid], regime) for tid in s.mro_task_ids if tid not in diagnostic_ids]
        diag_mro = [task_coverage(tasks[tid], regime) for tid in s.mro_task_ids if tid in diagnostic_ids]

        if s.id == "digital_finance":
            mro_norm = 0.55 * task_coverage(tasks["MRO-01"], regime) + \
                       0.35 * task_coverage(tasks["MRO-04"], regime) + \
                       0.10 * task_coverage(tasks["MRO-12"], regime)
            mro_shock = 0.40 * task_coverage(tasks["MRO-04"], regime) + \
                        0.60 * task_coverage(tasks["MRO-12"], regime)
        else:
            avg_phys = statistics.mean(phys_mro) if phys_mro else 0.5
            avg_diag = statistics.mean(diag_mro) if diag_mro else 0.9
            mro_norm = 0.85 * avg_phys + 0.15 * min(avg_diag, avg_phys + 0.25)
            hardest = min(phys_mro) if phys_mro else 0.15
            mro_shock = (1.0 - s.shock_t4_skew) * avg_phys + s.shock_t4_skew * hardest

        if regime == "legacy_sota":
            swap_feas = s.swap_feas_legacy
            lead_days = s.swap_lead_days_legacy
            bypass_cap = s.bypass_cap_legacy
        elif regime == "modular_redesign":
            swap_feas = s.swap_feas_modular
            lead_days = s.swap_lead_days_modular
            bypass_cap = s.bypass_cap_modular
        elif regime == "greenfield_robot_native":
            swap_feas = s.swap_feas_greenfield
            lead_days = max(2.5, s.swap_lead_days_modular * 0.60)
            bypass_cap = s.bypass_cap_greenfield
        else:  # greenfield_plus_vla
            swap_feas = min(0.999, s.swap_feas_greenfield + 0.70 * (1.0 - s.swap_feas_greenfield))
            lead_days = max(2.0, s.swap_lead_days_modular * 0.45)
            bypass_cap = s.bypass_cap_greenfield * 2.0

        params[s.id] = {
            "ops": ops_cov,
            "coord": coord_cov,
            "mro_norm": max(0.05, min(0.997, mro_norm)),
            "mro_shock": max(0.05, min(0.997, mro_shock)),
            "swap_feas": swap_feas,
            "lead_days": lead_days,
            "bypass_cap": bypass_cap,
        }
    return params


def run_sim2(
    tasks: Dict[str, dict],
    regime: str,
    human_fraction: float = 0.0,
    targeted_humans: bool = True,
    scrap_enabled: bool = True,
    cost_mult_scale: float = 1.0,
    redundancy_buffer: float = 0.12,
    embargo_cut: float = 0.0,
    days: int = 3650,
    seed: int = 101,
    record_series: bool = False,
) -> dict:
    """
    10-year daily simulation with strict physical slot conservation:
      - Un-swappable faults (`q_dead_human`) permanently block their physical slot
        unless either (a) cleared by human MRO, OR (b) bypassed by deploying a
        parallel unit from `standby` up to the sector's finite `bypass_cap`
        corridor limit!
      - Specialized replacement hardware relies 75% on Inter-Regional AI Trade
        Protocol imports + 25% domestic Manufacturing, making trade embargoes
        genuinely binding!
    """
    rng = random.Random(seed)
    sp = compute_sector_params(tasks, regime)

    ai_mro_diag_boost = 1.90
    baseline_headroom = 1.35
    N_ACTIVE = 1000.0
    standby_target = N_ACTIVE * redundancy_buffer

    # Targeted skeleton crew allocation
    sector_human_mro: Dict[str, float] = {}
    sector_human_ops: Dict[str, float] = {}
    if not targeted_humans or human_fraction <= 0.0:
        for s in SECTORS:
            sector_human_mro[s.id] = human_fraction
            sector_human_ops[s.id] = human_fraction
    else:
        rem = human_fraction
        order = ["energy", "water", "logistics", "digital_finance",
                 "manufacturing", "agri_mining", "construction", "public_care"]
        for sid in order:
            s = next(x for x in SECTORS if x.id == sid)
            p = sp[sid]
            non_ai = 1.0 - (0.75 * p["mro_norm"] + 0.25 * p["mro_shock"])
            residual_human = non_ai * (1.0 - p["swap_feas"]) if scrap_enabled else non_ai
            needed_rel = min(1.0, (residual_human * 1.30) / ai_mro_diag_boost)
            needed_nat = needed_rel * s.workforce_share * s.mro_workforce_share
            alloc = min(rem, needed_nat)
            rem -= alloc
            sector_human_mro[sid] = alloc / max(1e-9, s.workforce_share * s.mro_workforce_share)
        for sid in order:
            s = next(x for x in SECTORS if x.id == sid)
            p = sp[sid]
            non_ai_ops = max(1.0 - p["ops"], 1.0 - p["coord"])
            needed_rel = min(1.0, non_ai_ops / 1.40)
            needed_nat = needed_rel * s.workforce_share * (1.0 - s.mro_workforce_share)
            alloc = min(rem, needed_nat)
            rem -= alloc
            sector_human_ops[sid] = alloc / max(1e-9, s.workforce_share * (1.0 - s.mro_workforce_share))

    healthy = {s.id: N_ACTIVE for s in SECTORS}
    standby = {s.id: standby_target for s in SECTORS}
    q_ai = {s.id: 0.0 for s in SECTORS}
    q_swap_pending = {s.id: 0.0 for s in SECTORS}
    q_dead_human = {s.id: 0.0 for s in SECTORS}       # Blocked physical slots (needs human MRO)
    bypass_used = {s.id: 0.0 for s in SECTORS}        # Cumulative abandoned-in-place parallel bypasses

    output = {s.id: 1.0 for s in SECTORS}
    dep_buffer = {s.id: 1.0 for s in SECTORS}

    # 10 years of seasonal winter storms + rare black swans
    storm_days = {}
    for d in range(days):
        doy = d % 365
        is_winter = (doy < 75) or (doy > 315)
        if rng.random() < (0.022 if is_winter else 0.003):
            storm_days[d] = 1.0 + rng.expovariate(1.2)
        if rng.random() < (1.0 / 1095.0):
            storm_days[d] = max(storm_days.get(d, 0.0), 3.2)

    # Carrying cost of N+k redundancy stock (~17.5% GFCF * 0.9 * buffer)
    redundancy_daily_gdp_cost = (0.175 * redundancy_buffer * 0.90) / 365.0

    gross_gdp_hist: List[float] = []
    net_gdp_hist: List[float] = []
    capex_share_hist: List[float] = []
    energy_overhead_hist: List[float] = []
    collapse_day: int | None = None

    for d in range(days):
        storm_intensity = storm_days.get(d, 0.0)
        is_shock = storm_intensity > 0.0

        # 1-year hardware import embargo in Year 3 (days 730..1095)
        in_embargo = (embargo_cut > 0.0) and (730 <= d < 1095)
        import_avail_mult = (1.0 - embargo_cut) if in_embargo else 1.0

        trade_access = min(1.0, (0.55 * output["logistics"] + 0.45 * output["digital_finance"]) * import_avail_mult)

        # UK realistic hardware supply mix for modular replacements:
        # 25% domestic Manufacturing + 75% Inter-Regional AI Trade Protocol imports
        module_supply_factor = 0.25 * output["manufacturing"] + 0.75 * trade_access
        build_deploy_factor = 0.50 * output["construction"] + 0.30 * output["logistics"] + 0.20 * output["energy"]

        daily_extra_scrap_capex_gdp = 0.0
        daily_embodied_energy_tax = 0.0
        new_output: Dict[str, float] = {}

        for s in SECTORS:
            sid = s.id
            p = sp[sid]

            # 1. Upstream dependencies with buffer smoothing
            dep_factor = 1.0
            for up_id, strength in s.dependencies.items():
                up_avail = output[up_id]
                mitigated = up_avail + (1.0 - up_avail) * s.import_mitigation * trade_access
                eff = 1.0 - strength * (1.0 - mitigated)
                dep_factor = min(dep_factor, eff)

            alpha = 1.0 / max(1.0, s.buffer_days)
            dep_buffer[sid] = (1.0 - alpha) * dep_buffer[sid] + alpha * dep_factor

            # 2. Stochastic failures on active healthy units
            uptime_now = healthy[sid] / N_ACTIVE
            stress_mult = 1.0 + 0.45 * max(0.0, 1.0 - uptime_now)
            hazard = s.daily_base_hazard * stress_mult
            if is_shock:
                hazard *= (1.0 + (s.storm_sensitivity - 1.0) * storm_intensity)

            expected_fail = healthy[sid] * min(0.25, hazard)
            std_fail = math.sqrt(max(0.01, expected_fail))
            n_fail = max(0.0, min(healthy[sid], expected_fail + rng.gauss(0.0, 0.35 * std_fail)))
            healthy[sid] -= n_fail

            # Route failed units
            p_ai_mro = p["mro_shock"] if is_shock else p["mro_norm"]
            n_ai = n_fail * p_ai_mro
            n_non_ai = n_fail * (1.0 - p_ai_mro)
            q_ai[sid] += n_ai

            if scrap_enabled:
                eff_swap_feas = p["swap_feas"]
                if is_shock:
                    eff_swap_feas = max(0.05, eff_swap_feas - 0.15 * (1.0 - p["swap_feas"]))
                q_swap_pending[sid] += n_non_ai * eff_swap_feas
                n_unswappable = n_non_ai * (1.0 - eff_swap_feas)
                # Can an unswappable failed unit be bypassed in parallel (abandon-in-place)?
                bypass_room = max(0.0, p["bypass_cap"] * N_ACTIVE - bypass_used[sid])
                n_bypassed = min(n_unswappable, bypass_room)
                bypass_used[sid] += n_bypassed
                # Bypassed units still need a new modular replacement built/installed (at higher swap cost!)
                q_swap_pending[sid] += n_bypassed
                # Remainder truly blocks the slot permanently until human MRO clears it!
                q_dead_human[sid] += (n_unswappable - n_bypassed)
            else:
                q_dead_human[sid] += n_non_ai

            # 3. Strict Slot Conservation: Active capacity cannot exceed (N_ACTIVE - q_dead_human)
            max_usable_active = max(0.0, N_ACTIVE - q_dead_human[sid])

            # Instant N+k Hot-Standby Failover (only fills USABLE slots waiting on AI repair or swap!)
            fillable_deficit = max(0.0, max_usable_active - healthy[sid])
            if fillable_deficit > 0.0 and standby[sid] > 0.0:
                drawn = min(fillable_deficit, standby[sid])
                healthy[sid] += drawn
                standby[sid] -= drawn

            # 4. In-Place AI Robotic Repair
            spares_and_power = 0.50 * dep_buffer["energy"] + 0.30 * trade_access + 0.20 * output["digital_finance"]
            ai_cap = N_ACTIVE * s.daily_base_hazard * 3.5 * max(0.15, spares_and_power)
            ai_repaired = min(q_ai[sid], ai_cap)
            q_ai[sid] -= ai_repaired
            to_active = min(max(0.0, max_usable_active - healthy[sid]), ai_repaired)
            healthy[sid] += to_active
            standby[sid] = min(standby_target, standby[sid] + (ai_repaired - to_active))

            # 5. Automated Scrap-and-Replace Execution (strictly bounded by module supply & lead time!)
            # Realistic steady-state supply headroom: ~2.1x average daily total failures when trade & mfg are 100%,
            # penalized by long procurement lead times on legacy infrastructure.
            if scrap_enabled and (q_swap_pending[sid] > 0.0 or standby[sid] < standby_target):
                lead_efficiency = min(1.0, 12.0 / max(4.0, p["lead_days"]))
                max_swap_throughput = N_ACTIVE * s.daily_base_hazard * 2.10 * lead_efficiency
                eff_swap_cap = max_swap_throughput * max(0.05, module_supply_factor) * max(0.10, build_deploy_factor)

                swapped_active = min(q_swap_pending[sid], eff_swap_cap)
                q_swap_pending[sid] -= swapped_active
                rem_cap = eff_swap_cap - swapped_active

                # Restock standby ONLY up to actual pending gap that was borrowed earlier (no conjuring units!)
                # Conservation check: healthy + standby + q_ai + q_swap_pending + q_dead_human <= N_ACTIVE + standby_target
                total_existing = healthy[sid] + standby[sid] + q_ai[sid] + q_swap_pending[sid] + q_dead_human[sid]
                missing_standby = max(0.0, (N_ACTIVE + standby_target) - total_existing)
                restocked = min(missing_standby, rem_cap * 0.50)

                to_active_s = min(max(0.0, max_usable_active - healthy[sid]), swapped_active)
                healthy[sid] += to_active_s
                standby[sid] = min(standby_target, standby[sid] + (swapped_active - to_active_s) + restocked)

                # Scrap Tax: Incremental CapEx & Embodied Energy above normal in-place repair
                unit_annual_capex = s.capital_intensity_gdp / max(1e-6, N_ACTIVE * s.daily_base_hazard * 365.0)
                total_swapped_units = swapped_active + restocked
                extra_mult = max(0.5, s.replace_cost_mult * cost_mult_scale - 1.0)
                daily_extra_scrap_capex_gdp += total_swapped_units * unit_annual_capex * extra_mult

                # Embodied energy overhead (manufacturing + smelting/recycling scrapped units)
                daily_embodied_energy_tax += (total_swapped_units / max(1e-6, N_ACTIVE * s.daily_base_hazard)) * s.embodied_energy_factor * 0.14

            # 6. Human MRO Execution (clears permanently blocked slots `q_dead_human`)
            if sector_human_mro[sid] > 0.0 and q_dead_human[sid] > 0.0:
                base_h_cap = N_ACTIVE * s.daily_base_hazard * baseline_headroom
                h_cap = base_h_cap * sector_human_mro[sid] * ai_mro_diag_boost * max(0.20, spares_and_power)
                h_rep = min(q_dead_human[sid], h_cap)
                q_dead_human[sid] -= h_rep
                max_usable_after_h = max(0.0, N_ACTIVE - q_dead_human[sid])
                to_act_h = min(max(0.0, max_usable_after_h - healthy[sid]), h_rep)
                healthy[sid] += to_act_h
                standby[sid] = min(standby_target, standby[sid] + (h_rep - to_act_h))

            healthy[sid] = max(0.0, min(N_ACTIVE, healthy[sid]))
            uptime_after = healthy[sid] / N_ACTIVE

            # 7. OPS & COORD staffing
            ops_eff = min(1.0, p["ops"] + sector_human_ops[sid] * 1.40)
            coord_eff = min(1.0, p["coord"] + sector_human_ops[sid] * 1.40)

            energy_drag = (1.0 - min(0.45, daily_embodied_energy_tax)) if sid == "energy" else 1.0
            raw_out = uptime_after * ops_eff * coord_eff * dep_buffer[sid] * energy_drag
            new_output[sid] = max(0.0, min(1.0, raw_out))

        output = new_output
        gross_gdp = sum(s.gva_weight * output[s.id] for s in SECTORS)

        baseline_capex_ann = 0.175 * gross_gdp
        extra_capex_ann = daily_extra_scrap_capex_gdp * 365.0
        redundancy_ann = redundancy_daily_gdp_cost * 365.0
        total_capex_gdp = baseline_capex_ann + extra_capex_ann + redundancy_ann
        net_gdp = max(0.0, gross_gdp - total_capex_gdp)

        gross_gdp_hist.append(gross_gdp)
        net_gdp_hist.append(net_gdp)
        capex_share_hist.append(total_capex_gdp / max(0.01, gross_gdp))
        energy_overhead_hist.append(min(0.45, daily_embodied_energy_tax))

        if collapse_day is None and gross_gdp < 0.50:
            collapse_day = d

    # Trailing 365-day averages for stable Year-1, Year-5, Year-10 metrics (no single-day storm noise!)
    yr1_gross = statistics.mean(gross_gdp_hist[0:365])
    yr3_embargo_min = min(gross_gdp_hist[730:1150])  # Trough during + immediately after Yr 3 embargo
    yr5_gross = statistics.mean(gross_gdp_hist[1460:1825])
    yr10_gross = statistics.mean(gross_gdp_hist[3285:3650])
    yr10_net = statistics.mean(net_gdp_hist[3285:3650])
    yr10_capex_share = statistics.mean(capex_share_hist[3285:3650])
    yr10_energy_tax = statistics.mean(energy_overhead_hist[3285:3650])

    return {
        "yr1_gross": yr1_gross,
        "yr3_min_gross": yr3_embargo_min,
        "yr5_gross": yr5_gross,
        "yr10_gross": yr10_gross,
        "yr10_net": yr10_net,
        "yr10_net_rel": yr10_net / 0.825,  # Relative to baseline human economy Net GDP (0.825)
        "yr10_capex_share": yr10_capex_share,
        "yr10_energy_tax": yr10_energy_tax,
        "collapse_day": collapse_day,
        "yr10_sectors": {s.id: output[s.id] for s in SECTORS},
        "yr10_bypass_pct": {s.id: bypass_used[s.id] / max(1e-6, sp[s.id]["bypass_cap"] * N_ACTIVE) for s in SECTORS},
        "gross_series": gross_gdp_hist if record_series else None,
        "net_series": net_gdp_hist if record_series else None,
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
    y_min: float = 0.0,
    y_max: float = 100.0,
    ref_lines: List[Tuple[float, str, str]] | None = None,
) -> None:
    W, H = 920, 520
    ML, MR, MT, MB = 78, 36, 78, 72
    PW = W - ML - MR
    PH = H - MT - MB

    def sx(x: float) -> float:
        return ML + ((x - x_min) / max(1e-9, (x_max - x_min))) * PW

    def sy(y: float) -> float:
        return MT + PH - ((y - y_min) / max(1e-9, (y_max - y_min))) * PH

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<rect width="100%" height="100%" fill="#0f172a"/>',
        f'<text x="{ML}" y="34" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700">{title}</text>',
        f'<text x="{ML}" y="56" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="13">{subtitle}</text>',
    ]

    step_y = 20 if (y_max - y_min) >= 80 else 10
    yi = int(y_min)
    while yi <= int(y_max):
        py = sy(yi)
        lines.append(f'<line x1="{ML}" y1="{py:.1f}" x2="{ML+PW}" y2="{py:.1f}" stroke="#1e293b" stroke-width="1"/>')
        lines.append(f'<text x="{ML-10}" y="{py+4:.1f}" text-anchor="end" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">{yi}%</text>')
        yi += step_y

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
            py = sy(ry)
            lines.append(f'<line x1="{ML}" y1="{py:.1f}" x2="{ML+PW}" y2="{py:.1f}" stroke="{rcolor}" stroke-width="1.3" stroke-dasharray="6,4"/>')
            lines.append(f'<text x="{ML+PW-6}" y="{py-6:.1f}" text-anchor="end" fill="{rcolor}" font-family="Segoe UI, Arial, sans-serif" font-size="11">{rlabel}</text>')

    for name, color, pts in series:
        path_d = " ".join(f"{'M' if i == 0 else 'L'} {sx(x):.1f} {sy(y):.1f}" for i, (x, y) in enumerate(pts))
        lines.append(f'<path d="{path_d}" fill="none" stroke="{color}" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>')
        if len(pts) <= 20:
            for x, y in pts:
                lines.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="3.6" fill="{color}"/>')

    lx, ly = ML + 14, MT + 18
    for idx, (name, color, _) in enumerate(series):
        row_y = ly + idx * 20
        lines.append(f'<line x1="{lx}" y1="{row_y}" x2="{lx+22}" y2="{row_y}" stroke="{color}" stroke-width="3"/>')
        lines.append(f'<text x="{lx+28}" y="{row_y+4}" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="12">{name}</text>')

    lines.append("</svg>")
    filepath.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tasks = load_tasks()
    n_seeds = 8

    # =========================================================================
    # EXPERIMENT 2A: 10-Year Zero-Human Survival With Scrap-and-Replace
    # =========================================================================
    regimes = ["legacy_sota", "modular_redesign", "greenfield_robot_native", "greenfield_plus_vla"]
    exp2a = {}
    print("=== EXPERIMENT 2A: 10-YEAR ZERO-HUMAN SURVIVAL (STRICT SLOT CONSERVATION) ===")
    print(f"{'Regime':24s} | {'Yr1 Gross':>9s} | {'Yr5 Gross':>9s} | {'Yr10 Gross':>10s} | {'Yr10 Net*':>9s} | {'CapEx/GDP':>9s} | {'EnTax':>6s} | {'ColDay':>6s}")
    for r in regimes:
        trials = [run_sim2(tasks, r, human_fraction=0.0, scrap_enabled=True, seed=200 + i) for i in range(n_seeds)]
        cdays = [t["collapse_day"] for t in trials if t["collapse_day"] is not None]
        rec = {
            "yr1_gross": statistics.mean(t["yr1_gross"] for t in trials),
            "yr5_gross": statistics.mean(t["yr5_gross"] for t in trials),
            "yr10_gross": statistics.mean(t["yr10_gross"] for t in trials),
            "yr10_net_rel": statistics.mean(t["yr10_net_rel"] for t in trials),
            "capex_share": statistics.mean(t["yr10_capex_share"] for t in trials),
            "energy_tax": statistics.mean(t["yr10_energy_tax"] for t in trials),
            "collapse_prob": len(cdays) / n_seeds,
            "median_collapse_day": statistics.median(cdays) if cdays else None,
            "yr10_sectors": {s.id: statistics.mean(t["yr10_sectors"][s.id] for t in trials) for s in SECTORS},
            "yr10_bypass_pct": {s.id: statistics.mean(t["yr10_bypass_pct"][s.id] for t in trials) for s in SECTORS},
        }
        exp2a[r] = rec
        cd_str = f"{int(rec['median_collapse_day'])}" if rec["median_collapse_day"] is not None else "None"
        print(
            f"{r:24s} | {rec['yr1_gross']*100:8.1f}% | {rec['yr5_gross']*100:8.1f}% | "
            f"{rec['yr10_gross']*100:9.1f}% | {rec['yr10_net_rel']*100:8.1f}% | "
            f"{rec['capex_share']*100:8.1f}% | {rec['energy_tax']*100:5.1f}% | {cd_str:>6s}"
        )
        print(
            f"   Bypass Corridor Saturation @ Yr10: Energy={rec['yr10_bypass_pct']['energy']*100:5.1f}% "
            f"Water={rec['yr10_bypass_pct']['water']*100:5.1f}% Mfg={rec['yr10_bypass_pct']['manufacturing']*100:5.1f}%"
        )

    # =========================================================================
    # EXPERIMENT 2B: Scrap-Tax Cost Multiplier & N+k Buffer Sweep (Greenfield, 0% H)
    # =========================================================================
    print("\n=== EXPERIMENT 2B: SCRAP-TAX VIABILITY FRONTIER (Greenfield Robot-Native @ 0% Humans) ===")
    cost_scales = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
    buffers = [0.0, 0.12, 0.25]
    exp2b = []
    for buf in buffers:
        for cs in cost_scales:
            trials = [
                run_sim2(tasks, "greenfield_robot_native", human_fraction=0.0, scrap_enabled=True,
                         cost_mult_scale=cs, redundancy_buffer=buf, seed=300 + i)
                for i in range(6)
            ]
            row = {
                "buffer_pct": round(buf * 100),
                "cost_scale": cs,
                "eff_mult_approx": round(cs * 4.0, 1),
                "yr10_gross": statistics.mean(t["yr10_gross"] for t in trials),
                "yr10_net_rel": statistics.mean(t["yr10_net_rel"] for t in trials),
                "capex_share": statistics.mean(t["yr10_capex_share"] for t in trials),
            }
            exp2b.append(row)
            print(
                f"  Buffer={row['buffer_pct']:2d}% | CostScale={cs:3.1f}x (~{row['eff_mult_approx']:4.1f}x repair) | "
                f"Yr10 Gross={row['yr10_gross']*100:5.1f}% | Yr10 Net*={row['yr10_net_rel']*100:5.1f}% | "
                f"CapEx/GDP={row['capex_share']*100:5.1f}%"
            )

    # =========================================================================
    # EXPERIMENT 2C: Geopolitical Trade Embargo Stress Test (Year 3, 0% Humans)
    # =========================================================================
    print("\n=== EXPERIMENT 2C: 1-YEAR HARDWARE IMPORT EMBARGO IN YEAR 3 (0% Humans) ===")
    exp2c = {}
    for r in ["modular_redesign", "greenfield_robot_native", "greenfield_plus_vla"]:
        exp2c[r] = {}
        for buf in [0.12, 0.25]:
            for cut in [0.0, 0.50, 0.80]:
                trials = [
                    run_sim2(tasks, r, human_fraction=0.0, scrap_enabled=True,
                             redundancy_buffer=buf, embargo_cut=cut, seed=400 + i)
                    for i in range(6)
                ]
                rec = {
                    "yr3_trough_gross": statistics.mean(t["yr3_min_gross"] for t in trials),
                    "yr5_gross": statistics.mean(t["yr5_gross"] for t in trials),
                    "yr10_gross": statistics.mean(t["yr10_gross"] for t in trials),
                    "collapse_prob": sum(1 for t in trials if t["collapse_day"] is not None) / len(trials),
                }
                exp2c[r][f"buf{int(buf*100)}_cut{int(cut*100)}"] = rec
                if cut > 0.0 or buf == 0.12:
                    print(
                        f"  {r:24s} | Buf={int(buf*100):2d}% | Cut={int(cut*100):2d}% | "
                        f"Yr3 Trough={rec['yr3_trough_gross']*100:5.1f}% | Yr5={rec['yr5_gross']*100:5.1f}% | "
                        f"Yr10={rec['yr10_gross']*100:5.1f}% | ColProb={rec['collapse_prob']*100:4.0f}%"
                    )

    # =========================================================================
    # EXPERIMENT 2D: Economic Optimum — 0% Human Scrap vs 1%/3% Human Crew
    # =========================================================================
    print("\n=== EXPERIMENT 2D: HEAD-TO-HEAD NET GDP — 0% SCRAP vs 1%/3% HUMAN CREW ===")
    configs = [
        ("Legacy SOTA | 0% H + Scrap", "legacy_sota", 0.0, True, 0.12),
        ("Legacy SOTA | 3% Targeted Crew (No Scrap)", "legacy_sota", 0.03, False, 0.05),
        ("Modular | 0% H + Scrap", "modular_redesign", 0.0, True, 0.12),
        ("Modular | 1% Targeted Crew + Scrap", "modular_redesign", 0.01, True, 0.12),
        ("Modular | 3% Targeted Crew (No Scrap)", "modular_redesign", 0.03, False, 0.05),
        ("Greenfield Native | 0% H + Scrap", "greenfield_robot_native", 0.0, True, 0.12),
        ("Greenfield Native | 1% Targeted Crew + Scrap", "greenfield_robot_native", 0.01, True, 0.12),
        ("Greenfield + VLA | 0% H + Scrap", "greenfield_plus_vla", 0.0, True, 0.12),
    ]
    exp2d = []
    for label, reg, hf, scr, buf in configs:
        trials = [
            run_sim2(tasks, reg, human_fraction=hf, targeted_humans=True, scrap_enabled=scr,
                     redundancy_buffer=buf, seed=500 + i)
            for i in range(6)
        ]
        row = {
            "label": label,
            "yr10_gross": statistics.mean(t["yr10_gross"] for t in trials),
            "yr10_net_rel": statistics.mean(t["yr10_net_rel"] for t in trials),
            "capex_share": statistics.mean(t["yr10_capex_share"] for t in trials),
            "energy_tax": statistics.mean(t["yr10_energy_tax"] for t in trials),
        }
        exp2d.append(row)
        print(
            f"  {label:46s} | Yr10 Gross={row['yr10_gross']*100:5.1f}% | "
            f"Yr10 Net*={row['yr10_net_rel']*100:5.1f}% | CapEx/GDP={row['capex_share']*100:5.1f}%"
        )

    # Record 10-year time-series trajectories for SVG charts (seed=777)
    ts_leg = run_sim2(tasks, "legacy_sota", 0.0, scrap_enabled=True, seed=777, record_series=True)
    ts_mod = run_sim2(tasks, "modular_redesign", 0.0, scrap_enabled=True, seed=777, record_series=True)
    ts_grn = run_sim2(tasks, "greenfield_robot_native", 0.0, scrap_enabled=True, seed=777, record_series=True)
    ts_vla = run_sim2(tasks, "greenfield_plus_vla", 0.0, scrap_enabled=True, seed=777, record_series=True)
    ts_mod_1h = run_sim2(tasks, "modular_redesign", 0.01, targeted_humans=True, scrap_enabled=True, seed=777, record_series=True)

    ts_grn_emb80_b12 = run_sim2(tasks, "greenfield_robot_native", 0.0, scrap_enabled=True, redundancy_buffer=0.12, embargo_cut=0.80, seed=777, record_series=True)
    ts_grn_emb80_b25 = run_sim2(tasks, "greenfield_robot_native", 0.0, scrap_enabled=True, redundancy_buffer=0.25, embargo_cut=0.80, seed=777, record_series=True)
    ts_mod_emb80_b12 = run_sim2(tasks, "modular_redesign", 0.0, scrap_enabled=True, redundancy_buffer=0.12, embargo_cut=0.80, seed=777, record_series=True)

    def biweekly_pts(vals: List[float], scale: float = 100.0) -> List[Tuple[float, float]]:
        return [(i / 365.0, vals[i] * scale) for i in range(0, len(vals), 14)]

    write_svg_line_chart(
        OUT_DIR / "chart1_10y_zero_human_scrap.svg",
        "Simulation 2A: 10-Year Gross GDP Under Automated Scrap-and-Replace (0% Humans)",
        "Strict physical slot conservation & finite corridor bypass limits | 0% humans vs. 1% targeted crew",
        "Years Elapsed",
        "Real Gross GDP (% of Baseline)",
        [
            ("Legacy SOTA — 0% H + Scrap", "#f43f5e", biweekly_pts(ts_leg["gross_series"])),
            ("Modular Redesign — 0% H + Scrap", "#f59e0b", biweekly_pts(ts_mod["gross_series"])),
            ("Greenfield Robot-Native — 0% H + Scrap", "#38bdf8", biweekly_pts(ts_grn["gross_series"])),
            ("Greenfield + Frontier VLA — 0% H + Scrap", "#10b981", biweekly_pts(ts_vla["gross_series"])),
            ("Modular Redesign — 1% Skeleton Crew + Scrap", "#a855f7", biweekly_pts(ts_mod_1h["gross_series"])),
        ],
        x_min=0, x_max=10,
        ref_lines=[(90, "90% Stability Threshold", "#64748b"), (50, "50% Systemic Collapse", "#ef4444")],
    )

    write_svg_line_chart(
        OUT_DIR / "chart2_scrap_tax_frontier.svg",
        "Simulation 2B: Net Disposable GDP vs. Replacement Cost Multiplier (0% Humans)",
        "Greenfield Robot-Native @ Year 10 | Net GDP normalized to baseline human Net GDP (82.5% Gross)",
        "Replacement Cost Scale (1.0x = Empirical 3.5-5x Repair Cost; 3.0x = 12-15x)",
        "Year-10 Net Disposable GDP (% of Baseline Net)",
        [
            ("N+0% Standby Buffer", "#f43f5e", [(r["cost_scale"], r["yr10_net_rel"] * 100) for r in exp2b if r["buffer_pct"] == 0]),
            ("N+12% Standby Buffer", "#38bdf8", [(r["cost_scale"], r["yr10_net_rel"] * 100) for r in exp2b if r["buffer_pct"] == 12]),
            ("N+25% Standby Buffer", "#10b981", [(r["cost_scale"], r["yr10_net_rel"] * 100) for r in exp2b if r["buffer_pct"] == 25]),
        ],
        x_min=0.5, x_max=3.0, y_min=0, y_max=100,
        ref_lines=[(80, "80% Net Surplus Benchmark", "#64748b")],
    )

    write_svg_line_chart(
        OUT_DIR / "chart3_embargo_shock.svg",
        "Simulation 2C: 1-Year 80% Hardware Import Embargo in Year 3 (0% Humans)",
        "UK 75% import-dependent replacement hardware | Testing strategic N+k stockpile defense",
        "Years Elapsed (Embargo Active: Year 2.0 to Year 3.0)",
        "Real Gross GDP (% of Baseline)",
        [
            ("Greenfield — Normal Trade (N+12%)", "#38bdf8", biweekly_pts(ts_grn["gross_series"])),
            ("Greenfield — 80% Embargo (N+12% Stockpile)", "#f43f5e", biweekly_pts(ts_grn_emb80_b12["gross_series"])),
            ("Greenfield — 80% Embargo (N+25% Stockpile)", "#10b981", biweekly_pts(ts_grn_emb80_b25["gross_series"])),
            ("Modular Redesign — 80% Embargo (N+12%)", "#f59e0b", biweekly_pts(ts_mod_emb80_b12["gross_series"])),
        ],
        x_min=0, x_max=10,
        ref_lines=[(50, "50% Systemic Collapse", "#ef4444")],
    )

    with open(OUT_DIR / "sim02_summary.json", "w", encoding="utf-8") as f:
        json.dump({"exp2a": exp2a, "exp2b": exp2b, "exp2c": exp2c, "exp2d": exp2d}, f, indent=2)

    with open(OUT_DIR / "exp2b_scrap_tax.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(exp2b[0].keys()))
        writer.writeheader()
        writer.writerows(exp2b)


if __name__ == "__main__":
    main()
