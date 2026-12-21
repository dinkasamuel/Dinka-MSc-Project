# UML Activity Diagram

This diagram models the artefact as one process, from raw data to evaluation. Every action (A) and decision (D) delivers at least one requirement (R) from [requirements.md](requirements.md), and every requirement appears in the diagram. This answers supervisor feedback point 2c: *link each requirement to the UML diagram*.

![UML activity diagram](figures/uml_activity_diagram.png)

*Regenerate with:* `python tools/make_uml_diagram.py`

The class and sequence diagrams (supervisor request) are in [uml_class_sequence.md](uml_class_sequence.md).

## ID key

| Prefix | Means | Example | Defined in |
|---|---|---|---|
| **RQ** | Research question | RQ2 | [research_design.md](research_design.md) |
| **Obj** | Objective | Obj3 | [research_design.md](research_design.md) |
| **G** | Research gap | G2 | [research_design.md](research_design.md) |
| **R** | Requirement | R07 | [requirements.md](requirements.md) |
| **A** | UML action | A8 | this file |
| **D** | UML decision | D1 | this file |

## Symbol key

| Symbol | Meaning |
|---|---|
| Filled circle | Start |
| Ringed circle | End |
| Rounded box | Action: a step that is done |
| Diamond | Decision: a yes/no check |
| Thick bar | Fork / join: paths split to run side by side, then meet again |
| Arrow | Flow: the order of steps |
| Folded-corner box | Note |
| Swimlane | Stage of the work (Data, Analysis, Dashboard, Evaluation) |

## Actions and decisions

| Lane | ID | Action or decision | Delivers | Answers |
|---|---|---|---|---|
| Data | A1 | Load the raw Ofwat files and record each value's source | R01 | All |
| Data | A2 | Extract base expenditure, properties served and the three outcomes | R01, R02 | All |
| Data | A3 | Build the company-year table (9 × 8 = 72 rows) | R02 | All |
| Data | A4 | Define every column and run data-quality checks | R03 | All |
| Data | D1 | *Checks pass?* No → fix extraction (back to A2). Yes → continue | R03 | All |
| Data | A5 | Scale: base expenditure per property, outcomes as Ofwat rates | R04 | RQ1, RQ2 |
| Analysis | Fork | Two paths run side by side | — | — |
| Analysis | A6 | Describe trends by company and year | R05 | RQ1 |
| Analysis | A7 | Estimate the association for each outcome, allowing for company and year effects | R06 | RQ2 |
| Analysis | A8 | Compute uncertainty suitable for nine companies (CR3 and wild cluster bootstrap) | R07 | RQ2, RQ3 |
| Analysis | A9 | Compute the minimum detectable effect | R08 | RQ2 |
| Analysis | A10 | Sensitivity checks: per km of sewer, one company removed, one-year lag, two-year lag (pollution only) | R09 | RQ3 |
| Analysis | Join | Both paths meet | — | — |
| Analysis | A11 | Export dashboard-ready tables | R10 | RQ4 |
| Analysis | A12 | Re-run the notebook from raw data and compare outputs | R13 | All |
| Analysis | D2 | *Outputs identical?* No → fix code (back to A1). Yes → continue | R13 | All |
| Dashboard | A13 | Build the dashboard pages | R11 | RQ4 |
| Dashboard | A14 | Check wording (no causal claims) and that every estimate shows its uncertainty | R14 | RQ2–RQ4 |
| Dashboard | A15 | Accessibility checks (contrast, alt text, colour not the only signal) | R15 | RQ4 |
| Evaluation | A16 | Researcher-led evaluation: tasks, Nielsen heuristics, number check | R16 | RQ4 |
| Evaluation | D3 | *Issues found?* Yes → fix (back to A13). No → end | R16 | RQ4 |
| All lanes | Note | R12 traceability: every action is tagged `[RQ · Obj · R · A]` in the notebook and dashboard | R12 | All |

## Coverage check

| Requirement | UML element(s) |
|---|---|
| R01 | A1, A2 |
| R02 | A2, A3 |
| R03 | A4, D1 |
| R04 | A5 |
| R05 | A6 |
| R06 | A7 |
| R07 | A8 |
| R08 | A9 |
| R09 | A10 |
| R10 | A11 |
| R11 | A13 |
| R12 | Note (applies to all actions) |
| R13 | A12, D2 |
| R14 | A14 |
| R15 | A15 |
| R16 | A16, D3 |

All 16 requirements appear in the diagram, and every action delivers at least one requirement.

## Why the decision loops matter

The three decisions show the artefact checking itself and correcting errors: bad data (D1), a run that cannot be reproduced (D2), and usability problems in the dashboard (D3).
