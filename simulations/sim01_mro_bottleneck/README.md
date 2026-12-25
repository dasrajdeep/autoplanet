# Simulation 1: The MRO Wall & Cascading Uptime Decay

## Objective
Quantify how an AI-driven, politically autonomous UK-archetype economy (trading with other AI-driven regions via protocol) behaves as human labor is withdrawn—testing the hypothesis from **Step 002–003** that un-automated physical **Maintenance, Repair & Overhaul (`MRO`)** acts as a multiplicative bottleneck even when `OPS` and `COORD` exceed 90% AI automation.

## Empirical Calibration Sources
1. **UK Sector Structure (ONS GVA & Workforce Jobs)**:
   - Services ~80% GVA/workforce (Digital/Finance/Prof/Real Estate ~53.5% GVA; Public/Health/Care/Consumer ~18.0%; Logistics/Transport/Wholesale ~8.5%), Manufacturing ~9.0%, Construction ~6.1%, Utilities (Energy + Water/Waste) ~3.1%, Agriculture & Extraction ~1.8%.
2. **Power Grid Reliability & Storm Shocks (Ofgem / National Grid)**:
   - Normal baseline ~35–40 Customer Interruptions per 100 customers/yr, punctuated by severe winter windstorms (e.g., Storm Arwen 2021 knocking out >1M customers, taking up to 13 days for human crews on overhead rural lines).
3. **Water Infrastructure Faults (Ofwat / Discover Water)**:
   - ~350,000–425,000 km of mains in England & Wales experiencing ~127–169 physical bursts/repairs per 1,000 km/yr (~50,000–65,000 underground main repairs/yr), surging during freeze-thaw and dry-soil weather shocks.
4. **Industrial Downtime & MRO Wrench-Time Efficiency (Siemens / Limble / AssemblyMag)**:
   - Manufacturing plants lose 5–20% productivity (~800 hrs/yr) to unplanned downtime (~80% equipment failure); maintenance staff are 3–8% of discrete plant headcount (higher in continuous-process/utilities).
   - Human technicians currently spend ~3 hours or less per shift on hands-on wrench time (~35%); AI diagnostics, telemetry, spare-parts auto-ordering, and routing (`MRO-02`/`MRO-03`) are modeled as lifting effective hands-on repair throughput by **1.9×** (~67% wrench time) for remaining human technicians.

## Model Summary
- **Source of Truth**: Directly ingests all 50 tasks from [data/task_index.json](../../data/task_index.json).
- **8 Coupled Sectors**: Energy, Water, Agriculture/Mining, Manufacturing, Construction, Logistics/Ports, Digital/Finance/Services, Public/Health/Care.
- **Inter-Regional AI Trade Protocol**: Mitigates shortfalls in *tradable* goods (food, manufactured spares, remote cloud failover) conditional on domestic `Logistics & Ports` + `Digital/COORD` availability—while *non-tradable* domestic physical networks (power lines, water mains, ports, domestic MRO) cannot be imported.
- **3 Technological Regimes**:
  1. `legacy_sota`: Current SOTA AI/robotics on legacy UK infrastructure.
  2. `modular_redesign`: Infrastructure, fleets, racks, and factories redesigned for blind-mate robotic swap-out.
  3. `frontier_vla`: Modular redesign + breakthrough generalist dexterous VLA robots closing 65% of remaining physical gaps (governance/legitimacy `COORD-14` still human-anchored).

## Running the Simulation
```bash
python simulations/sim01_mro_bottleneck/sim_mro_economy.py
```

Outputs are written to `outputs/` (`sim01_summary.json`, `uniform_sweep.csv`, `targeted_sweep.csv`, and standalone SVG charts).

## Summary of Verified Results (Step 004)
- **Uniform Withdrawal Cliff (Year-5 GDP)**:
  - `legacy_sota`: 99.4% (50% humans) → 83.8% (35%) → **27.6% (25%)** → 1.4% (0%).
  - `modular_redesign`: 95.1% (20% humans) → **56.9% (15%)** → 28.4% (10%) → 5.6% (0%).
  - `frontier_vla`: 99.5% (10% humans) → 82.4% (5%) → **50.3% (2%)** → 30.4% (0%).
- **Targeted Skeleton Crew Needed for ≥90% Year-5 GDP**:
  - `legacy_sota`: **~15%** of baseline national workforce (91.8% GDP; 99.5% at 25%).
  - `modular_redesign`: **~3%** of baseline national workforce (90.3% GDP; 99.0% at 10%).
  - `frontier_vla`: **~1%** of baseline national workforce (94.9% GDP; 99.2% at 4%).
- **Zero-Human Collapse Timeline (<50% GDP)**:
  - `legacy_sota`: **Day 58** (~2 months)
  - `modular_redesign`: **Day 287** (~9.5 months)
  - `frontier_vla`: **Day 982** (~2.7 years)
- **Visualizations**:
  - [chart1_uniform_withdrawal.svg](outputs/chart1_uniform_withdrawal.svg)
  - [chart2_targeted_skeleton_crew.svg](outputs/chart2_targeted_skeleton_crew.svg)
  - [chart3_zero_human_decay.svg](outputs/chart3_zero_human_decay.svg)
