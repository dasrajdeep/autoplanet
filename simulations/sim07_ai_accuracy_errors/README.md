# Simulation 7: AI Operational Accuracy, Physical Breakage ("AI Breaking Things") & Correlated Cyber/Model Outages

Quantifies what happens when AI is **fallible**—actively breaking physical equipment, mispricing financial risk, eroding public trust, and suffering correlated monoculture software outages ("AI CrowdStrike" zero-day / faulty weight update events).

## Run
```bash
python sim_ai_accuracy_errors.py
```

## Key Findings (10-Year Monthly Coupled Model)
1. **The AI Breakage Cliff (Experiment 7A)**:
   - Under **Unconstrained Monoculture (3% MRO)**, even a **99.0%-accurate AI** (`1%` error rate) generates **41.1% of all physical faults**, overwhelming the 3% human MRO crew (`Yr-10 Net GDP = 28.1%`, `Min CET1 = 4.4%`). Safe unconstrained operation requires **~99.9% accuracy** (`97.1%` Net GDP).
   - Under **Scrap-and-Replace Monoculture (0% H)**, AI errors trigger an **Error-Scrap Spiral**: CapEx jumps from `46.4%` (`99.9%` acc) to `64.2%` (`99.0%` acc → `33.0%` Net GDP) and collapses to `18.7%` Net GDP at `96%` accuracy.
   - **Full Verification Stack** (Hardware Interlocks + 4-Vendor Model Diversity + `1.5%` Human Auditors, costing `+3.0%` CapEx) keeps even a **96.0%-accurate AI** thriving at **`88.6%` Net GDP (`15.1%` CET1, `88.6` Legitimacy)** and reaches **`94.3%` Net GDP** at `99.0%` accuracy.
2. **Correlated "AI CrowdStrike" Zero-Day Shock (Experiment 7B — Month 36 at 99.0% Acc)**:
   - Unconstrained Monoculture drops to **`10.8%` Gross** (`Min CET1 1.9%`); Hardware Interlocks alone protect equipment (`CET1 13.3%`) but still drop to **`27.7%` Gross** (`38.3%` GDP-yr lost).
   - **Full Verification Stack** (4 independent model families, `24%` max vendor share) contains the shock to a **`71.4%` trough** (`8.1%` GDP-yr lost, **`15.1%` CET1**), cutting shock damage by **79–91%**.
3. **The Verification Bottleneck (Experiment 7C)**:
   - Optimal Human Audit & Red-Team Crew scales inversely with raw AI reliability: **`0.5%`** at `99.5%` accuracy, **`1.5%`** at `98.0%`, **`2.0%`** at `95.0%` (`+17.2 pp` Net GDP vs `0%` audit), and **`3.0%`** at `92.0%` (`+34.5 pp` Net GDP).

## Outputs (`outputs/`)
- `sim07_summary.json`, `exp7a_accuracy_sweep.csv`
- `chart1_accuracy_breakage_cliff.svg`
- `chart2_monoculture_cyber_shock.svg`
- `chart3_verification_frontier.svg`
