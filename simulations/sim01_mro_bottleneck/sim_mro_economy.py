"""
AutoPlanet — Simulation 1: The MRO Wall & Cascading Uptime Decay
=================================================================
Models a UK-archetype politically autonomous AI-driven economy (with multi-region
AI trade protocol access) directly parameterized from `data/task_index.json` and
empirical UK/industrial reliability benchmarks (ONS, Ofgem, Ofwat, industrial MRO).

Experiments:
  1. Uniform Human Withdrawal Sweep (100% -> 0% human labor) over 5 years across
     three technological regimes:
       - legacy_sota: Current SOTA AI/robotics on legacy UK infrastructure
       - modular_redesign: Hardware/grid/fleet redesigned for robotic modularity
       - frontier_vla: Modular redesign + breakthrough dexterous VLA robotics
  2. Targeted Skeleton-Crew Sweep: AI absorbs all automatable OPS/COORD; remaining
     humans are concentrated strictly in un-automatable MRO/OPS/BUILD bottlenecks.
  3. 5-Year Time-Series Stress Trajectories (including winter storm shocks).
  4. Bottleneck Attribution: Ranks specific Task IDs from `data/task_index.json`
     by their marginal impact on economic collapse / uptime loss.

Zero external dependencies (Python 3.11+ standard library). Generates JSON, CSV,
and standalone SVG visualizations in `outputs/`.
"""

from __future__ import annotations

import csv
import json
import math
import os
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
    sic_codes: List[str]
    gva_weight: float                # UK ONS GVA share (sums to 1.0)
    workforce_share: float           # UK ONS baseline workforce share (sums to 1.0)
    mro_workforce_share: float       # Share of sector workforce in MRO baseline
    daily_base_hazard: float         # Base daily failure rate per asset unit
    storm_sensitivity: float         # Multiplier on winter storm shock days
    shock_t4_skew: float             # Share of shock faults that require hard physical MRO
    mro_task_ids: List[str]          # Primary MRO tasks governing this sector
    ops_task_ids: List[str]          # Primary OPS tasks governing this sector
    coord_task_ids: List[str]        # Primary COORD tasks governing this sector
    dependencies: Dict[str, float]   # Upstream sector -> coupling strength (0..1)
    buffer_days: float               # Short-term inventory/backup buffer in days
    import_mitigation: float         # Max shortfall share offset by AI trade protocol (if ports/coord up)


# Calibrated to UK ONS GVA & Employment + Ofgem/Ofwat/Industrial MRO benchmarks
SECTORS: List[SectorSpec] = [
    SectorSpec(
        id="energy",
        name="Energy & Power Grid",
        sic_codes=["D"],
        gva_weight=0.020,
        workforce_share=0.008,
        mro_workforce_share=0.22,
        # Calibrated to Ofgem CI/CML + substation/transformer + overhead rural faults
        daily_base_hazard=0.0022,
        storm_sensitivity=5.5,
        shock_t4_skew=0.88,
        mro_task_ids=["MRO-02", "MRO-03", "MRO-08", "MRO-10", "MRO-12"],
        ops_task_ids=["OPS-01"],
        coord_task_ids=["COORD-01"],
        dependencies={"digital_finance": 0.45, "logistics": 0.25},
        buffer_days=2.0,
        import_mitigation=0.10,  # Interconnectors help generation, NOT domestic grid wires
    ),
    SectorSpec(
        id="water",
        name="Water, Sewerage & Waste",
        sic_codes=["E"],
        gva_weight=0.011,
        workforce_share=0.006,
        mro_workforce_share=0.28,
        # Calibrated to Ofwat ~150 bursts/1000km/yr across ~380k km (~57k bursts/yr)
        daily_base_hazard=0.0028,
        storm_sensitivity=3.5,
        shock_t4_skew=0.90,
        mro_task_ids=["MRO-02", "MRO-03", "MRO-09", "MRO-12"],
        ops_task_ids=["OPS-02"],
        coord_task_ids=["COORD-01"],
        dependencies={"energy": 0.85, "digital_finance": 0.25, "logistics": 0.20},
        buffer_days=2.5,
        import_mitigation=0.0,   # Non-tradable domestic pipe network
    ),
    SectorSpec(
        id="agri_mining",
        name="Agriculture & Extraction",
        sic_codes=["A", "B"],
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
        import_mitigation=0.55,  # Food & raw feedstocks tradable via AI protocol
    ),
    SectorSpec(
        id="manufacturing",
        name="Manufacturing",
        sic_codes=["C"],
        gva_weight=0.090,
        workforce_share=0.074,
        mro_workforce_share=0.10,
        # Industrial benchmark: ~800 hrs/yr unplanned downtime (~9% of hours)
        daily_base_hazard=0.0038,
        storm_sensitivity=1.4,
        shock_t4_skew=0.75,
        mro_task_ids=["MRO-02", "MRO-04", "MRO-06", "MRO-10", "MRO-12"],
        ops_task_ids=["OPS-10", "OPS-13"],
        coord_task_ids=["COORD-07", "COORD-08"],
        dependencies={"energy": 0.90, "water": 0.45, "logistics": 0.70, "digital_finance": 0.55},
        buffer_days=10.0,
        import_mitigation=0.40,  # Finished & intermediate goods tradable if ports work
    ),
    SectorSpec(
        id="construction",
        name="Construction & Civil Works",
        sic_codes=["F"],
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
        import_mitigation=0.15,  # Prefab modules importable, on-site civil work is local
    ),
    SectorSpec(
        id="logistics",
        name="Logistics, Ports & Transport",
        sic_codes=["H", "G"],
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
        import_mitigation=0.10,  # Domestic ports/rail/roads are non-tradable chokepoints
    ),
    SectorSpec(
        id="digital_finance",
        name="Digital, Finance & Prof. Services",
        sic_codes=["J", "K", "L", "M", "N", "R"],
        gva_weight=0.535,
        workforce_share=0.410,
        mro_workforce_share=0.06,
        # High component swap frequency in data centers, but mostly modular MRO-01/MRO-04
        daily_base_hazard=0.0025,
        storm_sensitivity=1.2,
        shock_t4_skew=0.35,
        mro_task_ids=["MRO-01", "MRO-02", "MRO-04", "MRO-12"],
        ops_task_ids=["COORD-04", "COORD-05", "COORD-06"],
        coord_task_ids=["COORD-03", "COORD-04", "COORD-05", "COORD-06", "COORD-07", "COORD-08"],
        dependencies={"energy": 0.92, "water": 0.25},  # Data center cooling + power
        buffer_days=3.0,         # Backup generators / UPS
        import_mitigation=0.25,  # Remote cloud failover across regions
    ),
    SectorSpec(
        id="public_care",
        name="Public, Health, Care & Consumer",
        sic_codes=["O", "P", "Q", "I", "S"],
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
        import_mitigation=0.05,  # Care, health, policing, governance are local
    ),
]


def load_tasks() -> Dict[str, dict]:
    with open(TASK_INDEX_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return {t["id"]: t for t in data["tasks"]}


def task_coverage(task: dict, regime: str, overrides: Dict[str, float] | None = None) -> float:
    if overrides and task["id"] in overrides:
        return overrides[task["id"]]
    sota = task["sota_ai_coverage"]
    mod = task["modular_redesign_ceiling"]
    if regime == "legacy_sota":
        return sota
    if regime == "modular_redesign":
        return mod
    if regime == "frontier_vla":
        # Breakthrough dexterous VLA robots close 65% of the remaining physical gap
        # (Governance/legitimacy COORD-14 remains human-anchored, closing only 20%)
        gap_close = 0.20 if task["id"] == "COORD-14" else 0.65
        return min(0.995, mod + gap_close * (1.0 - mod))
    raise ValueError(f"Unknown regime: {regime}")


def compute_sector_coverages(
    tasks: Dict[str, dict],
    regime: str,
    overrides: Dict[str, float] | None = None,
) -> Dict[str, Dict[str, float]]:
    """
    Aggregates task-level AI coverage from `data/task_index.json` into sector-level
    OPS, COORD, normal-MRO, and shock-MRO coverages.

    Note: Physical repair (MRO-04..MRO-12) is weighted more heavily than pure diagnostic/
    inspection tasks (MRO-01..03) because detecting a broken transformer cannot repair it.
    """
    covs: Dict[str, Dict[str, float]] = {}
    diagnostic_ids = {"MRO-01", "MRO-02", "MRO-03"}

    for s in SECTORS:
        ops_vals = [task_coverage(tasks[tid], regime, overrides) for tid in s.ops_task_ids]
        coord_vals = [task_coverage(tasks[tid], regime, overrides) for tid in s.coord_task_ids]

        # Split MRO tasks into diagnostic/IT vs physical wrench/swap tasks
        phys_mro = [task_coverage(tasks[tid], regime, overrides) for tid in s.mro_task_ids if tid not in diagnostic_ids]
        diag_mro = [task_coverage(tasks[tid], regime, overrides) for tid in s.mro_task_ids if tid in diagnostic_ids]

        # Physical repairability governs whether a physical fault can be closed robotically.
        # Digital/finance relies heavily on MRO-01 (software) + MRO-04 (rack hot-swap).
        if s.id == "digital_finance":
            mro_normal = 0.55 * task_coverage(tasks["MRO-01"], regime, overrides) + \
                         0.35 * task_coverage(tasks["MRO-04"], regime, overrides) + \
                         0.10 * task_coverage(tasks["MRO-12"], regime, overrides)
            mro_shock = 0.40 * task_coverage(tasks["MRO-04"], regime, overrides) + \
                        0.60 * task_coverage(tasks["MRO-12"], regime, overrides)
        else:
            avg_phys = statistics.mean(phys_mro) if phys_mro else 0.5
            avg_diag = statistics.mean(diag_mro) if diag_mro else 0.9
            # Normal faults: blend of routine/modular + physical MRO, aided by diagnostics
            # (Diagnostics cannot replace physical repair, so phys gets 85% weight)
            mro_normal = 0.85 * avg_phys + 0.15 * min(avg_diag, avg_phys + 0.25)
            # Shock/storm faults skew heavily toward the hardest physical T4 MRO task in the sector
            hardest_phys = min(phys_mro) if phys_mro else 0.15
            mro_shock = (1.0 - s.shock_t4_skew) * avg_phys + s.shock_t4_skew * hardest_phys

        covs[s.id] = {
            "ops": statistics.mean(ops_vals),
            "coord": statistics.mean(coord_vals),
            "mro_normal": max(0.05, min(0.995, mro_normal)),
            "mro_shock": max(0.05, min(0.995, mro_shock)),
        }
    return covs


def run_single_trajectory(
    tasks: Dict[str, dict],
    regime: str,
    human_fraction: float,
    targeted_allocation: bool = False,
    days: int = 1825,
    seed: int = 42,
    overrides: Dict[str, float] | None = None,
    record_series: bool = False,
) -> dict:
    """
    Runs a 5-year (1,825-day) daily stochastic simulation of the 8-sector economy.

    Key Mechanics:
    - Each sector maintains 1,000 normalized physical asset units.
    - AI wrench-time multiplier (1.9x): Empirically grounded in Limble/industrial MRO
      studies showing human technicians spend ~35% of shifts on hands-on wrench time;
      AI diagnostics/parts/routing (MRO-02/03) raise effective hands-on repair throughput
      to ~67% (~1.9x) for whatever human MRO technicians remain.
    - Targeted Allocation: If True, the available `human_fraction` of the national
      workforce is allocated FIRST to un-automatable MRO bottlenecks, then to critical
      infrastructure OPS/COORD gaps, rather than withdrawn uniformly across sectors.
    """
    rng = random.Random(seed)
    covs = compute_sector_coverages(tasks, regime, overrides)

    # Empirical AI productivity multiplier on remaining human MRO hands-on wrench time
    ai_mro_diag_boost = 1.90
    # Baseline human MRO repair capacity at H=1.0 is calibrated with ~35% surge headroom
    # over average daily steady-state fault arrivals (so normal winters recover cleanly).
    baseline_headroom = 1.35

    # Allocate human fraction across sectors
    sector_human_mro: Dict[str, float] = {}
    sector_human_ops: Dict[str, float] = {}

    if not targeted_allocation:
        for s in SECTORS:
            sector_human_mro[s.id] = human_fraction
            sector_human_ops[s.id] = human_fraction
    else:
        # Compute national workforce budget (normalized to 1.0 total UK workforce)
        remaining_budget = human_fraction

        # Priority 1: Fill un-automatable MRO needs across critical sectors first
        mro_priority = ["energy", "water", "logistics", "digital_finance",
                        "manufacturing", "agri_mining", "construction", "public_care"]
        for sid in mro_priority:
            s = next(x for x in SECTORS if x.id == sid)
            # Human MRO share needed to cover the non-AI fault fraction (with storm buffer)
            non_ai_share = 1.0 - (0.75 * covs[sid]["mro_normal"] + 0.25 * covs[sid]["mro_shock"])
            # Needed fraction of baseline sector MRO headcount (divided by AI wrench-time boost)
            needed_rel = min(1.0, (non_ai_share * 1.15) / ai_mro_diag_boost)
            needed_national = needed_rel * s.workforce_share * s.mro_workforce_share
            if needed_national <= 1e-9:
                sector_human_mro[sid] = 1.0
            else:
                alloc = min(remaining_budget, needed_national)
                remaining_budget -= alloc
                sector_human_mro[sid] = alloc / (s.workforce_share * s.mro_workforce_share)

        # Priority 2: Fill un-automatable OPS/BUILD/COORD gaps in priority order
        ops_priority = ["energy", "water", "logistics", "digital_finance",
                        "manufacturing", "agri_mining", "construction", "public_care"]
        for sid in ops_priority:
            s = next(x for x in SECTORS if x.id == sid)
            non_ai_ops = max(1.0 - covs[sid]["ops"], 1.0 - covs[sid]["coord"])
            # AI copilot gives 1.4x productivity boost to remaining human OPS/BUILD/care workers
            needed_rel = min(1.0, non_ai_ops / 1.40)
            needed_national = needed_rel * s.workforce_share * (1.0 - s.mro_workforce_share)
            if needed_national <= 1e-9:
                sector_human_ops[sid] = 1.0
            else:
                alloc = min(remaining_budget, needed_national)
                remaining_budget -= alloc
                sector_human_ops[sid] = alloc / (s.workforce_share * (1.0 - s.mro_workforce_share))

    # State variables per sector (1000 normalized units each)
    N_UNITS = 1000.0
    healthy = {s.id: N_UNITS for s in SECTORS}
    q_ai = {s.id: 0.0 for s in SECTORS}       # Failed units repairable by AI/robots
    q_human = {s.id: 0.0 for s in SECTORS}    # Failed units requiring human MRO
    output = {s.id: 1.0 for s in SECTORS}
    dep_buffer = {s.id: 1.0 for s in SECTORS} # Smoothed upstream input availability

    # Pre-generate seasonal winter storms & black-swan events (shared weather across sectors)
    # Roughly 3-4 severe storm days/year in winter months + 1 rare black-swan event per ~3 years
    storm_days = {}
    for d in range(days):
        day_of_year = d % 365
        is_winter = (day_of_year < 75) or (day_of_year > 315)
        p_storm = 0.022 if is_winter else 0.003
        if rng.random() < p_storm:
            # Storm intensity 1.0 (normal gale) to 2.8 (Storm Arwen class)
            storm_days[d] = 1.0 + rng.expovariate(1.2)
        if rng.random() < (1.0 / 1095.0):
            # Rare multi-system black-swan shock
            storm_days[d] = max(storm_days.get(d, 0.0), 3.2)

    gdp_history: List[float] = []
    sector_history: Dict[str, List[float]] = {s.id: [] for s in SECTORS}
    collapse_day: int | None = None

    for d in range(days):
        storm_intensity = storm_days.get(d, 0.0)
        is_shock = storm_intensity > 0.0

        # Current trade-protocol effectiveness depends on logistics/ports + digital/coord
        trade_access = min(1.0, 0.55 * output["logistics"] + 0.45 * output["digital_finance"])

        new_output: Dict[str, float] = {}
        for s in SECTORS:
            sid = s.id
            c = covs[sid]

            # 1. Compute upstream dependency factor with realistic inventory/backup smoothing
            dep_factor = 1.0
            for up_id, strength in s.dependencies.items():
                up_avail = output[up_id]
                # Trade protocol can partially offset shortages in tradable upstream sectors
                mitigated = up_avail + (1.0 - up_avail) * s.import_mitigation * trade_access
                eff = 1.0 - strength * (1.0 - mitigated)
                dep_factor = min(dep_factor, eff)

            alpha = 1.0 / max(1.0, s.buffer_days)
            dep_buffer[sid] = (1.0 - alpha) * dep_buffer[sid] + alpha * dep_factor

            # 2. Daily stochastic failures on currently healthy units
            # Stress multiplier: overloaded surviving infrastructure wears faster
            uptime_now = healthy[sid] / N_UNITS
            stress_mult = 1.0 + 0.45 * max(0.0, 1.0 - uptime_now)

            hazard = s.daily_base_hazard * stress_mult
            if is_shock:
                hazard *= (1.0 + (s.storm_sensitivity - 1.0) * storm_intensity)

            # Expected failures with Poisson-like variance
            expected_fail = healthy[sid] * min(0.25, hazard)
            std_fail = math.sqrt(max(0.01, expected_fail))
            n_fail = max(0.0, min(healthy[sid], expected_fail + rng.gauss(0.0, 0.35 * std_fail)))
            healthy[sid] -= n_fail

            # Split new failures into AI-repairable vs Human-required
            p_ai_repair = c["mro_shock"] if is_shock else c["mro_normal"]
            q_ai[sid] += n_fail * p_ai_repair
            q_human[sid] += n_fail * (1.0 - p_ai_repair)

            # 3. Repair Execution
            # AI repair capacity scales with energy + digital/logistics access for spares
            spares_and_power = 0.50 * dep_buffer["energy"] + 0.30 * trade_access + 0.20 * output["digital_finance"]
            ai_cap = N_UNITS * s.daily_base_hazard * 3.5 * max(0.15, spares_and_power)
            ai_repaired = min(q_ai[sid], ai_cap)
            q_ai[sid] -= ai_repaired
            healthy[sid] += ai_repaired

            # Human MRO repair capacity
            # Baseline capacity handles 100% of steady-state failures with surge headroom,
            # boosted by AI diagnostics/scheduling wrench-time multiplier (1.9x).
            # Also constrained if spares/logistics/power collapse completely.
            base_human_cap = N_UNITS * s.daily_base_hazard * baseline_headroom
            human_cap = base_human_cap * sector_human_mro[sid] * ai_mro_diag_boost * max(0.20, spares_and_power)
            human_repaired = min(q_human[sid], human_cap)
            q_human[sid] -= human_repaired
            healthy[sid] += human_repaired

            # Clamp numerically
            healthy[sid] = max(0.0, min(N_UNITS, healthy[sid]))
            uptime_after = healthy[sid] / N_UNITS

            # 4. Effective OPS & COORD staffing (AI coverage + AI-assisted human coverage)
            # Humans cover the residual (1 - c) tasks with a 1.4x AI copilot multiplier.
            ops_eff = min(1.0, c["ops"] + sector_human_ops[sid] * 1.40)
            coord_eff = min(1.0, c["coord"] + sector_human_ops[sid] * 1.40)

            # 5. Final Sector Output = Uptime * OPS/COORD * Upstream Dependency
            # (With partial trade-protocol substitution for domestic final-output shortfalls)
            raw_out = uptime_after * ops_eff * coord_eff * dep_buffer[sid]
            new_output[sid] = max(0.0, min(1.0, raw_out))

        output = new_output
        gdp = sum(s.gva_weight * output[s.id] for s in SECTORS)
        gdp_history.append(gdp)
        if collapse_day is None and gdp < 0.50:
            collapse_day = d

        if record_series:
            for s in SECTORS:
                sector_history[s.id].append(output[s.id])

    return {
        "final_gdp": gdp_history[-1],
        "year1_gdp": gdp_history[min(364, days - 1)],
        "day30_gdp": gdp_history[min(29, days - 1)],
        "mean_gdp_5y": statistics.mean(gdp_history),
        "min_gdp_5y": min(gdp_history),
        "collapse_day": collapse_day,
        "final_sectors": {s.id: output[s.id] for s in SECTORS},
        "final_human_backlog": {s.id: q_human[s.id] / N_UNITS for s in SECTORS},
        "gdp_series": gdp_history if record_series else None,
        "sector_series": sector_history if record_series else None,
    }


def sweep_human_withdrawal(
    tasks: Dict[str, dict],
    regimes: List[str],
    human_levels: List[float],
    targeted: bool,
    n_seeds: int = 15,
) -> Dict[str, List[dict]]:
    results: Dict[str, List[dict]] = {}
    for regime in regimes:
        rows = []
        for h in human_levels:
            trials = [
                run_single_trajectory(tasks, regime, h, targeted_allocation=targeted, seed=100 + i)
                for i in range(n_seeds)
            ]
            collapse_days = [t["collapse_day"] for t in trials if t["collapse_day"] is not None]
            rows.append({
                "human_pct": round(h * 100.0, 2),
                "day30_gdp": statistics.mean(t["day30_gdp"] for t in trials),
                "year1_gdp": statistics.mean(t["year1_gdp"] for t in trials),
                "year5_gdp": statistics.mean(t["final_gdp"] for t in trials),
                "year5_gdp_std": statistics.stdev(t["final_gdp"] for t in trials) if n_seeds > 1 else 0.0,
                "mean_5y_gdp": statistics.mean(t["mean_gdp_5y"] for t in trials),
                "collapse_prob": len(collapse_days) / n_seeds,
                "median_collapse_day": statistics.median(collapse_days) if collapse_days else None,
                "final_energy": statistics.mean(t["final_sectors"]["energy"] for t in trials),
                "final_water": statistics.mean(t["final_sectors"]["water"] for t in trials),
                "final_mfg": statistics.mean(t["final_sectors"]["manufacturing"] for t in trials),
                "final_logistics": statistics.mean(t["final_sectors"]["logistics"] for t in trials),
                "final_digital": statistics.mean(t["final_sectors"]["digital_finance"] for t in trials),
                "final_public": statistics.mean(t["final_sectors"]["public_care"] for t in trials),
            })
        results[regime] = rows
    return results


def bottleneck_attribution(tasks: Dict[str, dict], regime: str = "legacy_sota", human_fraction: float = 0.05) -> List[dict]:
    """
    Tests each task individually by setting ONLY that task's AI coverage to 0.99 (solved!)
    under a low-human stress scenario (5% uniform human workforce) and measuring the
    resulting 5-year GDP gain. Reveals the true highest-leverage impediments!
    """
    n_seeds = 8
    base_trials = [
        run_single_trajectory(tasks, regime, human_fraction, targeted_allocation=False, seed=500 + i)
        for i in range(n_seeds)
    ]
    base_gdp = statistics.mean(t["final_gdp"] for t in base_trials)
    base_mean = statistics.mean(t["mean_gdp_5y"] for t in base_trials)

    # Collect all task IDs actively used by our 8 sectors
    active_ids = set()
    for s in SECTORS:
        active_ids.update(s.mro_task_ids + s.ops_task_ids + s.coord_task_ids)

    impacts = []
    for tid in sorted(active_ids):
        t = tasks[tid]
        curr_cov = task_coverage(t, regime)
        if curr_cov >= 0.95:
            continue
        solved_trials = [
            run_single_trajectory(
                tasks, regime, human_fraction, targeted_allocation=False,
                seed=500 + i, overrides={tid: 0.99}
            )
            for i in range(n_seeds)
        ]
        new_gdp = statistics.mean(x["final_gdp"] for x in solved_trials)
        new_mean = statistics.mean(x["mean_gdp_5y"] for x in solved_trials)
        impacts.append({
            "task_id": tid,
            "category": t["category"],
            "tier": t["tier"],
            "name": t["name"],
            "current_coverage": curr_cov,
            "year5_gdp_lift_pp": (new_gdp - base_gdp) * 100.0,
            "mean5y_gdp_lift_pp": (new_mean - base_mean) * 100.0,
        })

    impacts.sort(key=lambda x: x["year5_gdp_lift_pp"], reverse=True)
    return impacts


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
    invert_x: bool = False,
    ref_lines: List[Tuple[float, str, str]] | None = None,
) -> None:
    """Generates a crisp standalone SVG line chart with zero external dependencies."""
    W, H = 900, 520
    ML, MR, MT, MB = 78, 36, 78, 72
    PW = W - ML - MR
    PH = H - MT - MB

    def sx(x: float) -> float:
        frac = (x - x_min) / max(1e-9, (x_max - x_min))
        if invert_x:
            frac = 1.0 - frac
        return ML + frac * PW

    def sy(y: float) -> float:
        frac = (y - y_min) / max(1e-9, (y_max - y_min))
        return MT + PH - frac * PH

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<rect width="100%" height="100%" fill="#0f172a"/>',
        f'<text x="{ML}" y="34" fill="#f8fafc" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="700">{title}</text>',
        f'<text x="{ML}" y="56" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="13">{subtitle}</text>',
    ]

    # Grid lines Y
    for yi in range(0, 101, 20):
        if y_min <= yi <= y_max:
            py = sy(yi)
            lines.append(f'<line x1="{ML}" y1="{py:.1f}" x2="{ML+PW}" y2="{py:.1f}" stroke="#1e293b" stroke-width="1"/>')
            lines.append(f'<text x="{ML-10}" y="{py+4:.1f}" text-anchor="end" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">{yi}%</text>')

    # Grid lines X (5 ticks)
    for k in range(6):
        xv = x_min + (x_max - x_min) * k / 5.0
        px = sx(xv)
        lines.append(f'<line x1="{px:.1f}" y1="{MT}" x2="{px:.1f}" y2="{MT+PH}" stroke="#1e293b" stroke-width="1"/>')
        lbl = f"{xv:.0f}" if abs(xv - round(xv)) < 1e-6 else f"{xv:.1f}"
        lines.append(f'<text x="{px:.1f}" y="{MT+PH+22}" text-anchor="middle" fill="#94a3b8" font-family="Segoe UI, Arial, sans-serif" font-size="12">{lbl}</text>')

    # Axes
    lines.append(f'<rect x="{ML}" y="{MT}" width="{PW}" height="{PH}" fill="none" stroke="#334155" stroke-width="1.2"/>')
    lines.append(f'<text x="{ML+PW/2:.1f}" y="{H-18}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="600">{x_label}</text>')
    lines.append(f'<text x="24" y="{MT+PH/2:.1f}" text-anchor="middle" fill="#cbd5e1" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="600" transform="rotate(-90 24 {MT+PH/2:.1f})">{y_label}</text>')

    # Reference lines
    if ref_lines:
        for ry, rlabel, rcolor in ref_lines:
            py = sy(ry)
            lines.append(f'<line x1="{ML}" y1="{py:.1f}" x2="{ML+PW}" y2="{py:.1f}" stroke="{rcolor}" stroke-width="1.3" stroke-dasharray="6,4"/>')
            lines.append(f'<text x="{ML+PW-6}" y="{py-6:.1f}" text-anchor="end" fill="{rcolor}" font-family="Segoe UI, Arial, sans-serif" font-size="11">{rlabel}</text>')

    # Data series
    for name, color, pts in series:
        path_d = " ".join(
            f"{'M' if i == 0 else 'L'} {sx(x):.1f} {sy(y):.1f}"
            for i, (x, y) in enumerate(pts)
        )
        lines.append(f'<path d="{path_d}" fill="none" stroke="{color}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>')
        if len(pts) <= 25:
            for x, y in pts:
                lines.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="3.6" fill="{color}"/>')

    # Legend
    lx = ML + 14
    ly = MT + 18
    for idx, (name, color, _) in enumerate(series):
        row_y = ly + idx * 20
        lines.append(f'<line x1="{lx}" y1="{row_y}" x2="{lx+22}" y2="{row_y}" stroke="{color}" stroke-width="3"/>')
        lines.append(f'<text x="{lx+28}" y="{row_y+4}" fill="#e2e8f0" font-family="Segoe UI, Arial, sans-serif" font-size="12">{name}</text>')

    lines.append("</svg>")
    filepath.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tasks = load_tasks()

    regimes = ["legacy_sota", "modular_redesign", "frontier_vla"]
    regime_labels = {
        "legacy_sota": "Legacy SOTA (Drop-in AI)",
        "modular_redesign": "Modular Redesign (Robot-Native)",
        "frontier_vla": "Frontier VLA + Modular",
    }

    # 1. Print sector coverage matrix
    print("=== Sector AI Coverage Summary (from data/task_index.json) ===")
    for r in regimes:
        covs = compute_sector_coverages(tasks, r)
        print(f"\nRegime: {r}")
        for s in SECTORS:
            c = covs[s.id]
            print(f"  {s.id:15s} | OPS={c['ops']*100:5.1f}% | COORD={c['coord']*100:5.1f}% | MRO_norm={c['mro_normal']*100:5.1f}% | MRO_shock={c['mro_shock']*100:5.1f}%")

    # 2. Experiment 1: Uniform Human Withdrawal (100% -> 0%)
    uniform_levels = [1.0, 0.75, 0.50, 0.35, 0.25, 0.20, 0.15, 0.10, 0.05, 0.02, 0.0]
    uniform_res = sweep_human_withdrawal(tasks, regimes, uniform_levels, targeted=False, n_seeds=12)

    # 3. Experiment 2: Targeted Skeleton Crew (30% -> 0%)
    targeted_levels = [0.30, 0.25, 0.20, 0.15, 0.12, 0.10, 0.08, 0.06, 0.05, 0.04, 0.03, 0.02, 0.01, 0.0]
    targeted_res = sweep_human_withdrawal(tasks, regimes, targeted_levels, targeted=True, n_seeds=12)

    # 4. Experiment 3: 5-Year Time-Series Stress Trajectories (seed=777)
    ts_zero_sota = run_single_trajectory(tasks, "legacy_sota", 0.0, targeted_allocation=False, seed=777, record_series=True)
    ts_zero_mod = run_single_trajectory(tasks, "modular_redesign", 0.0, targeted_allocation=False, seed=777, record_series=True)
    ts_zero_vla = run_single_trajectory(tasks, "frontier_vla", 0.0, targeted_allocation=False, seed=777, record_series=True)
    ts_skel5_sota = run_single_trajectory(tasks, "legacy_sota", 0.05, targeted_allocation=True, seed=777, record_series=True)
    ts_skel5_mod = run_single_trajectory(tasks, "modular_redesign", 0.05, targeted_allocation=True, seed=777, record_series=True)

    # 5. Experiment 4: Bottleneck Attribution (Legacy SOTA @ 5% uniform humans & Modular @ 2% uniform)
    attr_sota = bottleneck_attribution(tasks, regime="legacy_sota", human_fraction=0.05)
    attr_mod = bottleneck_attribution(tasks, regime="modular_redesign", human_fraction=0.02)

    # Save CSVs & JSON summary
    with open(OUT_DIR / "uniform_sweep.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["regime"] + list(uniform_res["legacy_sota"][0].keys()))
        writer.writeheader()
        for r, rows in uniform_res.items():
            for row in rows:
                writer.writerow({"regime": r, **row})

    with open(OUT_DIR / "targeted_sweep.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["regime"] + list(targeted_res["legacy_sota"][0].keys()))
        writer.writeheader()
        for r, rows in targeted_res.items():
            for row in rows:
                writer.writerow({"regime": r, **row})

    summary = {
        "uniform_sweep": uniform_res,
        "targeted_sweep": targeted_res,
        "top_bottlenecks_legacy_sota": attr_sota[:12],
        "top_bottlenecks_modular_redesign": attr_mod[:12],
        "zero_human_5y_snapshot": {
            "legacy_sota": {k: v for k, v in ts_zero_sota.items() if k not in ("gdp_series", "sector_series")},
            "modular_redesign": {k: v for k, v in ts_zero_mod.items() if k not in ("gdp_series", "sector_series")},
            "frontier_vla": {k: v for k, v in ts_zero_vla.items() if k not in ("gdp_series", "sector_series")},
        },
    }
    with open(OUT_DIR / "sim01_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    # Generate SVG Charts
    write_svg_line_chart(
        OUT_DIR / "chart1_uniform_withdrawal.svg",
        "Simulation 1A: 5-Year GDP Survival Under Uniform Human Withdrawal",
        "UK-archetype economy (15-trial mean) | X-axis moves from 100% human workforce down to 0%",
        "Remaining Human Workforce (% of Baseline, Uniform Withdrawal)",
        "Year-5 Real GDP (% of Baseline)",
        [
            (regime_labels["legacy_sota"], "#f43f5e", [(r["human_pct"], r["year5_gdp"] * 100) for r in uniform_res["legacy_sota"]]),
            (regime_labels["modular_redesign"], "#f59e0b", [(r["human_pct"], r["year5_gdp"] * 100) for r in uniform_res["modular_redesign"]]),
            (regime_labels["frontier_vla"], "#10b981", [(r["human_pct"], r["year5_gdp"] * 100) for r in uniform_res["frontier_vla"]]),
        ],
        x_min=0, x_max=100, invert_x=True,
        ref_lines=[(90, "90% Stability Threshold", "#38bdf8"), (50, "50% Systemic Collapse", "#ef4444")],
    )

    write_svg_line_chart(
        OUT_DIR / "chart2_targeted_skeleton_crew.svg",
        "Simulation 1B: Minimum Human Skeleton Crew (Concentrated in MRO & Hard Bottlenecks)",
        "AI absorbs all automatable OPS/COORD; remaining humans focused strictly on MRO & T3/T4 gaps",
        "Targeted Human Skeleton Crew (% of Baseline National Workforce)",
        "Year-5 Real GDP (% of Baseline)",
        [
            (regime_labels["legacy_sota"], "#f43f5e", [(r["human_pct"], r["year5_gdp"] * 100) for r in targeted_res["legacy_sota"]]),
            (regime_labels["modular_redesign"], "#f59e0b", [(r["human_pct"], r["year5_gdp"] * 100) for r in targeted_res["modular_redesign"]]),
            (regime_labels["frontier_vla"], "#10b981", [(r["human_pct"], r["year5_gdp"] * 100) for r in targeted_res["frontier_vla"]]),
        ],
        x_min=0, x_max=30, invert_x=True,
        ref_lines=[(90, "90% Stability Threshold", "#38bdf8"), (50, "50% Systemic Collapse", "#ef4444")],
    )

    # Downsample daily 1825-day trajectories to weekly (260 pts) for crisp SVG
    def weekly_pts(series_vals: List[float]) -> List[Tuple[float, float]]:
        return [(i / 365.0, series_vals[i] * 100.0) for i in range(0, len(series_vals), 7)]

    write_svg_line_chart(
        OUT_DIR / "chart3_zero_human_decay.svg",
        "Simulation 1C: 5-Year GDP Trajectory Under Zero Humans vs. 5% Skeleton Crew",
        "Includes seasonal winter storms (Storm Arwen class) & cascading infrastructure decay",
        "Years Elapsed",
        "Real GDP (% of Baseline)",
        [
            ("Legacy SOTA — 0% Humans", "#f43f5e", weekly_pts(ts_zero_sota["gdp_series"])),
            ("Modular Redesign — 0% Humans", "#f59e0b", weekly_pts(ts_zero_mod["gdp_series"])),
            ("Frontier VLA — 0% Humans", "#10b981", weekly_pts(ts_zero_vla["gdp_series"])),
            ("Legacy SOTA — 5% Targeted Crew", "#a855f7", weekly_pts(ts_skel5_sota["gdp_series"])),
            ("Modular Redesign — 5% Targeted Crew", "#38bdf8", weekly_pts(ts_skel5_mod["gdp_series"])),
        ],
        x_min=0, x_max=5, invert_x=False,
        ref_lines=[(90, "90% Stability Threshold", "#64748b"), (50, "50% Systemic Collapse", "#ef4444")],
    )

    # Console Summary Report
    print("\n=== EXPERIMENT 1: UNIFORM HUMAN WITHDRAWAL (Year-5 GDP %) ===")
    print(f"{'Humans%':>8s} | {'Legacy SOTA':>12s} | {'Modular':>12s} | {'Frontier VLA':>12s}")
    for i, h in enumerate(uniform_levels):
        print(
            f"{h*100:7.1f}% | "
            f"{uniform_res['legacy_sota'][i]['year5_gdp']*100:11.1f}% | "
            f"{uniform_res['modular_redesign'][i]['year5_gdp']*100:11.1f}% | "
            f"{uniform_res['frontier_vla'][i]['year5_gdp']*100:11.1f}%"
        )

    print("\n=== EXPERIMENT 2: TARGETED SKELETON CREW (Year-5 GDP %) ===")
    print(f"{'Crew%':>8s} | {'Legacy SOTA':>12s} | {'Modular':>12s} | {'Frontier VLA':>12s}")
    for i, h in enumerate(targeted_levels):
        print(
            f"{h*100:7.1f}% | "
            f"{targeted_res['legacy_sota'][i]['year5_gdp']*100:11.1f}% | "
            f"{targeted_res['modular_redesign'][i]['year5_gdp']*100:11.1f}% | "
            f"{targeted_res['frontier_vla'][i]['year5_gdp']*100:11.1f}%"
        )

    print("\n=== EXPERIMENT 3: ZERO-HUMAN COLLAPSE TIMELINE (Seed 777) ===")
    for lbl, tr in [("Legacy SOTA (0% H)", ts_zero_sota), ("Modular (0% H)", ts_zero_mod), ("Frontier VLA (0% H)", ts_zero_vla)]:
        print(
            f"  {lbl:22s} | Day30={tr['day30_gdp']*100:5.1f}% | Yr1={tr['year1_gdp']*100:5.1f}% | "
            f"Yr5={tr['final_gdp']*100:5.1f}% | Collapse(<50%) Day={tr['collapse_day']}"
        )
        print(
            f"     Final Sectors: Energy={tr['final_sectors']['energy']*100:4.1f}% "
            f"Water={tr['final_sectors']['water']*100:4.1f}% "
            f"Logistics={tr['final_sectors']['logistics']*100:4.1f}% "
            f"Mfg={tr['final_sectors']['manufacturing']*100:4.1f}% "
            f"Digital={tr['final_sectors']['digital_finance']*100:4.1f}%"
        )

    print("\n=== EXPERIMENT 4: TOP BOTTLENECK TASKS (Legacy SOTA @ 5% Uniform Humans) ===")
    for item in attr_sota[:10]:
        print(
            f"  {item['task_id']:9s} ({item['category']:5s}/{item['tier']}) "
            f"cov={item['current_coverage']*100:4.0f}% -> Yr5 GDP lift: +{item['year5_gdp_lift_pp']:5.2f} pp | {item['name']}"
        )

    print("\n=== EXPERIMENT 4B: TOP BOTTLENECK TASKS (Modular Redesign @ 2% Uniform Humans) ===")
    for item in attr_mod[:10]:
        print(
            f"  {item['task_id']:9s} ({item['category']:5s}/{item['tier']}) "
            f"cov={item['current_coverage']*100:4.0f}% -> Yr5 GDP lift: +{item['year5_gdp_lift_pp']:5.2f} pp | {item['name']}"
        )


if __name__ == "__main__":
    main()
