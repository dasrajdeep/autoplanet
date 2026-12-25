# Simulation 5: Financial & Real Estate Balance-Sheet Transition (`SIC K, L`)

## Objective
Model the 15-year quarterly (`2026 → 2041`) balance-sheet stress across UK commercial banks, residential mortgages, commercial real estate (CRE), pension funds (DB/DC), and insurance underwriting as 97% of wage employment is displaced by AI—specifically testing whether **Simulation 3's winning Three-Layer Hybrid (9% GDP LVT)** accidentally triggers a UK banking crisis unless paired with dedicated financial balance-sheet bridges.

## Empirical UK Calibration (Bank of England / FCA / ONS / PPF)
- **UK Residential Mortgage Stock**: **£1,750B** (~91% of household debt; UK 2–5 yr short fixed-rate refinancing cycle).
- **UK Housing Stock**: **£8,500B** (avg UK house price ~£273k); **CRE Bank Loans**: **£250B**; **Corporate/SME Loans**: **£450B**; **Bank Gilt Holdings**: **£350B**.
- **UK Commercial Bank Capitalization (BoE)**: **£470B CET1** on **£3,120B RWAs** (**15.1% CET1**; BoE regulatory buffer `10.5%`, resolution/insolvency trigger `7.0%`).
- **UK Pension Assets (ONS / PPF)**: **~£3.2T** (~£1.4T private DB with LDI gilt duration exposure, ~£700B private DC relying on ~£110B/yr auto-enrolment payroll contributions).

## Running
```bash
python simulations/sim05_finance_real_estate/sim_finance_re.py
```

## Summary of Verified Results (Step 014)
- **UK Banking & Housing Transition (`2026 → 2041`, BoE Baseline CET1 = `15.1%`, `£470B` Capital)**:
  - `1. Laissez-Faire Unmanaged`: Total banking collapse (`MinCET1 = -5.44%`, `£907B` losses, **`£862B` / `31.4%` GDP bailout**, `67.2%` negative equity, DB LDI crisis `76.9%`).
  - `2. Naive 60% AI Tax`: Total banking + LDI pension meltdown (`MinCET1 = -5.20%`, `£951B` losses, **`£876B` / `31.8%` GDP bailout**, `75%` negative equity, DB funding crashes to **`41.0%`**).
  - `3. Three-Layer Hybrid — Fast 3-Yr LVT (No Bank Bridge)`: **Hidden Balance-Sheet Bomb** — even with calm gilts (`4.5%`) and solvent UBI/SWF, fast LVT capitalization (`MinHPI = 68.0`, `32.6%` negative equity) + UK 2–5 yr mortgage refi freeze + CRE crash inflict `£499B` losses, pushing **`MinCET1` down to `6.15%` (breaching the 7.0% BoE insolvency floor; `£201B` / `7.3%` GDP bailout!)**.
  - `4. Three-Layer Hybrid — Managed Balance-Sheet Bridge`: **Zero-Bailout Winner** (`MinCET1 = 13.92%`, `£167B` absorbed organically, **`£0B` bailout**, `MinHPI = 87.8`, `10.0%` negative equity, DB funding `95.8%`).
  - `5. Sovereign Shared-Equity Mortgage Jubilee`: Safe (`MinCET1 = 13.72%`, `9.7%` negative equity), but costs **`12.4%` of GDP (`~£340B`)** in upfront sovereign debt.
- **Pension & Insurance Inversion**: Workplace DC payroll inflows collapse `-94%` (`£110B/yr → £6.6B/yr`), requiring Citizen SWF retirement absorption; insurance shifts from diversified Motor/Employer liability (`-78%`) to correlated AI/Cyber/Autonomous systemic tail risk (`+260%`).
- **Visualizations**:
  - [chart1_bank_cet1_solvency.svg](outputs/chart1_bank_cet1_solvency.svg)
  - [chart2_housing_and_negative_equity.svg](outputs/chart2_housing_and_negative_equity.svg)
  - [chart3_lvt_phasein_bank_frontier.svg](outputs/chart3_lvt_phasein_bank_frontier.svg)
