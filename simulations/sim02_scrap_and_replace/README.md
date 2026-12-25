# Simulation 2: The "Scrap-and-Replace" Escape Hatch

## Objective
Test the engineering bypass surfaced by Simulation 1: **Can a 0%-human AI-driven UK economy achieve long-run (10-year) stability by treating un-repairable broken assets as disposable modules (automated Scrap-and-Replace + `N+k` hot-standby buffers), and what CapEx ("Scrap Tax"), energy, corridor-clutter, and trade-embargo penalties does it incur?**

## Empirical Calibration
- **UK Baseline GFCF (ONS Blue Book)**: ~17.5% of GDP normally goes to fixed capital formation (baseline Net Disposable GDP = 82.5% of Gross GDP).
- **Industrial Repair-vs-Replace Cost Multipliers**: Factory automation repairs cost ~15–30% of replacement (~5× swap multiplier); data center rebuilds ~30–40% (~2.8×); substations/pipes ~3.5×–4.5×, with real-world legacy HV transformer backlogs up to 104+ weeks unless standardized into modular skid e-houses.
- **Task Index**: Directly ingests [data/task_index.json](../../data/task_index.json).

## Regimes Tested
1. `legacy_sota`: Current AI/robotics + Scrap-and-Replace on legacy UK infrastructure.
2. `modular_redesign`: Retrofitted modular skids, racks, and fleets, with residual legacy civil corridors.
3. `greenfield_robot_native`: Clean-slate robotic standardization (accessible utility tunnels, blind-mate e-houses, snap-in workcells) — **without** assuming human-level generalist VLA dexterity.
4. `greenfield_plus_vla`: Clean-slate modular infrastructure + breakthrough generalist VLA robotics.

## Running
```bash
python simulations/sim02_scrap_and_replace/sim_scrap_replace.py
```

## Summary of Verified Results (Step 005)
- **10-Year Zero-Human Survival (`0% Humans + Scrap-and-Replace`)**:
  - `legacy_sota`: Collapses Day 149 (Yr10 Gross `0.7%`, Net `0.0%`).
  - `modular_redesign`: Slow-motion corridor saturation — Yr1 `82.6%` → Yr5 `78.4%` → Yr10 `55.3%` Gross / **`24.9%` Net GDP** (`CapEx/GDP = 62.9%`).
  - `greenfield_robot_native`: Flat 10-year steady state (`89.2%` Gross GDP), but pays a heavy **Scrap Tax** (`CapEx/GDP = 43.9%`, **`60.6%` Net GDP**).
  - `greenfield_plus_vla`: `94.1%` Gross / **`83.6%` Net GDP** (`CapEx/GDP = 26.8%`).
- **The Economic Parity Wall**: `Modular Redesign + 3% Targeted Human Crew (No Scrap)` delivers **`89.3%` Net Disposable GDP** (`CapEx/GDP = 18.4%`)—outperforming *both* 0%-human Greenfield regimes on net surplus!
- **Visualizations**:
  - [chart1_10y_zero_human_scrap.svg](outputs/chart1_10y_zero_human_scrap.svg)
  - [chart2_scrap_tax_frontier.svg](outputs/chart2_scrap_tax_frontier.svg)
  - [chart3_embargo_shock.svg](outputs/chart3_embargo_shock.svg)
