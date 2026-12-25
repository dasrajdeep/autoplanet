# Simulation 6: The Voluntary Human-Authenticity Economy & Sovereign Democratic Legitimacy (`SIC I, O, P, Q, R, S, T`)

## Objective
Quantify the non-technical human-preference, unpaid-care, legal-liability, and democratic-legitimacy dynamics of a post-labor UK-archetype region over 15 years (`2026 → 2041`), completing full coverage across all 20 UK SIC 2007 industries.

## Empirical Calibration (ONS)
- **UK Disposable-Income Gini Baseline**: `0.35` (35%).
- **ONS Household Satellite Account (`SIC T`, outside GDP)**: **£1.5–1.6 trillion (~52% UK GDP)**, split between automatable domestic transport/chores (~£550B) and relational childcare (~£380B) + adult/elder care (~£185B+) + family/civic life.
- **Coupled Inputs from Simulations 1–5**: `3.0%` physical MRO floor (Sim 1–2), `125.4` vs `26.8` Real Citizen Living Standard (Sim 3), and HMRC payroll-tax leverage falling from `56.4% → ~5%`.

## Running
```bash
python simulations/sim06_authenticity_legitimacy/sim_authenticity_legitimacy.py
```

## Summary of Verified Results (Step 017)
- **Year-15 Societal Equilibrium Across 5 Architectures (`2026 Baseline: Gini=0.35, DemLev=72, Legit~72`)**:
  - `1. Laissez-Faire Techno-Oligarchy`: `Auth 0.0%` | `Gini 0.800` | `DemLev 17.6` | `15y Crisis 94.7%` | **Legitimacy `13.2`**
  - `2. Paternalistic State AI Welfare`: `Auth 2.7%` | `Gini 0.386` | `DemLev 31.6` | `15y Crisis 70.5%` | **Legitimacy `56.2`**
  - `3. 0%-Human Autonomous Technocracy`: `Auth 2.0%` | `Gini 0.451` | `DemLev 17.6` | `15y Crisis 91.6%` | **Legitimacy `43.7`**
  - `4. Three-Layer Hybrid — Passive Consumer`: `Auth 3.2%` | `Gini 0.511` | `DemLev 55.1` | `15y Crisis 51.5%` | **Legitimacy `68.3`**
  - `5. Constitutional Human-Centered AI Republic`: **`Auth 13.7%` (`TotH 18.2%`)** | **`CareIdx 158.8`** | **`Gini 0.315`** | **`DemLev 90.1`** | `15y Crisis 16.8%` | **Legitimacy `91.7` (Winner!)**
- **Chess Paradox Multiplier**: Raising Proof-of-Humanity provenance from `0% → 100%` (at 65% origin preference) expands the Voluntary Human-Authenticity Economy **5×** (`2.6% → 12.9%` of adults; up to `17.8%` at 90% preference).
- **Visualizations**:
  - [chart1_sovereign_legitimacy.svg](outputs/chart1_sovereign_legitimacy.svg)
  - [chart2_chess_paradox_authenticity.svg](outputs/chart2_chess_paradox_authenticity.svg)
  - [chart3_democratic_leverage_inversion.svg](outputs/chart3_democratic_leverage_inversion.svg)
