# Wastewater Base Spending and Operational Outcomes

**MSc Data Science project, UWE Bristol.** This project examines whether annual wastewater network-plus **base expenditure** is associated with **internal sewer flooding, sewer collapses and pollution incidents** for England's nine water and sewerage companies, 2017-18 to 2024-25, and communicates the evidence through a reproducible notebook and dashboard.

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
data/raw/            Original Ofwat files (never edited; fingerprints in outputs/raw_file_register.csv)
docs/                Research design, requirements analysis and UML activity diagram
notebooks/           analysis.ipynb: the complete, tagged analysis (main artefact)
outputs/             Everything the notebook produces
  company_year_dataset.csv   The single 72-row dataset used by every step
  data_dictionary.csv        Meaning, unit, source and period of every column
  quality_checks.csv         Results of all automatic checks (C1-C10)
  rq1_*, rq2_*, rq3_*        Result tables for each research question
  figures/                   Charts
  dashboard/                 Plain-language tables for the Power BI dashboard
  reproducibility_manifest.csv  Output fingerprints used by the reproducibility check
tools/               make_uml_diagram.py: redraws the UML diagram
```

## How to run

1. Install Python 3.13 with the packages in [requirements.txt](requirements.txt) (all included in Anaconda).
2. Open `notebooks/analysis.ipynb` in JupyterLab.
3. Run **Kernel → Restart Kernel and Run All Cells**. The notebook reads only `data/raw/` and writes only to `outputs/`.
4. Run it a **second time**: check C10 confirms every output is reproduced byte for byte (UML decision D2).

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
