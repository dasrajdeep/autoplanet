# Simulation 3: 15-Year Macro Transition, Capital Flight & Sovereign Solvency

## Objective
Quantitatively test the macro-fiscal & ownership bottlenecks identified in **Steps 007–008** as a UK-archetype politically autonomous region transitions over 15 years (`2026 → 2041`) from 100% human employment to the Simulation 2 physical optimum (`Modular Redesign + 3% Targeted Human Crew`) inside an open multi-region AI world.

## Empirical Calibration (ONS / HMRC / OBR 2025/26)
- Baseline GDP = `100.0`; Labor Share = `54%`; Capital Share = `46%`.
- Household Consumption = `62%`; GFCF = `17.5%` (rising to `18.4%` under Modular+3%); Core Gov = `21%`.
- Legacy HMRC Tax Base (~`36%` GDP): Payroll (`20.3%`), VAT (`7.0%`), Corp (`3.9%`), Excise/Other (`4.8%`).
- Starting Sovereign Debt = `100%` GDP; Baseline Gilt Yield = `4.2%` with bond-vigilante repricing above `115%` Debt/GDP or `4.5%` deficit.
- Two-Basket CPI: `62%` AI-reproducible goods (deflationary) vs. `38%` fixed-supply land/housing/human-care (Baumol inflationary).

## Running
```bash
python simulations/sim03_macro_transition/sim_macro_transition.py
```

## Summary of Verified Results (Step 009)
- **Year-15 Outturn Across 5 Policy Regimes (`2026 Baseline = 100`)**:
  - `1. Laissez-Faire`: GDP `107.7` | 97% Living Std **`26.8`** | Debt/GDP **`207.7%`** *(Gilt Crisis)*
  - `2. Naive 60% AI/Corp Tax -> UBI`: GDP **`58.8`** | Capital Index `32.1%` | Debt/GDP **`616.5%`** *(Sovereign Bankruptcy)*
  - `3. Immobile Taxes Only`: GDP `123.9` | 97% Living Std **`60.0`** | Debt/GDP `109.2%` *(Solvent, but below 2026 welfare)*
  - `4. Three-Layer Hybrid (Immobile+SWF+Commons)`: GDP **`149.7`** | 97% Living Std **`125.4`** | Debt/GDP **`92.0%`** *(Winner!)*
  - `5. State-Owned Command AI`: GDP **`79.6`** | 97% Living Std `93.4` | Debt/GDP `158.8%` *(Innovation lag vs rival regions)*
- **Transition Timing Trap**: Delaying SWF seeding from Year 0 → Year 3 → Year 6 → Year 12 drops Year-15 97% Living Standard from **`125.4` → `88.6` → `71.1` → `51.3`**.
- **Visualizations**:
  - [chart1_citizen_living_standard.svg](outputs/chart1_citizen_living_standard.svg)
  - [chart2_sovereign_debt_solvency.svg](outputs/chart2_sovereign_debt_solvency.svg)
  - [chart3_brain_drain_cliff.svg](outputs/chart3_brain_drain_cliff.svg)
