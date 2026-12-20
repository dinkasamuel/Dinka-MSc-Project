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
| 3 | RQ2: Is spending linked with outcomes? | RQ2 | RQ2 · Obj3 · R06–R08 · A13 | Difference per 10% more spending with 95% error bars and a zero line, one per outcome; result box in words, including what the data could detect | dash_results (RQ2 rows) |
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

*Status: done (9 December 2026)*

Every page gets the same header and navigation, so a reader always knows where they are and can move anywhere in one click (Nielsen #1, #3, #4; R12).

The canvas is Power BI's current default, **1920 × 1080** (16:9), so all sizes below are in that scale.

1. **Pages:** rename *Page 1* to `Home`, then add four pages (**+** at the bottom) named exactly: `RQ1 Trends`, `RQ2 Links`, `RQ3 Checks`, `Definitions`. These names become the button labels. (The last page is not labelled RQ4: the whole dashboard answers RQ4, and this page serves Obj1 and Obj6.)
2. **Header bar** (on `Home`): **Insert → Shapes → Rectangle**. **General → Properties:** height 84, width 1920, X 0, Y 0. The theme colours it teal `#00796B` automatically. Alt text: *Header bar*.
3. **Page title:** click an empty part of the page, then **Insert → Text box**. Type the title from the table below; Segoe UI Semibold 24, white. **General → Properties:** height 72, width 1400, X 24, Y 6 (a height of 60 showed a scroll bar). **General → Effects:** background off, visual border off. Alt text: *Page title*.
4. **Tag line:** a second text box. Type the tag from the table; Segoe UI 16 (15 is not in the size list), white. **Properties:** height 42, width 396, X 1500, Y 21. **Effects:** background on, `#004D40`; visual border off. Alt text: *Traceability tag: RQ, objective, requirement and UML step*. (The text colour had to be set to white again after the background was changed.)
5. **Navigation:** **Insert → Buttons → Navigator → Page navigator**. **Properties:** height 48, width 1140, X 24, Y 96. **Visual → Style**, per state:
   - **Default:** text Segoe UI 16, `#1F1F1F`; fill white; border on, `#00796B`, width 1.
   - **Selected:** text Segoe UI 16, white, **bold and underlined** (so the current page is not shown by colour alone, R15); fill `#004D40`; border `#004D40`, width 1.
   - **On hover:** fill `#E0F7FA`.
   - Alt text: *Page navigation*.
6. **Copy to every page:** on `Home`, click an empty spot → **Ctrl+A** → **Ctrl+C** → on each other page **Ctrl+V** (items keep their positions; each page's own button shows as selected). Then replace the title and tag text on each page (double-click → Ctrl+A → paste).
7. **Tab order** (every page): **View → Selection → Tab order**. The list shows generic names (*Text box*, *Shape*), so click each item to see which one it is. Order: 1 title, 2 tag, 3 Page navigator. The header bar (*Shape*) is decorative, so it is hidden from the tab order. Save.

| Page | Title text | Tag text |
|---|---|---|
| Home | Wastewater base spending and operational outcomes | RQ4 · Obj5 · R11 · A13 |
| RQ1 Trends | RQ1: How have spending and outcomes changed? | RQ1 · Obj2 · R05 · A13 |
| RQ2 Links | RQ2: Is spending linked with outcomes? | RQ2 · Obj3 · R06–R08 · A13 |
| RQ3 Checks | RQ3: Does the answer hold up? | RQ3 · Obj4 · R09 · A13 |
| Definitions | Definitions and data quality | Obj1 · Obj6 · R03 · R13 · A13 |

**Check:**
- Five pages, in the order above.
- Clicking each navigator button (Ctrl+click while editing) opens that page, and the current page's button is dark teal, bold and underlined.
- Header, title, tag and navigator sit in exactly the same place on every page (flick between pages: nothing should jump).
- Every shape, text box and the navigator has alt text.

**Result:** all checks passed. Navigation tested (Home → RQ1 Trends); RQ2 Links page checked by screenshot (white title, correct tag, selected button bold and underlined); tab order set on all five pages.

**Correction (15 December 2026):** a check of the saved file found that the navigator's alt text had not been saved on any page. It was added on all five pages during Step 4.

### Step 3: Home page content

*Status: done (11 December 2026)*

The Home page tells a first-time reader what the dashboard asks, what it found, how to read the charts and what the limits are (R11, R14; Nielsen #2, #6, #10). To keep to R10 (no numbers typed into Power BI), the key messages are written in words; the exact numbers appear on the RQ pages, drawn from the notebook's tables.

All items are text boxes on `Home`, below the navigation. Text is Segoe UI 16, `#1F1F1F`; headings Segoe UI Semibold 18, `#004D40`. White background and grey card border come from the theme.

| Piece | Item | Height | Width | X | Y | Alt text |
|---|---|---|---|---|---|---|
| 1 | Introduction | 120 | 1872 | 24 | 168 | Introduction: what this dashboard asks |
| 2 | Message card: trends | 300 | 450 | 24 | 312 | Key message 1: trends (RQ1) |
| 3 | Message card: links | 300 | 450 | 498 | 312 | Key message 2: no clear association (RQ2) |
| 4 | Message card: detectability | 300 | 450 | 972 | 312 | Key message 3: what the data could detect (RQ2) |
| 5 | Message card: checks | 300 | 450 | 1446 | 312 | Key message 4: the result holds up (RQ3) |
| 6 | How to read the charts | 400 | 924 | 24 | 636 | How to read the charts |
| 7 | Limits of this evidence | 400 | 924 | 972 | 636 | Limits of this evidence |

**Text for each piece**

1. **Introduction:** *This dashboard asks whether wastewater network-plus base spending is linked with three operational outcomes (internal sewer flooding, sewer collapses and pollution incidents) for England's nine water and sewerage companies, 2017-18 to 2024-25. Data: Ofwat. Every number comes from the reproducible analysis notebook.*
2. **How have spending and outcomes changed? (RQ1)** *Base spending per property rose at every company. Internal flooding and sewer collapses fell at most companies; pollution incidents rose at most.* → See RQ1 Trends
3. **Is spending linked with outcomes? (RQ2)** *After allowing for company differences and shared yearly conditions, there is no clear association between spending and any of the three outcomes.* → See RQ2 Links
4. **What could the data detect? (RQ2)** *Only large links could be reliably detected. Large links are ruled out; smaller ones can't be detected with nine companies.* → See RQ2 Links
5. **Does the answer hold up? (RQ3)** *Yes. The result is the same when spending is measured per km of sewer, when any one company is left out, and when spending is taken one or two years earlier.* → See RQ3 Checks
6. **How to read the charts:**
   - Lower is better for all three outcomes.
   - Spending is per property, in 2022-23 prices.
   - On the RQ2 and RQ3 pages, the dot is the estimate and the bar is its 95% range. If the bar crosses the zero line, there is no clear association.
7. **Limits of this evidence:**
   - These are associations, not causes.
   - Nine companies over eight years is a small sample, so only large links can be detected.
   - Severn Trent figures include Hafren Dyfrdwy (Wales).
   - Pollution incidents are recorded by calendar year; the other measures by financial year.

**How it was built**
- Set each box's size and position (**General → Properties**) before typing, because the text toolbar covers a new box.
- Cards 2–4 and the two bottom boxes were made by copying the previous box (click its **edge**, not the text, then Ctrl+C / Ctrl+V) and replacing the text; the copy keeps the formatting.
- Headings: Segoe UI Semibold 18, `#004D40`. Body: Segoe UI 16, `#1F1F1F`. The two bottom boxes use bullet lists.
- In **View → Selection → Layer order**, every item was renamed (Page title, Tag, Introduction, Card 1 trends, Card 2 links, Card 3 detect, Card 4 checks, How to read, Limits, Header bar) so the tab order can be read.
- **Tab order:** Page title, Tag, Page navigator, Introduction, Card 1–4, How to read, Limits. Header bar hidden.

**Result:** all seven boxes in place with their text fitting and alt text added; tab order follows reading order (top to bottom, left to right). Possible tidy-up for the evaluation: the two bottom boxes have spare space.

**Correction (15 December 2026):** the Introduction's alt text was also missing from the saved file. It was added during Step 4.

### Step 4: RQ1 Trends page

*Status: done (15 December 2026)*

Answers RQ1 (Obj2, R05): how base spending per property and the three outcomes changed for each company, 2017-18 to 2024-25. All values come from `Trends` (the notebook's `dash_trends.csv`).

Design choices:
- **One measure at a time.** The four measures have different units, so a single-select slicer makes the reader pick one; they are never plotted on the same axis.
- **One small panel per company** (small multiples, 3 × 3) instead of nine coloured lines, so colour is not needed to tell companies apart (R15) and each company's line is easy to follow.
- **Unit, direction and period shown as text** above the chart, read from the data for the chosen measure (Nielsen #6, recognition rather than recall).
- **Straight lines with a marker for each year.** Power BI's smooth curves suggested values between the years that are not in the data.
- **The vertical axis starts at 0**, so changes are not exaggerated.

| Item | Visual | Fields | Height | Width | X | Y | Alt text |
|---|---|---|---|---|---|---|---|
| Picker label | Text box, "Choose a measure", Segoe UI Semibold 16, `#004D40`, no background or border | — | 40 | 600 | 24 | 168 | Label for the measure picker |
| Measure picker | Slicer, tile style, single select, values size 16, slicer header off | `measure` | 64 | 1872 | 24 | 212 | Choose which measure to show |
| Measure details | Table, values and headers size 16 | `unit`, `better_direction`, `period` (shown as Unit, Better direction, Reporting period) | 172 | 1872 | 24 | 292 | Unit, better direction and reporting period of the chosen measure |
| Trend chart | Line chart, small multiples 3 × 3, linear lines, markers on | X: `reporting_year`; Y: `value` (shown as Value); small multiples: `company_label` | 588 | 1872 | 24 | 468 | Line chart: chosen measure by year, one panel per company |

**Changes from the plan**
- The slicer's own heading stayed tiny whatever its size setting, so it was switched off and replaced by a text box.
- The details use a table, because the multi-row card was not available.
- The chart title is *"Each panel is one company. Hover over a line to see exact values."* and the automatic subtitle is off.
- The chart's sort was set to `reporting_year`, ascending (**… → Sort axis**), because the saved default was to sort by value.
- **View → Lock objects** stops items being dragged by accident. Untick it to add or move items.

**Tab order:** Page title, Tag, Page navigator, Picker label, Measure picker, Measure details, Trend chart. Header bar hidden.

**Result:** checked in the saved `.pbix` file: positions, year order, tab order and starting view (opens on Home; RQ1 starts on base spending per property) are as above, and every item on all five pages has alt text. The picker was tested: the details row and all nine panels change with the chosen measure.

### Step 5: RQ2 Links page

*Status: done (17 December 2026)*

Answers RQ2 (Obj3, R06–R08): is base spending linked with each outcome, after allowing for company differences and shared yearly conditions? Chart values come from `Results`, filtered to the rows where `answers` is RQ2.

Design choices:
- **Three separate charts, one per outcome.** The outcomes have different units and very different ranges, so on one shared axis the flooding result would be too small to see.
- **Dot, 95% range and zero line on every chart**, so no estimate appears without its uncertainty (R14).
- **The estimate and both ends of the range are printed on the chart**, so nothing essential depends on hovering (R15).
- **The answer is written once, in words, in a result box** (R15).
- **Less text than planned.** Two tables (results, and what the data could detect) were dropped because they repeated the charts and made the page too wordy (Nielsen #8). What the data could detect is now stated in words in the result box; the exact values stay in the notebook and `dash_detectability.csv`.

| Item | Height | Width | X | Y | Vertical axis | Alt text |
|---|---|---|---|---|---|---|
| Explanation (text box) | 110 | 1872 | 24 | 168 | — | How to read the RQ2 charts |
| Internal sewer flooding | 400 | 608 | 24 | 296 | -1 to 1 | Estimate, 95% range and result in words |
| Sewer collapses | 400 | 608 | 656 | 296 | -2 to 2 | Same |
| Pollution incidents | 400 | 608 | 1288 | 296 | -8 to 8 | Same |
| Result box (text box) | 100 | 1872 | 24 | 712 | — | Result: no clear association for any outcome |

**How each chart was built**
- Line chart with one point. X: `outcome_name`; Y: `difference_per_10pct` (shown as Difference); marker size 12; X-axis off.
- Filters on the visual: `outcome_name` is the chart's outcome, and `answers` is RQ2. Without the second filter, Power BI adds the RQ3 checks to the main result.
- **Analytics → Error bars:** by field, upper bound `ci95_high`, lower bound `ci95_low`, relationship **Absolute**; bar width 4, `#00796B`; error labels on. **Constant line** at 0, dashed, `#4D4D4D`. Data labels on.
- The axis range only accepted whole numbers. Each axis runs the same distance above and below zero.

**Problem found and fixed:** clicking the dot on one chart filtered the other two and left them empty. **Format → Edit interactions → None** was set for all six combinations.

**Tab order:** Page title, Tag, Page navigator, Explanation, three charts left to right, Result box. Header bar hidden.

**Result:** checked in the saved `.pbix` file (filters, error bar fields, positions, interactions, tab order, alt text). The numbers shown match the notebook, rounded to two decimals:

| Outcome | Difference | 95% range |
|---|---|---|
| Internal sewer flooding | 0.06 | -0.29 to 0.41 |
| Sewer collapses | -0.22 | -1.57 to 1.14 |
| Pollution incidents | 0.84 | -4.97 to 6.66 |

*Corrected 20 December 2026: three values in the tables above were 0.01 out because of double rounding (export to 3 decimals, then display to 2). This was found by the A16 number check and fixed; see [evaluation.md](evaluation.md), issue N1.*

**Correction (20 December 2026):** to match the RQ3 page (Nielsen #4), the three charts were made 460 high, the result box moved to y 776, and the estimate labels given a white background so the bar no longer runs through the numbers.

**To test in the evaluation (A16):** reach and read every chart using only the keyboard. **To do:** shorten the Home page text.

### Step 6: RQ3 Checks page

*Status: done (20 December 2026)*

Answers RQ3 (Obj4, R09): does the RQ2 answer hold when spending is scaled differently, when the timing changes, and when any one company is left out? All values come from `Results`.

Design choices:
- **The three RQ2 charts were copied and reused**, with the checks along the bottom instead of one point. Each check sits beside the main result (R09), and a reader who understood RQ2 already knows how to read this page (Nielsen #4).
- **The points are not joined by a line** (line width 0), because the checks are separate analyses, not a trend.
- **The pollution exception is stated openly.** With spending taken one year earlier, the two uncertainty methods disagree for pollution, so the result box calls it a pattern to discuss, not a finding (notebook, A10; R14).
- **Less text than planned.** The leave-one-out table was dropped, and the result box was cut to two lines, because the charts already show the rest (Nielsen #8). The leave-one-out check is stated in words; its exact ranges stay in the notebook and `dash_results.csv`.

| Item | Height | Width | X | Y | Alt text |
|---|---|---|---|---|---|
| Explanation (text box) | 110 | 1872 | 24 | 168 | How to read the RQ3 charts |
| Internal sewer flooding | 460 | 608 | 24 | 296 | Main result and two checks; every range crosses zero |
| Sewer collapses | 460 | 608 | 656 | 296 | Same |
| Pollution incidents | 460 | 608 | 1288 | 296 | Main result and three checks; names the one-year-earlier pattern |
| Result box (text box) | 100 | 1872 | 24 | 776 | Result: the RQ2 answer holds under every check |

**How each chart was built:** copied from RQ2. X-axis changed from `outcome_name` to `check` (X-axis shown, size 12); the `answers` filter removed so the RQ3 rows appear; `outcome_name` filter kept; sorted by `check` ascending, so the main result comes first.

**Problems found and fixed:**
- The checks were first sorted by the size of the difference, so the main result sat in the middle. They are now sorted by name.
- Labels showed different numbers of decimal places. `difference_per_10pct`, `ci95_low` and `ci95_high` were set to 2 decimal places in the data model, which fixes every page at once.
- Estimate labels overlapped the bar and its end labels. The charts were made taller (460), and the labels were given a white background. Line charts only offer labels above or below the point.
- Clicking one chart filtered the others, as on RQ2. **Edit interactions → None** was set for all six combinations.

**Tab order:** Page title, Tag, Page navigator, Explanation, three charts left to right, Result box. Header bar hidden.

**Result:** checked in the saved `.pbix` file (filters, interactions, tab order, alt text, text formatting). Values match the notebook (A10):

| Check | Flooding | Collapses | Pollution |
|---|---|---|---|
| Main: spending per property, same year | 0.06 (-0.29 to 0.41) | -0.22 (-1.57 to 1.14) | 0.84 (-4.97 to 6.66) |
| Scaling: spending per km of sewer | 0.06 (-0.27 to 0.40) | -0.20 (-1.53 to 1.14) | 0.79 (-4.58 to 6.16) |
| Timing: spending one year earlier | -0.11 (-0.47 to 0.24) | -0.12 (-1.04 to 0.79) | -2.12 (-4.83 to 0.59) |
| Timing: spending two years earlier | — | — | -0.07 (-3.36 to 3.22) |

*Corrected 20 December 2026: three values in the tables above were 0.01 out because of double rounding (export to 3 decimals, then display to 2). This was found by the A16 number check and fixed; see [evaluation.md](evaluation.md), issue N1.*

**Done (20 December 2026):** the RQ2 chart labels were given the same white background, so both pages match.

### Step 7: Definitions page

*Status: done (20 December 2026)*

Supports transparency and reproducibility (Obj1, Obj6, R03, R13): what each measure means, where it comes from, and the proof that the data passed every quality check. No charts and no extra text; the table titles say what each table is (Nielsen #8, #10).

| Item | Height | Width | X | Y | Source | Alt text |
|---|---|---|---|---|---|---|
| Data dictionary (table) | 540 | 1872 | 24 | 168 | `DataDictionary` (18 rows) | The meaning, unit, source and period of every column in the analysis data |
| Data quality checks (table) | 332 | 1872 | 24 | 724 | `QualityChecks` (11 rows) | All 11 data checks passed, with what each one checked |

- Column headings renamed for readers (for example `column` → Name in the data, `detail` → What was checked). Text size 12 with text wrap; column widths dragged so all five dictionary columns fit with no horizontal scroll bar.
- **Problem found and fixed:** the checks sorted as text (C1, C10, C2…). An **Index** column (from 1) was added in Power Query and shown as **No.** with **Don't summarize**, and the table is sorted by it, so the checks follow the notebook's order. The index only records row position; it is not a new result (R10).

**Tab order:** Page title, Tag, Page navigator, Data dictionary, Data quality checks. Header bar hidden. The report opens on Home.

**Result:** checked in the saved `.pbix` file (columns, names, sort, positions, alt text, tab order, opening page).

### Step 8: Shorter Home page

*Status: done (20 December 2026)*

All five pages were built, and the Home page had become too wordy, with the same messages repeated (Nielsen #8). Changes:

- **"What could the data detect?" card removed.** It repeated the RQ2 card and the limits box. The three remaining cards (RQ1, RQ2, RQ3) are 608 × 170 at x 24, 656 and 1288, y 312, in line with the three charts on the RQ2 and RQ3 pages.
- **Card text shortened** to one sentence each. The RQ3 card's alt text was corrected from "Key message 4" to "Key message 3".
- **"How to read the charts" box removed.** The dot-and-bar explanation is already on the RQ2 and RQ3 pages, "lower is better" is in every chart subtitle, and the spending units are on the RQ1 page.
- **"Limits of this evidence" kept as the heading**, because it states the weaknesses openly (R14). It is now three bullets (associations not causes; small sample; data notes) at 1872 × 150, x 24, y 506. A double full stop was fixed.
- The introduction was kept unchanged.

**Tab order:** Page title, Tag, Page navigator, Introduction, RQ1, RQ2 and RQ3 cards, Limits box. The report opens on Home.

**Result:** checked in the saved `.pbix` file (text, sizes, alt text, tab order, opening page).

## A14: Wording and uncertainty check (R14)

*Status: done (20 December 2026). 5 issues found, fixed and re-checked.*

**Rule (R14):** association language only, with no causal claims, and no estimate without its 95% range.

**Method:** every piece of text was extracted from the saved `.pbix` file: text boxes, chart titles and subtitles, table headings and alt text, 46 items across the five pages. The text was searched for causal words (cause, effect, impact, drive, lead to, result in, because, due to, improve, reduce, increase, prevent, influence, determine, explain, change). Then every sentence and estimate was read against the notebook's conclusions (A6–A10).

**What passed**
- No causal wording. "Causes" appears only in "associations, not causes", which is on Home, RQ2 and RQ3. "Changed" appears only in the RQ1 question, which describes trends over time and not spending.
- Every estimate on the RQ2 and RQ3 charts is shown with its 95% range: dot, bar, and both ends labelled.
- RQ1 shows observed values, not estimates, so it needs no ranges.
- The wording matches the notebook: "no clear association", "a pattern to discuss, not a finding", and "only large links can be detected".

**Issues found**

| # | Page and item | Wording | Problem | Fix |
|---|---|---|---|---|
| 1 | RQ3 result box and pollution chart alt text | "(−2.12)" | An estimate without its 95% range (R14) | Add "95% range −4.83 to 0.59" |
| 2 | RQ3 result box | "No check shows a clear association, even when any one company is left out" | Overstated. The leave-one-out check gives a spread of estimates, not a test with its own range | "…and leaving out any one company keeps every estimate small" (notebook wording) |
| 3 | RQ2 and RQ3 chart subtitles (6) | "Change in incidents…" | "Change" can read as spending changing the outcome; the explanation box and axis say "difference" | "Difference in incidents…" |
| 4 | Home, RQ3 card | "The result is the same under every check" | Overstated. The estimates do differ, especially pollution one year earlier | "No check changes the answer." |
| 5 | Definitions, both tables | Title shows "Data dictionary table" and "Data quality checks table" | Not wording, but found here. Renaming items in the Selection pane replaced the visible titles | Restore the original titles |

**Re-check after the fixes:** the text was extracted from the saved file again. All five fixes are in place. No "Change in" remains; all six subtitles read "Difference in…"; −2.12 appears twice, both times with its 95% range; and the table titles are restored. During the fixes, the RQ3 subtitles were first typed into the title box. The re-check caught this, and it was corrected.

**Lesson for the evaluation (A16):** in Power BI, renaming a table or chart in the Selection pane changes its visible title. The fix was to give those items their full title text.

## A15: Accessibility check (R15)

*Status: done (20 December 2026). 2 issues found, fixed and re-checked; keyboard test passed.*

**Rule (R15):** readable contrast, alt text on every visual, and colour never the only signal. Guided by WCAG 2.2 AA: text contrast at least 4.5:1, or 3:1 for large text and chart marks (1.4.3, 1.4.11); text alternatives (1.1.1); use of colour (1.4.1); logical focus order (2.4.3); keyboard access (2.1.1).

**Method:** every visual on the five pages was read from the saved `.pbix` file: its colours, font sizes, alt text and tab order. Contrast was calculated with the WCAG formula. Keyboard use was tested by hand in Power BI Desktop.

**Results from the file**

| Check | Result | Evidence |
|---|---|---|
| Contrast, text | Pass | Lowest text pair is white on the teal header bar, 5.32:1, used only for the 24 pt page title. Body text `#1F1F1F` and black are 14.8:1 or more on the page; headings `#004D40` are 8.83:1 on the page and 9.83:1 on white. The tag (white on `#004D40`) is 9.83:1 |
| Contrast, chart marks | Pass | Dots and bars `#00796B` on white are 5.32:1; the dashed zero line `#4D4D4D` is 8.45:1 (needs 3:1) |
| Alt text | Pass | All 36 visible items have alt text; the 5 hidden header bars are skipped by screen readers |
| Tab order | Pass | Every page runs title, tag, navigator, explanation, then content top to bottom and left to right; header bars hidden |
| Colour not the only signal | Pass | Chart meaning comes from position, the zero line and printed numbers, not colour. "Lower is better" is written in every subtitle. The current page in the navigator is shown by a darker fill **and** bold underlined text. Quality checks say "True" in words |
| Text size | **Issue** | On the six RQ2 and RQ3 charts, the estimate labels, range labels and vertical-axis numbers were left at Power BI's default size, about 9 pt. These are the page's key numbers. All other text is 12 pt or more |
| Layout | **Issue (minor)** | The quality checks table (y 705) overlaps the bottom of the data dictionary (ends at y 708) |

**Fixes and re-check**
- **Text size:** the estimate labels and vertical-axis numbers on all six RQ2 and RQ3 charts were set to 12 pt and re-checked in the file. The range labels were already 12 pt, which is Power BI's default; this was confirmed on screen, since Power BI does not store default values in the file.
- **Layout:** the quality checks table was moved to y 724, so it no longer overlaps the dictionary (re-checked in the file).

**Keyboard test (by hand in Power BI Desktop, 20 December 2026)**

| Step | Keys | Result |
|---|---|---|
| Move into the report page | Ctrl+F6 | Pass. A visible focus outline appears |
| Move through the Home page | Tab | Pass. Title, tag, page buttons, introduction, RQ1, RQ2 and RQ3 cards, Limits box, in reading order; the outline is clearly visible each time |
| Change page with the navigator | Ctrl+→, arrow keys, Ctrl+Enter | Pass. RQ2 Links opened. Enter alone does not work in Desktop; Ctrl+Enter is Desktop's edit-mode equivalent of Ctrl+click |
| Read a chart without seeing it | Tab to the chart, Alt+Shift+F11, Esc | Pass. The chart's numbers open as a table, which is how screen-reader users read charts |

**Limitation:** the test was done in Power BI Desktop by the researcher, without a screen reader or users with disabilities. The A16 evaluation includes a keyboard-only task.
