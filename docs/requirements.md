# Requirements Analysis

This file records the artefact's requirements, how they were assembled, their purpose, how they depend on each other, and which part of the UML activity diagram ([uml.md](uml.md)) delivers each one. IDs (RQ, Obj, G) refer to [research_design.md](research_design.md).

## 1. How the requirements were assembled

Each requirement was derived from at least one source:

- **Objective** (Obj1–Obj6): the main source; every objective produces at least one requirement.
- **Research gap** (G1–G3): requirements that make the artefact fill a gap.
- **Data fact**: what the Ofwat data does or does not allow.
- **Supervisor feedback** (3 October 2026): for example, traceability.

Each requirement records its ID, purpose, source, the research question it answers, its priority (MoSCoW: Must / Should / Could), the requirements it depends on, an acceptance test, and its UML link.

Requirements are either **functional** (what the artefact does) or **non-functional** (how well it does it).

## 2. Functional requirements

| ID | Requirement | Purpose | Source | Answers | Priority | Depends on | Test | UML link |
|---|---|---|---|---|---|---|---|---|
| R01 | Load the raw Ofwat files without changing them, and record the file, sheet and table each value comes from | Every number can be traced to its source | Obj1, data | All | Must | — | Raw files unchanged; every variable has a recorded source | A1, A2 |
| R02 | Build one company-year table: 9 companies × 2017/18–2024/25 (72 rows) with base expenditure, properties served, internal sewer flooding, sewer collapses and pollution incidents | One consistent dataset for all analysis | Obj1 | All | Must | R01 | 72 rows, one per company-year, no missing values | A2, A3 |
| R03 | Define every column (meaning, unit, source, reporting period) and run automatic data-quality checks | Prevent silent data errors | Obj1, Obj6 | All | Must | R02 | All checks pass; no undefined column | A4, D1 |
| R04 | Put companies on a fair footing: base expenditure per property, outcomes as Ofwat rates | Larger companies naturally spend more | Obj2, data | RQ1, RQ2 | Must | R02 | Every company-year has a scaled value | A5 |
| R05 | Show how base expenditure and outcomes changed by company and year (tables and charts) | Describe what happened | Obj2, G1 | RQ1 | Must | R04 | One chart per measure; values match the table | A6 |
| R06 | Estimate the expenditure–outcome association for each outcome, allowing for persistent company differences and shared annual conditions | Test the association fairly | Obj3, G1 | RQ2 | Must | R04 | One estimate per outcome | A7 |
| R07 | Report uncertainty suitable for nine companies (CR3 small-sample correction and wild cluster bootstrap) | Avoid overconfident results | G2 | RQ2, RQ3 | Must | R06 | Every estimate has both intervals | A8 |
| R08 | Calculate the minimum detectable effect (smallest association the data could reliably detect) for each outcome | Interpret a "no clear association" result correctly | G2 | RQ2 | Must | R07 | One minimum detectable effect per outcome | A9 |
| R09 | Re-estimate the association under alternative conditions: base expenditure per km of sewer, one company removed at a time, expenditure lagged one year, and (pollution only) expenditure lagged two years | Check the answer holds up | Obj4, G2 | RQ3 | Must | R06, R07 | Every variation is reported beside the main result | A10 |
| R10 | Export dashboard-ready tables from the notebook | The dashboard uses exactly the notebook's numbers | Obj5 | RQ4 | Must | R05, R08, R09 | Dashboard values match the notebook exactly | A11 |
| R11 | Build a Power BI dashboard showing trends, associations with uncertainty, sensitivity checks, definitions and data quality | Communicate findings to non-specialists | Obj5, G3 | RQ4 | Must | R10 | Every page answers a named research question | A13 |

## 3. Non-functional requirements

| ID | Requirement | Purpose | Source | Answers | Priority | Depends on | Test | UML link |
|---|---|---|---|---|---|---|---|---|
| R12 | Tag every notebook section and dashboard page with its RQ / Obj / R, using highlighted cells and code comments | Show exactly where each question is answered | Supervisor feedback (point 1) | All | Must | R01–R11 | Every RQ and Obj is found at least once | Note (all actions) |
| R13 | The notebook runs top to bottom from the raw data, and re-running gives identical results | Anyone can reproduce the work | Obj6 | All | Must | R01 | Two runs produce identical outputs | A12, D2 |
| R14 | Use association language only (no causal claims), and show uncertainty beside every estimate | Do not overstate the findings | G3, Obj5 | RQ2–RQ4 | Must | R07, R11 | No causal wording; no estimate without an interval | A14 |
| R15 | Make the dashboard accessible: readable contrast, alt text, colour not the only signal | Usable by everyone | Obj5, Obj6 | RQ4 | Should | R11 | Contrast check passes; every visual has alt text | A15 |
| R16 | Evaluation of the dashboard: (a) researcher-led: 6–8 task scenarios (cognitive walkthrough), Nielsen's ten heuristics with severity ratings, and a dashboard-versus-notebook number check; (b) a small evaluation with 3 participants (think-aloud tasks and the System Usability Scale), approved by the supervisor; fix issues and re-check | Show how effectively it communicates, and test the researcher's own judgement against real users | Obj6 | RQ4 | Must (a); Should (b) | R11, R14, R15 | Every task and heuristic recorded with result, issue, fix and re-check; for (b), each participant's task results and SUS score | A16, D3 |
## 4. Requirement dependencies

An arrow **A → B** means *A must be done before B*. R07 is a key link: R08, R09 and R14 all depend on it. R12 (traceability) is cross-cutting: it applies to every requirement from R01 to R11.

```mermaid
flowchart TD
    subgraph DATA["Data"]
        R01["R01 Load raw files"]
        R02["R02 Company-year table"]
        R03["R03 Definitions and checks"]
        R04["R04 Fair scaling"]
        R13["R13 Reproducible run"]
    end
    subgraph ANALYSIS["Analysis"]
        R05["R05 Trends (RQ1)"]
        R06["R06 Association (RQ2)"]
        R07["R07 Honest uncertainty"]
        R08["R08 Minimum detectable effect"]
        R09["R09 Sensitivity checks (RQ3)"]
    end
    subgraph DASHBOARD["Dashboard"]
        R10["R10 Export tables"]
        R11["R11 Power BI dashboard"]
        R14["R14 No causal wording"]
        R15["R15 Accessible"]
    end
    subgraph EVALUATION["Evaluation"]
        R16["R16 Evaluation: researcher-led + 3 users (RQ4)"]
    end
    R12["R12 Traceability tags<br/>(cross-cutting: applies to R01–R11)"]

    R01 --> R02
    R01 --> R13
    R02 --> R03
    R02 --> R04
    R04 --> R05
    R04 --> R06
    R06 --> R07
    R06 --> R09
    R07 --> R08
    R07 --> R09
    R07 --> R14
    R05 --> R10
    R08 --> R10
    R09 --> R10
    R10 --> R11
    R11 --> R14
    R11 --> R15
    R11 --> R16
    R14 --> R16
    R15 --> R16
    R12 -.-> DATA
    R12 -.-> ANALYSIS
    R12 -.-> DASHBOARD
```

## 5. Notes

- **R09, per km of sewer:** confirmed on 3 December 2026. The Ofwat cost file (`PR24CA06-WW1-FD.xlsx`, column `sewerlength`) gives sewer length for every company and year.
- **R09, two-year lag for pollution (added 3 December 2026):** pollution is reported by calendar year under financial-year labels (for example, 2024-25 = January to December 2024). This overlaps the same-labelled financial year by nine months and the previous financial year by three months. Spending two years earlier is the only financial year that ends wholly before the pollution year, so this check gives a clean "spending came first" comparison for pollution. It is reported as a sensitivity check, not a headline result.
- **R16 (evaluation), updated 20 December 2026:** the dashboard was first evaluated by the researcher only (part a, done; see [evaluation.md](evaluation.md)). Self-evaluation bias is a limitation of part a, so part (b) adds 3 participants to test it; see [user_evaluation_plan.md](user_evaluation_plan.md). The supervisor approved part (b) on 8 December 2026 and confirmed that no further ethics form is needed: it is covered by the ethics form the supervisor signed at the start of the project. Part (b) is a "Should": if it cannot be run in time, part (a) still meets R16, and the self-evaluation bias is reported as a limitation.

## References

Nielsen, J. (1994) Enhancing the explanatory power of usability heuristics. In: *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '94)*. New York: ACM, pp. 152–158.

Nielsen, J. and Landauer, T.K. (1993) A mathematical model of the finding of usability problems. In: *Proceedings of the INTERACT '93 and CHI '93 Conference on Human Factors in Computing Systems*. New York: ACM, pp. 206–213.
