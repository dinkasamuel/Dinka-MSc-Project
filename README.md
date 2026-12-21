# Wastewater Base Spending and Operational Outcomes

**MSc Data Science project, UWE Bristol.** This project examines whether annual wastewater network-plus **base expenditure** is associated with **internal sewer flooding, sewer collapses and pollution incidents** for England's nine water and sewerage companies, 2017-18 to 2024-25, and communicates the evidence through a reproducible notebook and a Power BI dashboard.

## Research questions

| ID | Question |
|---|---|
| RQ1 | How do base expenditure and the selected outcomes vary across the nine companies between 2017/18 and 2024/25? |
| RQ2 | What associations exist between expenditure and each modelled outcome after recognising company scale, persistent company differences and shared annual conditions? |
| RQ3 | How sensitive are these associations to how base expenditure is scaled, influential companies and the timing assigned to expenditure and performance? |
| RQ4 | How effectively can a reproducible Power BI artefact communicate these relationships and their limitations to an informed non-specialist? |

Aim, objectives and research gaps: [docs/research_design.md](docs/research_design.md).

## Headline findings

- **RQ1:** base spending per property rose about 27% in real terms (all 9 companies spent more). Internal flooding and sewer collapses fell (7 of 9 companies improved on each); pollution incidents rose (only 2 of 9 improved).
- **RQ2:** after allowing for company differences and shared yearly conditions, there is **no clear association** between base spending and any outcome. The data could only detect a link of about 20% of the average rate per 10% more spending, so large links are ruled out; smaller ones cannot be detected with nine companies.
- **RQ3:** the result holds when spending is scaled per km of sewer, when any one company is left out, and when spending is taken one or two years earlier.
- These are **associations, not causes**.

Full results and explanations: [notebooks/analysis.ipynb](notebooks/analysis.ipynb) (see "Summary of findings").

## Repository structure

```
dashboard/           wastewater_dashboard.pbix: the Power BI dashboard (RQ4)
                     theme.json: accessible colour theme used by the dashboard
data/raw/            Original Ofwat files (never edited; fingerprints in outputs/raw_file_register.csv)
docs/                Research design, requirements analysis and UML diagrams
  uml.md                     UML activity diagram
  uml_class_sequence.md      UML class diagram and three sequence diagrams
  dashboard.md               Dashboard build log, wording check (A14) and accessibility check (A15)
  evaluation.md              Dashboard evaluation (A16, D3): number check, tasks, Nielsen heuristics
  user_evaluation_plan.md    Plan and materials for the evaluation with 3 participants
notebooks/           analysis.ipynb: the complete, tagged analysis (main artefact)
outputs/             Everything the notebook produces
  company_year_dataset.csv   The single 72-row dataset used by every step
  data_dictionary.csv        Meaning, unit, source and period of every column
  quality_checks.csv         Results of all automatic checks (C1-C10)
  rq1_*, rq2_*, rq3_*        Result tables for each research question
  figures/                   Charts
  dashboard/                 Plain-language tables for the Power BI dashboard
  reproducibility_manifest.csv  Output fingerprints used by the reproducibility check
tools/               make_uml_diagram.py: redraws the UML activity diagram
                     make_class_sequence_diagrams.py: redraws the class and sequence diagrams
```

## How to run

1. Install Python 3.13 with the packages in [requirements.txt](requirements.txt) (all included in Anaconda).
2. Open `notebooks/analysis.ipynb` in JupyterLab.
3. Run **Kernel → Restart Kernel and Run All Cells**. The notebook reads only `data/raw/` and writes only to `outputs/`.
4. Run it a **second time**: check C10 confirms every output is reproduced byte for byte (UML decision D2).
5. To update the dashboard after a re-run, open the `.pbix` file and click **Home → Refresh** (see below).

## Dashboard

[dashboard/wastewater_dashboard.pbix](dashboard/wastewater_dashboard.pbix) presents the notebook's results for an informed non-specialist (RQ4, Obj5). It only **displays** the tables in `outputs/` and never recalculates them, so every number matches the notebook (R10).

| Page | Answers | Shows |
|---|---|---|
| Home | RQ4 | What the dashboard asks, one key message per research question, and the limits of the evidence |
| RQ1 Trends | RQ1 | Each measure by year, one panel per company, with a measure picker |
| RQ2 Links | RQ2 | The difference in each outcome for 10% more spending, with its 95% range and a zero line |
| RQ3 Checks | RQ3 | The same charts with each sensitivity check beside the main result |
| Definitions | Obj1, Obj6 | Data dictionary and the 11 data-quality checks |

**How to open it**
1. Install **Power BI Desktop** (free, Windows only) from Microsoft.
2. Open `dashboard/wastewater_dashboard.pbix`. It opens on the Home page.
3. In Power BI Desktop, hold **Ctrl** and click a page button to change page, or use the page tabs at the bottom. In a published report, a plain click works.
4. The data is loaded from `outputs/dashboard/` and `outputs/`. The file paths are saved inside the `.pbix`. If the project folder has moved, **Refresh** reports that a file cannot be found. To fix it, use **Transform data → Data source settings → Change source** and point each file to its copy in the moved folder.

**Design and checks**
- Every page carries a traceability tag (for example `RQ2 · Obj3 · R06–R08 · A13`) and an explanation of how to read it.
- Association language only; every estimate is shown with its 95% range (R14, checked in A14).
- Accessible: WCAG AA contrast, alt text on every visual, logical tab order, colour never the only signal, and full keyboard use (R15, checked in A15).
- Full build details, with every design decision and fix: [docs/dashboard.md](docs/dashboard.md).

## Evaluation

The dashboard was evaluated by the researcher (R16, UML A16 and D3); details are in [docs/evaluation.md](docs/evaluation.md).

- **Number check:** all 343 exported values and 30 chart values match the notebook. A 0.01 double-rounding error in three values was found and fixed.
- **Task scenarios:** 7 cognitive-walkthrough tasks; 6 completed easily and 1 with difficulty. The 3 minor issues were fixed and re-checked.
- **Nielsen's ten heuristics:** the highest remaining severity is 1 (cosmetic).
- **With participants:** an in-person evaluation with 3 informed non-specialists (think-aloud tasks and the System Usability Scale) is planned in [docs/user_evaluation_plan.md](docs/user_evaluation_plan.md). It was approved by the supervisor.

## Traceability

Every notebook section starts with a blue box naming what it answers, and every code cell starts with a tag such as `# [RQ2 · Obj3 · R06 · A7]`:

| Prefix | Meaning | Defined in |
|---|---|---|
| RQ, Obj, G | Research question, objective, research gap | [docs/research_design.md](docs/research_design.md) |
| R | Requirement | [docs/requirements.md](docs/requirements.md) |
| A, D | UML action, UML decision | [docs/uml.md](docs/uml.md) |

## Data sources

- Ofwat (2025c) *PR24CA06 – WW1 – FD: wastewater network plus dataset*: base expenditure, connected properties and sewer length.
- Ofwat (2026) *Historical performance trends for PR24 V6.0*: the three outcomes.

Full references are at the end of the notebook. Known limits: Severn Trent figures include Hafren Dyfrdwy (Wales); pollution is recorded by calendar year.

## AI assistance

Claude (Anthropic) was used for step-by-step guidance on code, repository setup and documentation; all analysis decisions, code execution and interpretation were reviewed and carried out by the author (see report Appendix A).
