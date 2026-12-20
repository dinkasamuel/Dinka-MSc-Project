# Dashboard evaluation (A16, D3, R16)

This file covers the **Evaluation lane** of the UML activity diagram ([uml.md](uml.md)): **A16**, the researcher-led evaluation, and **D3**, which asks whether issues were found and sends any fixes back to A13. It answers **RQ4**: *how effectively can a reproducible Power BI artefact communicate these relationships and their limitations to an informed non-specialist?* It delivers **Obj6**.

**Requirement R16:** 6–8 task scenarios (cognitive walkthrough), Nielsen's ten heuristics with severity ratings, and a dashboard-versus-notebook number check. Issues are fixed and re-checked. Every task and heuristic is recorded with its result, issue, fix and re-check.

**Who evaluated:** the researcher only, with no participants (see [requirements.md](requirements.md), R16). Self-evaluation bias is a limitation. The researcher built the dashboard, so problems a first-time user would meet may be missed.

The build, the wording check (A14) and the accessibility check (A15) are recorded in [dashboard.md](dashboard.md).

**Planned addition:** a small evaluation with three participants, to test this self-evaluation bias, is planned in [user_evaluation_plan.md](user_evaluation_plan.md). Its results will be added here as Part 4.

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

## Part 2: Task scenarios (cognitive walkthrough)

*Status: done (20 December 2026). 7 tasks: 6 completed, 1 completed with difficulty, 0 failed. 7 issues: 3 fixed and re-checked, 4 cosmetic issues kept with a reason.*

**User:** an informed non-specialist, for example a council officer, journalist or water-company customer representative. They are comfortable with charts but not with regression or confidence intervals.

**Method:** a cognitive walkthrough (Wharton et al., 1994). The researcher does each task as that user, starting from the Home page, and asks four questions at each step:
1. Will the user know what to do?
2. Will they see how to do it?
3. Will they link that control to their goal?
4. Will they understand the result?

Each task is recorded as completed (Yes / With difficulty / No), with any issue rated on Nielsen's severity scale: 0 not a problem, 1 cosmetic, 2 minor, 3 major, 4 catastrophe.

| # | Task | Covers | Correct answer |
|---|---|---|---|
| T1 | Find the dashboard's main answer: is base spending linked with these sewer outcomes? | Home, RQ2 | No clear association for any outcome |
| T2 | Did pollution incidents at Thames Water rise or fall between 2017-18 and 2024-25? | RQ1 | Rose, from 27.80 to 43.13 per 10,000 km of sewer |
| T3 | For sewer collapses, what is the estimated difference for 10% more spending, its 95% range, and is it a clear association? | RQ2 | −0.22, from −1.57 to 1.14; no, the range crosses zero |
| T4 | Which check comes closest to showing a link, and why is it not reported as a finding? | RQ3 | Pollution with spending one year earlier (−2.12); its 95% range (−4.83 to 0.59) crosses zero |
| T5 | Where do the sewer collapse figures come from, and what unit are they in? | Definitions | Ofwat Historical performance trends file (code OUT5_11_PR24_OFWAT); collapses per 1,000 km of sewer |
| T6 | Can you conclude that more spending causes fewer floods? Why or why not? | Home limits, RQ2 | No: these are associations, not causes, and there is no clear association; small sample |
| T7 | Using only the keyboard, go from Home to RQ3 Checks and read the pollution chart's numbers as a table. | Navigation, A15 | Ctrl+F6, Tab, Ctrl+→, arrow keys, Ctrl+Enter, Tab, Alt+Shift+F11 |

**Results**

| # | Completed | Steps taken | Issue found | Severity | Fix | Re-check |
|---|---|---|---|---|---|---|
| T1 | Yes | Home → page tabs at the bottom of Power BI Desktop → RQ2 Links → result box | **I1:** the page buttons at the top need Ctrl+click in Power BI Desktop. This is Desktop's edit-mode behaviour; a plain click works in the published report. A reader who opens the `.pbix` in Desktop may think the buttons are broken. **I2:** "See RQ2 Links" on the Home cards looks like a link but is plain text. The answer was also on the Home RQ2 card, but the researcher went to the page instead | I1: 2 (minor); I2: 1 (cosmetic) | | |
| T2 | Yes | Home cards → page tabs → RQ1 Trends → measure picker: Pollution incidents → Thames Water panel; rise visible at a glance; exact values (27.80, 43.13) by hovering | None new (page tabs used again, see I1) | 0 | | |
| T3 | Yes | Page tabs → RQ2 Links → Sewer collapses chart: estimate label −0.22, range labels −1.57 and 1.14; result box and explanation ("If the bar crosses zero, there is no clear association") | **I3:** walkthrough question 4. The explanation says "Bar = 95% range", but nowhere does the dashboard say what a 95% range means, so a non-statistician can follow the rule ("crosses zero") without knowing why | 2 (minor) | | |
| T4 | Yes | Page tabs → RQ3 Checks → Pollution chart: lowest dot "Timing: spending one year earlier" at −2.12, with its bar crossing zero → result box ("a pattern to discuss, not a finding") | **I4:** the researcher asked *why* it is worth discussing. The dashboard says it is a pattern to discuss but not the reasons (the two methods disagree; it is 1 of 10 checks; the two-year check shows nothing). Those reasons are only in the notebook | 1 (cosmetic) | | |
| T5 | With difficulty | Unit: from the chart subtitle on RQ2 or RQ3 (quick). Source: page tabs → Definitions → data dictionary, scrolling through 18 rows to find `collapses_per_1000km` → Source column (slow) | **I5:** the dictionary is listed by technical column name (for example `collapses_per_1000km`), which a non-specialist does not know, and the outcome rows are mixed in with 15 others. The plain name is in the second column | 2 (minor) | | |
| T6 | Yes | Home → read down the page → Limits of this evidence: "These are associations, not causes." (The same sentence is in the RQ2 and RQ3 explanation boxes) | **I6:** the caveat is found only by reading; the researcher doubted that every reader would read that far, although the amount of text was judged acceptable. The answer could also add that there is no clear association at all, which is on the RQ2 card | 1 (cosmetic) | | |
| T7 | Yes | Ctrl+F6 → Tab to the page buttons → Ctrl+→ → arrow keys to RQ3 Checks → Ctrl+Enter → Tab to the pollution chart → Alt+Shift+F11. About 15 key presses; described as "quite seamless" | **I7:** when keyboard focus lands on a text box in Power BI Desktop, the text-editing toolbar pops up. This is Desktop edit-mode behaviour and does not appear in the published report | 1 (cosmetic) | | |

The Fix and Re-check columns are filled in the issue table below, so each decision is recorded in one place.

**Issues, decisions and re-checks (D3)**

Rule used: fix every issue rated 2 or above; keep cosmetic issues (1) only with a stated reason.

| Issue | Severity | Decision | What was done | Re-check |
|---|---|---|---|---|
| I1 Page buttons need Ctrl+click in Desktop | 2 | Fix | Tip beside the page buttons on Home: "Tip: in Power BI Desktop, hold Ctrl and click a page button." Grey `#4D4D4D`, 14 pt (7.59:1 on the page), alt text added, placed after the navigator in the tab order | Checked in the saved file. While the tip was added, the Home navigator was nudged to x 31, y 97; it was reset to x 24, y 96 to match the other pages |
| I2 "See … " lines look like links | 1 | Keep | The I1 tip now tells readers how to reach each page, so the lines work as directions | — |
| I3 "95% range" not explained | 2 | Fix | RQ2 and RQ3 explanation boxes now read "Bar = 95% range, the values the data are consistent with." | Checked in the saved file (text, 16 pt) |
| I4 No reason given for discussing the pollution pattern | 1 | Keep | The reasons (methods disagree; 1 of 10 checks; the two-year check shows nothing) need more space than the page has (Nielsen #8). They are in the notebook (A10) and the report | — |
| I5 Data dictionary hard to search | 2 | Fix | **Meaning** moved to the first column, and the table sorted by it (A to Z) | Checked in the saved file (column order and sort) |
| I6 The causal caveat must be read to be found | 1 | Keep | The same sentence appears on Home, RQ2 and RQ3, so readers who skip Home still meet it | — |
| I7 Text-editing toolbar appears during keyboard use | 1 | Keep | Power BI Desktop edit-mode behaviour that is not under the author's control; it does not occur in the published report | — |

## Part 3: Nielsen's ten usability heuristics

*Status: done (20 December 2026). Ratings confirmed by the researcher. Highest remaining severity is 1 (cosmetic); the one minor issue found (H1a) was fixed and re-checked.*

**Method:** each heuristic (Nielsen, 1994) was checked against the whole dashboard, using the evidence from the build, the A14 and A15 checks and the task scenarios. Severity uses the same 0–4 scale as Part 2 and is the worst remaining problem for that heuristic.

**Severity scale (Nielsen, 1995).** Each rating weighs three things: **frequency** (how many users will meet the problem), **impact** (how hard it is to get past) and **persistence** (whether it bothers users every time, or only once).

| Rating | Meaning | Rule of thumb |
|---|---|---|
| 0 | Not a usability problem | No action |
| 1 | Cosmetic | Fix only if there is spare time |
| 2 | Minor | Low priority, but fix |
| 3 | Major | Important; high priority |
| 4 | Usability catastrophe | Must fix before release |

| # | Heuristic | Evidence for | Problems found | Severity | Action |
|---|---|---|---|---|---|
| H1 | Visibility of system status | The current page is shown in the navigator by a dark fill **and** bold underlined text; every page has a title and tag; the RQ1 picker shows the chosen measure | **H1a:** the RQ1 picker keeps whatever measure was chosen when the file was last saved (now "Sewer collapses", left over from Task 2), so the opening view is not controlled | 2 | Fixed: "Base spending per property" selected and saved; checked in the saved file. Rule for future saves: return the picker to Base spending and save from Home |
| H2 | Match between system and the real world | Plain names for outcomes, units in every subtitle, "lower is better", "associations, not causes", years written as 2017-18; "95% range" now explained (I3) | The introduction uses the regulator's terms "network-plus" and "base spending"; they are defined in the data dictionary, but not on Home | 1 | Keep: these are Ofwat's official terms, needed for accuracy, and defined on the Definitions page |
| H3 | User control and freedom | Any page can be reached from any page; the picker can be changed at any time; clicking a chart no longer blanks the others (cross-filtering turned off) | Ctrl+click in Desktop (I1, fixed with a tip) | 1 | Fixed (I1) |
| H4 | Consistency and standards | Same header, tag, navigator, explanation and result box on every page; RQ2 and RQ3 charts identical in size, colour, label style and 2-decimal numbers; same font sizes throughout | None remaining (heights, decimals and label backgrounds were aligned during the build) | 0 | — |
| H5 | Error prevention | The picker allows only one measure, so units are never mixed; chart interactions are turned off; objects are locked | None | 0 | — |
| H6 | Recognition rather than recall | Every chart page has its own "how to read" box; units are on each chart; the RQ1 measure details table repeats unit and better direction; the Home cards point to each page | The causal caveat must be read (I6, kept); long check names on the RQ3 axis wrap onto 3–5 lines | 1 | Keep (I6, reason given) |
| H7 | Flexibility and efficiency of use | Quick answers on the Home cards; detail by hovering; full keyboard use; show-as-table (Alt+Shift+F11); page tabs and buttons both work | Ctrl+click in Desktop (I1, fixed with a tip) | 1 | Fixed (I1) |
| H8 | Aesthetic and minimalist design | Text cut twice (RQ2 tables dropped; Home cut by about half); one result box per page; a 4-colour accessible palette | The reasons behind the pollution pattern are left out to save space (I4, kept) | 1 | Keep (I4, reason given) |
| H9 | Help users recognise, diagnose and recover from errors | Few error states are possible: no data entry, single-select picker, no filters to clear. The Definitions page shows that all 11 data checks passed | None found | 0 | — |
| H10 | Help and documentation | "How to read" boxes, the Limits box, the data dictionary, the quality checks, the navigation tip, and the reproducible notebook behind every number | No separate help page; the notebook is outside the dashboard | 1 | Keep: the help is placed where it is needed, which Nielsen prefers to a separate manual |

## References

Nielsen, J. (1994) Enhancing the explanatory power of usability heuristics. In: *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '94)*. New York: ACM, pp. 152–158.

Nielsen, J. (1995) *Severity ratings for usability problems*. Nielsen Norman Group. Available at: https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/ (Accessed: 20 December 2026).

Wharton, C., Rieman, J., Lewis, C. and Polson, P. (1994) The cognitive walkthrough method: a practitioner's guide. In: Nielsen, J. and Mack, R.L. (eds.) *Usability inspection methods*. New York: John Wiley & Sons, pp. 105–140.
