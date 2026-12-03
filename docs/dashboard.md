# Power BI Dashboard: Build Plan and Log

This file covers the **Dashboard lane** of the UML activity diagram ([uml.md](uml.md)): **A13** build the pages (R11), **A14** wording and uncertainty check (R14), **A15** accessibility check (R15). It answers **RQ4** and delivers **Obj5**. The evaluation (A16, D3, R16) is recorded separately.

The dashboard is built step by step in Power BI Desktop. Each step is logged below once done.

## Rules every page follows

| Rule | Source |
|---|---|
| Use only the tables the notebook exported. No numbers are typed in or recalculated in Power BI | R10 |
| Each page title names the research question it answers, and a tag line shows `RQ · Obj · R · A` | R11, R12 |
| Association language only: "linked with", "associated with", "no clear association". Never "causes", "drives", "leads to" or "impact of" | R14 |
| Every estimate is shown with its 95% range (error bar or range columns) | R14 |
| Text contrast at least 4.5:1, chart colours at least 3:1 (theme file below) | R15 |
| Colour is never the only signal: lines are labelled, Yes/No is written as text | R15 |
| Every visual has alt text | R15 |

## Files

| File | Purpose |
|---|---|
| `dashboard/wastewater_dashboard.pbix` | The Power BI file (created in Step 1) |
| `dashboard/theme.json` | Accessible theme (v2). See "Theme and colours" below |
| `outputs/dashboard/dash_trends.csv` | 288 rows: 9 companies × 8 years × 4 measures (RQ1) |
| `outputs/dashboard/dash_results.csv` | 10 rows: main estimates and sensitivity checks with 95% ranges (RQ2, RQ3) |
| `outputs/dashboard/dash_detectability.csv` | 3 rows: minimum detectable effect per outcome (RQ2) |
| `outputs/data_dictionary.csv` | Column definitions (Obj1, R03) |
| `outputs/quality_checks.csv` | Results of checks C1–C10 (Obj6, R03, R13) |

## Theme and colours

The base colours (page background, main teal, dark-teal titles) came from a palette generated with the BairesDev AI Colors tool (prompt: *"water utility dashboard, deep blues and teal, high contrast on white, colourblind safe"*). The generated palette was then checked against R15 and adjusted: its white text and light tints failed contrast, and a single teal family could not separate several series. The extra series colours were chosen by searching for the colours that stay furthest apart under simulated protan, deutan and tritan colour vision (Machado et al., 2009).

| Role | Colour | Contrast on white | Contrast on page `#E0F7FA` |
|---|---|---|---|
| Series 1 / "good" | `#00796B` teal | 5.32 | 4.78 |
| Series 2 / "bad" | `#BB5500` burnt orange | 4.76 | 4.27 |
| Series 3 | `#770099` purple | 9.36 | 8.40 |
| Series 4 | `#000000` black | 21.00 | 18.85 |
| Titles and headers | `#004D40` dark teal | 9.83 | 8.83 |
| Body text | `#1F1F1F` | 16.48 | 14.80 |
| Secondary text | `#4D4D4D` | 8.45 | 7.59 |
| Button outline | `#00796B` | — | 4.78 (WCAG 1.4.11 needs 3:1) |
| Card border (decorative) | `#AEC4C7` | — | not required |
| White text on teal fills | `#FFFFFF` | 5.32 on teal | — |

Requirement: chart colours at least 3:1, text at least 4.5:1 (R15). Smallest colour difference between any two series under simulated colour blindness: ΔE 43.7 (above 20 is clearly distinct).

Rules carried into the build (from the heuristic pre-check):
- Good/bad results are always also written as words ("Improved", "Worse", "No clear association"), never colour alone (R15; Nielsen #1).
- The current page's navigation button is shown by an underline or bold text as well as its fill (R15; Nielsen #1). This is set per button in Power BI, not in the theme.
- One colour keeps one meaning across all pages (Nielsen #4).

## Page plan

| Page | Title | Answers | Tag | Main visuals | Source table |
|---|---|---|---|---|---|
| 1 | Home: what this dashboard shows | RQ4 | RQ4 · Obj5 · R11 · A13 | Question, four key messages, how to read the charts, buttons to each page | — |
| 2 | RQ1: How have spending and outcomes changed? | RQ1 | RQ1 · Obj2 · R05 · A13 | Measure slicer; line chart with small multiples (one panel per company); unit and "lower is better" shown as text | dash_trends |
| 3 | RQ2: Is spending linked with outcomes? | RQ2 | RQ2 · Obj3 · R06–R08 · A13 | Difference per 10% more spending with 95% error bars and a zero line, one per outcome; detectability table | dash_results (RQ2 rows), dash_detectability |
| 4 | RQ3: Does the answer hold up? | RQ3 | RQ3 · Obj4 · R09 · A13 | Same error-bar chart for every check, outcome slicer; leave-one-out range table | dash_results |
| 5 | Definitions and data quality | Obj1, Obj6 | Obj1 · Obj6 · R03 · R13 · A13 | Data dictionary table; quality checks table (Passed written as text) | data_dictionary, quality_checks |

## Build log

### Step 1: Create the file, apply the theme, load the data

*Status: done (3 December 2026)*

1. Open Power BI Desktop → **Blank report**. **File → Save as** `dashboard/wastewater_dashboard.pbix`.
2. **Design → Import theme** → choose `dashboard/theme.json`. (In current Power BI Desktop, themes are on the Design tab, not View.) The page background turns light teal.
3. **Home → Get data → Text/CSV** → load `outputs/dashboard/dash_trends.csv`. In the preview click **Transform Data** (not Load).
4. In Power Query, check the column types: `value`, `year_start` = whole/decimal number; everything else = Text. Rename the query to `Trends`.
5. For the other four files use **Home → New Source → Text/CSV** inside Power Query, naming the queries `Results`, `Detectability`, `DataDictionary`, `QualityChecks`.
   - `DataDictionary` first loaded with 19 rows because the header row was read as data. Fixed with **Home → Use First Row as Headers** (now 18 rows).
   - In `Results`, the number columns (`difference_per_10pct`, `ci95_low`, `ci95_high`, `p_wild_bootstrap`, `leave_one_out_min`, `leave_one_out_max`) must be **Decimal number**. Blank leave-one-out cells should show as `null`, not as errors.
   - In `QualityChecks`, set `passed` to **Text** so it reads True/False as words.
6. **Close & Apply**, then save.

**Check:** in Table view, `Trends` has 288 rows, `Results` 10, `Detectability` 3, `DataDictionary` 18, `QualityChecks` 11.

**Result:** all five row and column counts matched. Every column type was checked in Power Query, and the estimates, 95% ranges, p-values, leave-one-out ranges and detectability values were compared by eye with the notebook outputs: all identical (first evidence for the R10 number check). Blank leave-one-out cells load as `null`.

### Step 2: Page skeleton (five pages, shared header and navigation)

*Status: to do. Needs Step 1.*

Every page gets the same header and navigation, so a reader always knows where they are and can move anywhere in one click (Nielsen #1, #3, #4; R12).

1. **Canvas:** select an empty spot on the page → **Format page → Canvas settings** → Type **16:9** (1280 × 720).
2. **Pages:** rename *Page 1* to `Home`, then add four pages (**+** at the bottom) named exactly: `RQ1 Trends`, `RQ2 Links`, `RQ3 Checks`, `Definitions`. These names become the button labels.
3. **Header bar** (on `Home`): **Insert → Shapes → Rectangle**. Format: position X 0, Y 0, width 1280, height 56; fill `#00796B`, transparency 0 %; border off. Alt text: *Header bar*.
4. **Page title:** **Insert → Text box** on top of the bar (X 16, Y 8, width 900, height 40). Type the page title from the table below, Segoe UI Semibold 16, white `#FFFFFF`. Turn the text box background off.
5. **Tag line:** another text box at the right of the bar (X 1000, Y 14, width 264, height 28). Type the tag from the table, Segoe UI 10, white text, background on, colour `#004D40`. Alt text: *Traceability tag: RQ, objective, requirement and UML step*.
6. **Navigation:** **Insert → Buttons → Navigator → Page navigator**. Position X 16, Y 64, width 760, height 32. Format → **Style**:
   - **State: Default:** fill white `#FFFFFF`; text `#1F1F1F`, Segoe UI 11; border on, `#00796B`, width 1.
   - **State: Selected:** fill `#004D40`; text white, **bold and underlined** (so the current page is not shown by colour alone, R15).
   - **State: On hover:** fill `#E0F7FA`.
   - Alt text: *Page navigation*.
7. **Copy to every page:** select the bar, both text boxes and the navigator (Ctrl+click) → Ctrl+C → go to each other page → Ctrl+V (they keep their positions). Then edit the title and tag text on each page.
8. **Tab order:** **View → Selection** → *Tab order* tab. Put the order as: title, tag, navigator, then the page's content (added in later steps). Save.

| Page | Title text | Tag text |
|---|---|---|
| Home | Wastewater base spending and operational outcomes | RQ4 · Obj5 · R11 · A13 |
| RQ1 Trends | RQ1: How have spending and outcomes changed? | RQ1 · Obj2 · R05 · A13 |
| RQ2 Links | RQ2: Is spending linked with outcomes? | RQ2 · Obj3 · R06–R08 · A13 |
| RQ3 Checks | RQ3: Does the answer hold up? | RQ3 · Obj4 · R09 · A13 |
| Definitions | Definitions and data quality | Obj1 · Obj6 · R03 · R13 · A13 |

**Check:**
- Five pages, in the order above.
- Clicking each navigator button opens that page, and the current page's button is dark teal, bold and underlined.
- Header, title, tag and navigator sit in exactly the same place on every page (flick between pages: nothing should jump).
- Every shape, text box and the navigator has alt text.
