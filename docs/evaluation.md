# Dashboard evaluation (A16, D3, R16)

This file covers the **Evaluation lane** of the UML activity diagram ([uml.md](uml.md)): **A16**, the researcher-led evaluation, and **D3**, which asks whether issues were found and sends any fixes back to A13. It answers **RQ4**: *how effectively can a reproducible Power BI artefact communicate these relationships and their limitations to an informed non-specialist?* It delivers **Obj6**.

**Requirement R16:** 6–8 task scenarios (cognitive walkthrough), Nielsen's ten heuristics with severity ratings, and a dashboard-versus-notebook number check. Issues are fixed and re-checked. Every task and heuristic is recorded with its result, issue, fix and re-check.

**Who evaluated:** the researcher only, with no participants (see [requirements.md](requirements.md), R16). Self-evaluation bias is a limitation. The researcher built the dashboard, so problems a first-time user would meet may be missed.

The build, the wording check (A14) and the accessibility check (A15) are recorded in [dashboard.md](dashboard.md).

## Part 1: Dashboard-versus-notebook number check (R10)

*Status: issue found and fixed (20 December 2026)*

**Method:** the check was done in three steps.
1. **Notebook to export:** every exported value in `outputs/dashboard/` was compared by script with the notebook's full-precision outputs (`rq2_results.csv`, `rq3_sensitivity.csv`, `rq2_minimum_detectable_effect.csv`, `company_year_dataset.csv`).
2. **Export to screen:** the 30 numbers printed on the RQ2 and RQ3 charts (estimate and both range ends for 10 results), as read on screen, were compared with the exported values. They were also compared with the full-precision notebook values, rounded to 2 decimals.
3. **Text to data:** every number or count stated in words on the dashboard was checked against the data.

**Results**

| Step | Values checked | Match | Notes |
|---|---|---|---|
| Notebook to export | 343 | 343 | All within the 3-decimal export rounding; every "clear association" flag matches |
| Export to screen | 30 | 30 | Power BI shows the exported values correctly |
| Screen to notebook (full precision) | 30 | **27** | See issue N1 |
| Text to data | 9 claims | 9 | Spending rose at 9 of 9 companies; flooding and collapses fell at 7 of 9 ("most"); pollution rose at 7 of 9 ("most"); 9 companies; 8 years, 2017-18 to 2024-25; 11 of 11 quality checks passed; 18 defined columns; −2.12 with range −4.83 to 0.59 |

**Issue N1: double rounding (severity: minor).** The notebook rounds the exported values to 3 decimals, and Power BI then rounds them again to 2 decimals. When the third decimal is a 5, the second rounding goes the wrong way:

| Result | Notebook (full precision) | Correct to 2 decimals | Shown on the dashboard |
|---|---|---|---|
| Sewer collapses, main, lower end of range | −1.5748 | −1.57 | −1.58 |
| Flooding, spending per km of sewer, lower end of range | −0.2749 | −0.27 | −0.28 |
| Flooding, spending one year earlier, estimate | −0.1148 | −0.11 | −0.12 |

Each difference is 0.01, so no conclusion changes: every range still crosses zero. But R10 requires the dashboard to match the notebook exactly. The same double rounding appears in the notebook's own summary text, which quotes flooding one year earlier as −0.12.

**Fix (D3 → back to A11 and A13):**
- In the notebook's A11 export cell, the three dashboard tables are now rounded to 6 decimals instead of 3, so Power BI's 2-decimal display rounds the true value only once.
- The notebook summary for A10 was corrected from flooding −0.12 to −0.11.
- `reproducibility_manifest.csv` was deleted, because the outputs were changed on purpose (as the notebook instructs), and the notebook was run twice from the raw data. Run 2 reported **D2: Yes**, and all 11 quality checks passed.
- Only the three dashboard tables (and the manifest) changed. Every other output file is byte-for-byte identical, so the fix touched nothing else.
- Power BI was refreshed.

**Re-check:**
- By script: all 30 chart values in the new export round to the same 2 decimals as the notebook's full-precision values (30 of 30).
- On screen: all three corrected values now show correctly: −1.57 (collapses, lower end of range), −0.27 (flooding per km, lower end of range) and −0.11 (flooding one year earlier). The RQ1 hover values still show 2 decimals.

**Part 1 result: pass after the fix.**
