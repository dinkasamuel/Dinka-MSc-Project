# UML Class and Sequence Diagrams

These diagrams were requested by the supervisor before submission. They add to the [activity diagram](uml.md), which shows the *order of the work*:

- the **class diagram** splits the artefact into its components and shows how they relate;
- the **sequence diagrams** (three, one per scenario) show how those components (the Python code, the data pipeline, the data stores and the dashboard) send work and data to each other.

All use the same IDs as the rest of the project: A1–A16 and D1–D3 from [uml.md](uml.md), R01–R16 from [requirements.md](requirements.md).

*Regenerate them with:* `python tools/make_class_sequence_diagrams.py`

## Class diagram

![UML class diagram](figures/uml_class_diagram.png)

### Two modelling choices

1. **Each class is a component, not a Python class.** The class diagram is drawn from a specification perspective (Fowler, 2004; Visual Paradigm, n.d.): each class represents a component of the artefact, such as a section of the notebook, a data store or part of the dashboard, rather than a Python class in the code, because the notebook is written as a sequence of cells, not object-oriented code. Its attributes are the tables it holds and its operations are what it does, written as `name(parameter: type): return type` (Visual Paradigm, n.d.); an operation with no return type returns nothing (it writes files or stops the notebook). `fingerprint`, `check`, `fit_model`, `cluster_t`, `estimate_with_uncertainty` and `yes_no` are real Python functions in the notebook, and their types match the code. The other operations are notebook cells, named after their UML step.
2. **The data store is a set of files, not a database server.** The raw Ofwat files (`data/raw/`) and the CSV outputs (`outputs/`) do the job of a database. The notebook writes to them and Power BI reads from them. Power BI keeps its own copy of the five tables in its data model, which is refreshed from the CSV files.

### Components

| Component | Group | What it is | UML steps | Requirements |
|---|---|---|---|---|
| RawDataStore | Data store | The 8 original Ofwat files, never edited | A1, A2, A12 | R01 |
| AnalysisNotebook | Python code | `analysis.ipynb` as a whole: paths, fixed seed, the check log | all | R13 |
| DataPipeline | Python code | Section 1: fingerprint, extract, build the 72-row table, scale | A1–A3, A5 | R01, R02, R04 |
| QualityChecker | Python code | Data dictionary and checks C1–C10; stops the notebook if a check fails | A4, D1 | R03 |
| StatisticalAnalysis | Python code | Section 2: trends, fixed-effects models, CR3 and wild bootstrap, minimum detectable effect, sensitivity checks | A6–A10 | R05–R09 |
| DashboardExporter | Python code | Writes the three plain-language dashboard tables | A11 | R10, R14 |
| ReproducibilityChecker | Python code | Compares raw-file and output fingerprints with the previous run | A12, D2 | R13 |
| OutputStore | Data store | Every CSV and figure the notebook writes to `outputs/` | A3–A12 | R02, R10, R13 |
| PowerBIDataModel | Power BI | The five tables loaded by Power Query: Trends, Results, Detectability, DataDictionary, QualityChecks | A13 | R10 |
| Dashboard | Power BI | The report file, its theme and its five pages | A13 | R11 |
| ReportPage (abstract) | Power BI | What every page has: title, traceability tag, navigator, alt text | A13–A15 | R12, R14, R15 |
| HomePage … DefinitionsPage | Power BI | The five pages, each a kind of ReportPage | A13 | R05–R09, R03, R13 |

### Relationships

| Relationship | Type | Meaning |
|---|---|---|
| AnalysisNotebook ◆— 5 sections | Composition | The sections only exist as part of the notebook |
| DataPipeline ⇢ RawDataStore | Dependency «reads» | Extraction reads the Excel files |
| ReproducibilityChecker ⇢ RawDataStore | Dependency | Re-fingerprints the raw files (check C9) |
| DataPipeline ⇢ QualityChecker | Dependency «calls check()» | Checks C1–C8 run on the table it builds |
| Every section ⇢ OutputStore | Dependency «writes» | Every result is saved as CSV |
| PowerBIDataModel ⇢ OutputStore | Dependency «imports» | Reads 5 CSV files and never recalculates them (R10) |
| Dashboard ◆— PowerBIDataModel, 5 ReportPages | Composition | Both are stored inside the `.pbix` file |
| ReportPage ⇢ PowerBIDataModel | Dependency «queries» | Each visual filters the stored rows |
| 5 pages —▷ ReportPage | Generalisation | Each page is a kind of ReportPage |

## Sequence diagrams

The interaction is split into three small diagrams, one per scenario, because one diagram for the whole process becomes too complex to read (Ambler, 2004; Ambler, n.d.). Each follows UML 2 notation (Object Management Group, 2017):

- each diagram sits in an **`sd` frame** named after its scenario, with a header note giving its ID (SD1–SD3), the UML steps and the requirements it covers;
- **guard conditions** are in [square brackets]; step and requirement IDs are in (round brackets), so the two cannot be confused;
- a **`break`** fragment shows a failure that stops the notebook: the rest of the diagram is then skipped;
- **calls** are solid arrows with filled heads, **replies** are dashed arrows with open heads, and replies are shown only when they carry useful data;
- **data stores** are drawn as cylinders and placed on the right (Ambler, 2004).

### SD1: Run the analysis

![UML sequence diagram SD1](figures/uml_sequence_1_run_analysis.png)

The researcher runs the whole notebook (A1–A12, R01–R10, R13).

- The DataPipeline fingerprints and reads the raw files, builds the 72-row table and asks the QualityChecker to check it.
- **break (D1):** if a check fails, `check()` raises an error and the notebook stops, so the extraction is fixed (back to A2).
- StatisticalAnalysis then runs. **par:** the RQ1 trends and the RQ2/RQ3 models are independent (the fork in the activity diagram). **loop:** the model, its uncertainty and the minimum detectable effect are repeated for each of the three outcomes.
- The DashboardExporter writes the three dashboard tables.
- The ReproducibilityChecker re-fingerprints the raw files (C9). **alt:** on a first run it saves the output fingerprints and asks for a second run; on a second run it compares them (C10). **break (D2):** if C9 or C10 fails, the notebook stops and the code is fixed (back to A1).

### SD2: Refresh the dashboard

![UML sequence diagram SD2](figures/uml_sequence_2_refresh_dashboard.png)

After SD1, the researcher clicks **Home → Refresh** (A13, R10, R11). **loop:** Power Query reads each of the five CSV files and replaces the stored table. Power BI never recalculates the values (R10).

### SD3: Read the dashboard

![UML sequence diagram SD3](figures/uml_sequence_3_read_dashboard.png)

An informed non-specialist uses one page (RQ4, A13–A16, R10, R11, R14, R15). **loop:** each visual on the page filters the stored rows and is shown with its 95% range, a plain-language message and alt text. **opt:** on a page with a picker (RQ1 Trends or RQ3 Checks), choosing a measure or outcome filters the rows again and updates the chart.

## How the three UML diagrams fit together

| Diagram | Question it answers |
|---|---|
| Activity ([uml.md](uml.md)) | In what order is the work done, and where does it loop back? |
| Class (this page) | What are the parts of the artefact, and how are they connected? |
| Sequence SD1–SD3 (this page) | When the artefact runs, which part calls which, and what data passes between them? |

## References

Ambler, S.W. (2004) *The object primer: agile model-driven development with UML 2.0*. 3rd ed. Cambridge: Cambridge University Press.

Ambler, S.W. (n.d.) *UML sequence diagrams: an agile introduction* [online]. Agile Modeling. Available from: https://agilemodeling.com/artifacts/sequencediagram.htm [Accessed 21 December 2026].

Fowler, M. (2004) *UML distilled: a brief guide to the standard object modeling language*. 3rd ed. Boston, MA: Addison-Wesley.

Object Management Group (2017) *OMG Unified Modeling Language (OMG UML), version 2.5.1* [online]. Available from: https://www.omg.org/spec/UML/2.5.1 [Accessed 21 December 2026].

Visual Paradigm (n.d.) *UML class diagram tutorial* [online]. Available from: https://www.visual-paradigm.com/guide/uml-unified-modeling-language/uml-class-diagram-tutorial/ [Accessed 20 December 2026].
