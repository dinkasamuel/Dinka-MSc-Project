"""Draw the UML class diagram and UML sequence diagram for the artefact.

Run from the project folder:
    python tools/make_class_sequence_diagrams.py

Writes docs/figures/uml_class_diagram.png/.svg and
docs/figures/uml_sequence_1_run_analysis, uml_sequence_2_refresh_dashboard
and uml_sequence_3_read_dashboard (.png and .svg).
Step IDs (A1-A16, D1-D3) match docs/uml.md; requirement IDs match
docs/requirements.md. Explained in docs/uml_class_sequence.md.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

OUT_DIR = Path(__file__).resolve().parent.parent / "docs" / "figures"

FONT = 7
LINE = 0.145          # height of one text line, in inches
PAD = 0.05            # padding inside a compartment
INK = "#222222"
CLASS_FILL = "#E8F0FB"
HEAD_FILL = "#D3E2F5"
STORE_FILL = "#E6F4EA"
STORE_HEAD = "#CDE8D5"
PBI_FILL = "#FFF4D6"
PBI_HEAD = "#FBE6B0"
NOTE_FILL = "#FFFBE6"
PACKAGE_FILL = "#FAFBFD"


def new_canvas(width, height):
    """A figure where one data unit is one inch."""
    fig = plt.figure(figsize=(width, height))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DIR / f"{name}.png", dpi=200, facecolor="white")
    fig.savefig(OUT_DIR / f"{name}.svg", facecolor="white")
    plt.close(fig)
    print("Wrote", OUT_DIR / f"{name}.png")


# =================================================================== shapes ==
def class_box(ax, x, top, w, name, stereo=None, attrs=(), ops=(), abstract=False,
              fill=CLASS_FILL, head=HEAD_FILL):
    """UML class: name, attribute and operation compartments. Returns its edges."""
    head_lines = (1 if stereo else 0) + 1
    h_head = 2 * PAD + head_lines * LINE
    h_attr = 2 * PAD + max(len(attrs), 0.6) * LINE
    h_ops = 2 * PAD + max(len(ops), 0.6) * LINE
    y = top
    for h, fc in ((h_head, head), (h_attr, fill), (h_ops, fill)):
        ax.add_patch(Rectangle((x, y - h), w, h, fc=fc, ec=INK, lw=0.9))
        y -= h
    bottom = y
    ty = top - PAD - LINE / 2
    if stereo:
        ax.text(x + w / 2, ty, f"«{stereo}»", ha="center", va="center",
                fontsize=FONT - 0.5, color=INK)
        ty -= LINE
    ax.text(x + w / 2, ty, name, ha="center", va="center", fontsize=FONT + 1,
            fontweight="bold", style="italic" if abstract else "normal", color=INK)
    ty = top - h_head - PAD - LINE / 2
    for a in attrs:
        ax.text(x + 0.06, ty, a, ha="left", va="center", fontsize=FONT, color=INK)
        ty -= LINE
    ty = top - h_head - h_attr - PAD - LINE / 2
    for o in ops:
        ax.text(x + 0.06, ty, o, ha="left", va="center", fontsize=FONT, color=INK)
        ty -= LINE
    return dict(left=x, right=x + w, top=top, bottom=bottom, cx=x + w / 2,
                cy=(top + bottom) / 2)


def package(ax, x0, y0, x1, y1, name):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=PACKAGE_FILL, ec=INK, lw=1.0))
    tab_w = 0.2 + 0.068 * len(name)
    ax.add_patch(Rectangle((x0, y1), tab_w, 0.24, fc=PACKAGE_FILL, ec=INK, lw=1.0))
    ax.text(x0 + 0.08, y1 + 0.12, name, ha="left", va="center", fontsize=FONT + 1,
            fontweight="bold", color=INK)


def polyline(ax, pts, dashed=False, lw=0.9):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=INK, lw=lw, ls=(0, (4, 3)) if dashed else "-",
            solid_capstyle="butt", dash_capstyle="butt")


def head(ax, p_from, p_to, style, fill=INK, scale=10):
    """Arrowhead at p_to, pointing along p_from -> p_to."""
    dx, dy = p_to[0] - p_from[0], p_to[1] - p_from[1]
    n = (dx * dx + dy * dy) ** 0.5
    start = (p_to[0] - dx / n * 0.02, p_to[1] - dy / n * 0.02)
    ax.add_patch(FancyArrowPatch(start, p_to, arrowstyle=style, mutation_scale=scale,
                                 color=INK, fc=fill, lw=0.9, shrinkA=0, shrinkB=0))


def dependency(ax, pts, label=None, at=None, **text_kw):
    """Dashed line with an open arrowhead: 'uses / reads / writes'."""
    polyline(ax, pts, dashed=True)
    head(ax, pts[-2], pts[-1], "->")
    if label:
        tag(ax, at, label, **text_kw)


def generalisation(ax, pts):
    polyline(ax, pts)
    head(ax, pts[-2], pts[-1], "-|>", fill="white", scale=14)


def composition(ax, pts, mult=None, mult_at=None):
    """Solid line with a filled diamond at the whole (pts[0])."""
    polyline(ax, pts)
    (x0, y0), (x1, y1) = pts[0], pts[1]
    n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    L, W = 0.16, 0.06
    tip, mid = (x0, y0), (x0 + ux * L / 2, y0 + uy * L / 2)
    back = (x0 + ux * L, y0 + uy * L)
    side1 = (mid[0] - uy * W, mid[1] + ux * W)
    side2 = (mid[0] + uy * W, mid[1] - ux * W)
    ax.add_patch(Polygon([tip, side1, back, side2], closed=True, fc=INK, ec=INK, lw=0.8))
    if mult:
        tag(ax, mult_at, mult, style="normal")


def tag(ax, at, text, style="italic", ha="center", fontsize=FONT):
    ax.text(*at, text, ha=ha, va="center", fontsize=fontsize, style=style, color=INK,
            bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none"))


def note(ax, x0, y0, w, h, lines, fold=0.15):
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h - fold), (x0 + w - fold, y0 + h), (x0, y0 + h)]
    ax.add_patch(Polygon(pts, closed=True, fc=NOTE_FILL, ec=INK, lw=0.9))
    ax.plot([x0 + w - fold, x0 + w - fold, x0 + w], [y0 + h, y0 + h - fold, y0 + h - fold],
            color=INK, lw=0.9)
    ty = y0 + h - 0.12 - LINE / 2
    for i, line in enumerate(lines):
        ax.text(x0 + 0.08, ty, line, ha="left", va="center", fontsize=FONT, color=INK,
                fontweight="bold" if i == 0 else "normal")
        ty -= LINE


# ============================================================ class diagram ==
def draw_class_diagram():
    W, H = 21.0, 11.4
    fig, ax = new_canvas(W, H)
    ax.text(0.2, H - 0.25, "UML class diagram: components of the wastewater base spending and "
            "outcomes artefact", fontsize=11, fontweight="bold", color=INK, va="center")

    # ---- packages
    package(ax, 3.0, 0.25, 10.42, 10.55, "Python code: notebooks/analysis.ipynb")
    package(ax, 14.25, 2.75, 20.85, 10.55, "Power BI dashboard: dashboard/wastewater_dashboard.pbix")

    # ---- data stores (the file-based 'database')
    raw = class_box(
        ax, 0.15, 10.05, 2.7, "RawDataStore", "data store · data/raw/",
        attrs=["- files: 8 Ofwat files (read-only)",
               "- base_costs: PR24CA06-WW1-FD.xlsx",
               "- outcomes: Historical performance",
               "   trends for PR24 V6.0.xlsx"],
        ops=["+ read_excel(file: Path, sheet: str):", "      DataFrame"],
        fill=STORE_FILL, head=STORE_HEAD)

    store = class_box(
        ax, 10.9, 9.35, 2.85, "OutputStore", "data store · CSV · outputs/",
        attrs=["- company_year_dataset.csv (72 rows)",
               "- data_dictionary.csv (18)",
               "- quality_checks.csv (11)",
               "- raw_file_register.csv (8)",
               "- rq1_*.csv, rq2_*.csv, rq3_*.csv",
               "- figures/rq1_company_trends.png",
               "- dashboard/dash_trends.csv (288)",
               "- dashboard/dash_results.csv (10)",
               "- dashboard/dash_detectability.csv (3)",
               "- reproducibility_manifest.csv"],
        ops=["+ to_csv(table: DataFrame, file: Path)", "+ read_csv(file: Path): DataFrame"],
        fill=STORE_FILL, head=STORE_HEAD)

    # ---- Python code
    nb = class_box(
        ax, 3.25, 6.55, 2.55, "AnalysisNotebook", "Jupyter notebook · Setup",
        attrs=["- RAW, OUT: Path", "- SEED = 2026", "- check_log: list"],
        ops=["+ run_all()", "   (Restart Kernel and", "    Run All Cells)"])

    CX, CW, GAP = 6.75, 3.45, 0.2
    top = 10.15
    pipe = class_box(
        ax, CX, top, CW, "DataPipeline", "Section 1 · A1–A3, A5 · R01, R02, R04",
        attrs=["- raw_register: DataFrame", "- costs_raw, outcomes_raw: DataFrame",
               "- panel: DataFrame (9 companies × 8 years)"],
        ops=["+ fingerprint(path: Path): str  (A1)",
             "+ extract_costs_and_outcomes(): DataFrame  (A2)",
             "+ build_panel(): DataFrame  (A3)",
             "+ scale_spending(): DataFrame  (A5)"])
    top = pipe["bottom"] - GAP
    qc = class_box(
        ax, CX, top, CW, "QualityChecker", "A4 · D1 · R03",
        attrs=["- data_dictionary: DataFrame (18 rows)", "- check_log: list (C1–C10)"],
        ops=["+ check(name: str, passed: bool, detail: str)",
             "   (stops the notebook if a check fails)",
             "+ define_columns(): DataFrame  (A4a)"])
    top = qc["bottom"] - GAP
    stats = class_box(
        ax, CX, top, CW, "StatisticalAnalysis", "Section 2 · A6–A10 · R05–R09",
        attrs=["- yearly_average, change: DataFrame", "- main_results, rq2_results: DataFrame",
               "- mde, rq3_results: DataFrame"],
        ops=["+ describe_trends(panel: DataFrame): DataFrame  (A6)",
             "+ fit_model(data: DataFrame, outcome: str,",
             "      spend_column: str): OLSResults  (A7)",
             "+ cluster_t(y: array, X: DataFrame): float  (A8)",
             "+ minimum_detectable_effect(): DataFrame  (A9)",
             "+ estimate_with_uncertainty(outcome: str,",
             "      spend_column: str): dict  (A10)"])
    top = stats["bottom"] - GAP
    exp = class_box(
        ax, CX, top, CW, "DashboardExporter", "Section 3 · A11 · R10, R14",
        attrs=["- trends, results, detect: DataFrame"],
        ops=["+ yes_no(true_false: bool array): str array", "+ export_dashboard_tables()  (A11)"])
    top = exp["bottom"] - GAP
    repro = class_box(
        ax, CX, top, CW, "ReproducibilityChecker", "Section 3 · A12 · D2 · R13",
        attrs=["- MANIFEST: Path"],
        ops=["+ compare_raw_fingerprints()  (C9)", "+ compare_outputs()  (C10)"])

    # ---- Power BI
    model = class_box(
        ax, 14.5, 10.05, 2.6, "PowerBIDataModel", "Power Query",
        attrs=["- Trends (288 rows)", "- Results (10)", "- Detectability (3)",
               "- DataDictionary (18)", "- QualityChecks (11)"],
        ops=["+ refresh()  (Home → Refresh)", "+ filter(condition: text): table"],
        fill=PBI_FILL, head=PBI_HEAD)
    dash = class_box(
        ax, 17.95, 10.05, 2.7, "Dashboard", "Power BI report · A13 · R11",
        attrs=["- theme: theme.json", "- pages: ReportPage [5]"],
        ops=["+ open(): ReportPage  (Home)", "+ navigate(page: ReportPage)"],
        fill=PBI_FILL, head=PBI_HEAD)
    page = class_box(
        ax, 17.35, 7.75, 3.3, "ReportPage", "abstract · R12, R14, R15", abstract=True,
        attrs=["- title: text", "- traceability_tag: text,", "     e.g. RQ2 · Obj3 · R06–R08 · A13",
               "- page_navigator: buttons", "- alt_text: text (every visual)"],
        ops=["+ show(visuals: list)", "+ explain_how_to_read(): text"],
        fill=PBI_FILL, head=PBI_HEAD)

    sub_w, sub_gap, sub_top = 1.22, 0.07, 4.95
    subs = []
    specs = [
        ("HomePage", "RQ4", ["- key_messages (4)", "- how_to_read", "- limits"]),
        ("RQ1TrendsPage", "RQ1 · R05", ["- measure_picker", "- small-multiple", "  lines (Trends)"]),
        ("RQ2LinksPage", "RQ2 · R06–R08", ["- error bars +", "  zero line", "  (Results)"]),
        ("RQ3ChecksPage", "RQ3 · R09", ["- outcome_picker", "- checks vs main", "  (Results)"]),
        ("DefinitionsPage", "Obj1, Obj6", ["- dictionary table", "- checks table", "  (R03, R13)"]),
    ]
    for i, (name, st, attrs) in enumerate(specs):
        x = 14.45 + i * (sub_w + sub_gap)
        subs.append(class_box(ax, x, sub_top, sub_w, name, st, attrs=attrs, ops=[],
                              fill=PBI_FILL, head=PBI_HEAD))

    # ---- relationships: notebook is composed of its five sections
    bus_x = 6.35
    composition(ax, [(nb["right"], nb["cy"]), (bus_x, nb["cy"])])
    polyline(ax, [(bus_x, pipe["cy"]), (bus_x, repro["cy"])])
    for c in (pipe, qc, stats, exp, repro):
        polyline(ax, [(bus_x, c["cy"]), (c["left"], c["cy"])])
        tag(ax, (c["left"] - 0.1, c["cy"] + 0.1), "1", style="normal")
    tag(ax, (nb["right"] + 0.32, nb["cy"] + 0.12), "1", style="normal")

    # DataPipeline reads the raw files
    route_y = 10.35
    dependency(ax, [(raw["cx"], raw["top"]), (raw["cx"], route_y), (pipe["cx"] - 1.2, route_y),
                    (pipe["cx"] - 1.2, pipe["top"])], "«reads»", (4.6, route_y))
    # ReproducibilityChecker fingerprints the raw files again
    low_y = 0.45
    dependency(ax, [(repro["cx"], repro["bottom"]), (repro["cx"], low_y), (1.0, low_y),
                    (1.0, raw["bottom"])], "«re-fingerprints (C9)»", (4.6, low_y))
    # Pipeline and ReproducibilityChecker call QualityChecker.check()
    chk_x = CX + CW - 0.35
    dependency(ax, [(chk_x, pipe["bottom"]), (chk_x, qc["top"])])
    tag(ax, (chk_x + 0.02, (pipe["bottom"] + qc["top"]) / 2 + 0.25),
        "«calls check()»", ha="right")

    # every section writes its tables to the OutputStore
    wbus = 10.65
    for c in (pipe, qc, stats, exp, repro):
        polyline(ax, [(c["right"], c["cy"] - 0.15), (wbus, c["cy"] - 0.15)], dashed=True)
    polyline(ax, [(wbus, pipe["cy"] - 0.15), (wbus, repro["cy"] - 0.15)], dashed=True)
    dependency(ax, [(wbus, store["cy"]), (store["left"], store["cy"])])
    ax.text(wbus + 0.14, (store["bottom"] + repro["cy"]) / 2, "«writes»  (pandas to_csv)",
            rotation=90, ha="center", va="center", fontsize=FONT, style="italic", color=INK)

    # Power BI imports the five tables (it never recalculates them, R10)
    imp_y = model["bottom"] + 0.25
    dependency(ax, [(model["left"], imp_y), (store["right"], imp_y)])
    mid = (store["right"] + model["left"]) / 2
    ax.text(mid, imp_y + 0.2, "«imports»", ha="center", va="center", fontsize=FONT,
            style="italic", color=INK)
    ax.text(mid, imp_y - 0.32, "5 CSVs,\nread only\n(R10)", ha="center", va="center",
            fontsize=FONT - 0.5, style="italic", color=INK, linespacing=1.0)

    # Dashboard contains the data model and five pages
    composition(ax, [(dash["left"], dash["cy"]), (model["right"], dash["cy"])],
                "1", (model["right"] + 0.12, dash["cy"] + 0.13))
    composition(ax, [(dash["cx"], dash["bottom"]), (dash["cx"], page["top"])],
                "5", (dash["cx"] + 0.13, page["top"] + 0.15))
    # Pages query the model
    dependency(ax, [(page["left"], page["cy"]), (model["cx"], page["cy"]), (model["cx"], model["bottom"])],
               "«queries»", (model["cx"] + 0.55, page["cy"] + 0.15))
    # Page subclasses
    gen_y = sub_top + 0.3
    for s in subs:
        polyline(ax, [(s["cx"], s["top"]), (s["cx"], gen_y)])
    polyline(ax, [(subs[0]["cx"], gen_y), (subs[-1]["cx"], gen_y)])
    generalisation(ax, [(page["cx"], gen_y), (page["cx"], page["bottom"])])

    # ---- key
    lx, ly, lw, lh = 14.3, 0.25, 6.55, 2.25
    ax.add_patch(Rectangle((lx, ly), lw, lh, fc="white", ec=INK, lw=0.8))
    ax.text(lx + 0.12, ly + lh - 0.18, "Key", fontsize=FONT + 2, fontweight="bold", color=INK, va="center")
    rows = [ly + lh - 0.5 - i * 0.3 for i in range(6)]
    c1, c2 = lx + 0.15, lx + 1.15
    composition(ax, [(c1, rows[0]), (c1 + 0.8, rows[0])])
    generalisation(ax, [(c1 + 0.8, rows[1]), (c1, rows[1])])
    dependency(ax, [(c1, rows[2]), (c1 + 0.8, rows[2])])
    for (fc, hc), y in (((CLASS_FILL, HEAD_FILL), rows[3]), ((STORE_FILL, STORE_HEAD), rows[4]),
                        ((PBI_FILL, PBI_HEAD), rows[5])):
        ax.add_patch(Rectangle((c1 + 0.2, y - 0.1), 0.4, 0.2, fc=fc, ec=INK, lw=0.8))
        ax.add_patch(Rectangle((c1 + 0.2, y + 0.03), 0.4, 0.07, fc=hc, ec=INK, lw=0.8))
    labels = [
        "Composition: the part belongs to the whole (diamond end); numbers = how many",
        "Generalisation: each page is a kind of ReportPage (triangle end)",
        "Dependency: uses, reads or writes (arrow end)",
        "Python code: one section of the notebook",
        "Data store: files on disk that act as the project's database",
        "Power BI component.   (A7) = UML activity step, R06 = requirement",
    ]
    for y, t in zip(rows, labels):
        ax.text(c2, y, t, ha="left", va="center", fontsize=FONT, color=INK)
    note(ax, 10.75, 0.25, 3.3, 2.25, [
        "Notes",
        "Specification perspective (Fowler, 2004):",
        "each class is a component (a notebook",
        "section, data store or dashboard part),",
        "not a Python class, because the notebook",
        "is cells, not object-oriented code.",
        "fingerprint, check, fit_model, cluster_t,",
        "yes_no and estimate_with_uncertainty are",
        "real functions; other operations are cells.",
        "No return type = returns nothing (it",
        "writes files or stops the notebook).",
        "No database server: the CSV files in",
        "outputs/ are the data store.",
    ])
    save(fig, "uml_class_diagram")


# ======================================================== sequence diagrams ==
# Three small diagrams, one per scenario (Ambler, 2004), each in a UML 2 "sd"
# frame. Step and requirement IDs are written in (round brackets), because
# [square brackets] are guard conditions in UML.

class Seq:
    """Collects the rows of one sequence diagram, then draws it."""

    def __init__(self, participants, dx):
        # participants: list of (key, label, kind); kind: actor, py, store, pbi
        self.parts = participants
        self.P = {k: i for i, (k, _, _) in enumerate(participants)}
        self.dx = dx
        self.rows = []
        self.frags = []
        self.acts = []

    # ---- rows
    def msg(self, a, b, text, key=None):
        self.rows.append(dict(t="msg", a=self.P[a], b=self.P[b], text=text, key=key))

    def ret(self, a, b, text, key=None):
        self.rows.append(dict(t="ret", a=self.P[a], b=self.P[b], text=text, key=key))

    def selfm(self, a, text, key=None):
        self.rows.append(dict(t="self", a=self.P[a], text=text, key=key))

    def gap(self, key):
        self.rows.append(dict(t="gap", key=key))

    # ---- decorations, drawn after the rows have positions
    def fragment(self, kind, guard, k_top, k_bottom, p1, p2, seps=(), pad_l=0.6, pad_r=0.6):
        self.frags.append((kind, guard, k_top, k_bottom, p1, p2, seps, pad_l, pad_r))

    def activation(self, p, k1, k2):
        self.acts.append((p, k1, k2))

    # ---- drawing
    def draw(self, file_name, title, sd_name, header_lines):
        STEP = 0.28
        n = len(self.parts)
        x0 = 1.0
        X = [x0 + i * self.dx for i in range(n)]
        label_room = 3.3          # room for self-message labels on the right
        W = max(X[-1] + label_room, 9.5)
        steps = sum(STEP * (1.2 if r["t"] == "gap" else 1.0) for r in self.rows)
        head_y_from_top = 1.85
        H = head_y_from_top + 0.7 + steps + 0.45 + 0.75
        fig, ax = new_canvas(W, H)
        ax.text(0.2, H - 0.25, title, fontsize=11, fontweight="bold", color=INK, va="center")

        # UML 2 frame with its "sd" name tag
        fx0, fx1, fy1 = 0.12, W - 0.12, H - 0.55
        fy0 = 0.62
        ax.add_patch(Rectangle((fx0, fy0), fx1 - fx0, fy1 - fy0, fc="none", ec=INK, lw=1.1))
        tw = 0.25 + 0.068 * len(sd_name)
        ax.add_patch(Polygon([(fx0, fy1), (fx0 + tw + 0.12, fy1), (fx0 + tw + 0.12, fy1 - 0.16),
                              (fx0 + tw, fy1 - 0.27), (fx0, fy1 - 0.27)], closed=True,
                             fc="white", ec=INK, lw=1.0))
        ax.text(fx0 + 0.08, fy1 - 0.135, "sd", fontsize=FONT + 1, fontweight="bold",
                va="center", color=INK)
        ax.text(fx0 + 0.3, fy1 - 0.135, sd_name, fontsize=FONT + 1, va="center", color=INK)

        # header note with the diagram's ID and what it covers (Ambler, 2004)
        nw = 0.25 + 0.058 * max(len(s) for s in header_lines)
        nh = 0.24 + LINE * len(header_lines)
        note(ax, fx1 - nw - 0.1, fy1 - nh - 0.08, nw, nh, header_lines)

        head_y = H - head_y_from_top
        y = head_y - 0.6
        for r in self.rows:
            y -= STEP * (1.2 if r["t"] == "gap" else 1.0)
            r["y"] = y
        by_key = {r["key"]: r for r in self.rows if r.get("key")}
        bottom_y = self.rows[-1]["y"] - 0.4

        # heads and lifelines
        for i, (_, name, kind) in enumerate(self.parts):
            x = X[i]
            polyline(ax, [(x, head_y - 0.3), (x, bottom_y)], dashed=True, lw=0.7)
            if kind == "actor":
                cy = head_y + 0.05
                ax.add_patch(Circle((x, cy + 0.17), 0.07, fc="white", ec=INK, lw=0.9))
                ax.plot([x, x], [cy + 0.1, cy - 0.08], color=INK, lw=0.9)
                ax.plot([x - 0.12, x + 0.12], [cy + 0.04, cy + 0.04], color=INK, lw=0.9)
                ax.plot([x - 0.09, x, x + 0.09], [cy - 0.2, cy - 0.08, cy - 0.2], color=INK, lw=0.9)
                ax.text(x, head_y - 0.27, name, ha="center", va="center", fontsize=FONT + 0.5,
                        fontweight="bold", color=INK)
            elif kind == "store":
                drum(ax, x, head_y + 0.22, 1.3, 0.55, name)
            else:
                fc = {"py": CLASS_FILL, "pbi": PBI_FILL}[kind]
                bw, bh = 1.38, 0.5
                ax.add_patch(Rectangle((x - bw / 2, head_y - 0.3), bw, bh, fc=fc, ec=INK, lw=0.9))
                ax.text(x, head_y - 0.05, name, ha="center", va="center", fontsize=FONT,
                        fontweight="bold", color=INK, linespacing=1.0)

        # combined fragments
        for kind, guard, k_top, k_bottom, p1, p2, seps, pad_l, pad_r in self.frags:
            x_l, x_r = X[self.P[p1]] - pad_l, X[self.P[p2]] + pad_r
            y_t = by_key[k_top]["y"] + STEP * 0.55
            y_b = by_key[k_bottom]["y"] - STEP * 0.6
            ax.add_patch(Rectangle((x_l, y_b), x_r - x_l, y_t - y_b, fc="none", ec=INK,
                                   lw=0.9, zorder=1))
            tw = 0.12 + 0.072 * len(kind)
            ax.add_patch(Polygon([(x_l, y_t), (x_l + tw + 0.08, y_t), (x_l + tw + 0.08, y_t - 0.12),
                                  (x_l + tw, y_t - 0.2), (x_l, y_t - 0.2)], closed=True,
                                 fc="white", ec=INK, lw=0.9, zorder=4))
            ax.text(x_l + 0.05, y_t - 0.1, kind, ha="left", va="center", fontsize=FONT,
                    fontweight="bold", color=INK, zorder=5)
            ax.text(x_l + tw + 0.15, y_t - 0.1, guard, ha="left", va="center", fontsize=FONT,
                    style="italic", color=INK, zorder=8,
                    bbox=dict(boxstyle="round,pad=0.05", fc="white", ec="none"))
            for k, g in seps:
                ys = by_key[k]["y"] + 0.05
                ax.plot([x_l, x_r], [ys, ys], color=INK, lw=0.8, ls=(0, (4, 3)), zorder=1)
                ax.text(x_l + 0.1, ys - 0.11, g, ha="left", va="center", fontsize=FONT,
                        style="italic", color=INK, zorder=8,
                        bbox=dict(boxstyle="round,pad=0.05", fc="white", ec="none"))

        # activation bars
        for p, k1, k2 in self.acts:
            y1, y2 = by_key[k1]["y"] + 0.07, by_key[k2]["y"] - 0.07
            ax.add_patch(Rectangle((X[self.P[p]] - 0.05, y2), 0.1, y1 - y2, fc="white",
                                   ec=INK, lw=0.8, zorder=3))

        # messages
        for r in self.rows:
            yy = r["y"]
            if r["t"] in ("msg", "ret"):
                xa, xb = X[r["a"]], X[r["b"]]
                sgn = 1 if xb > xa else -1
                p1, p2 = (xa + 0.05 * sgn, yy), (xb - 0.05 * sgn, yy)
                if r["t"] == "msg":
                    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=9,
                                                 color=INK, lw=0.9, shrinkA=0, shrinkB=0, zorder=6))
                else:
                    polyline(ax, [p1, p2], dashed=True, lw=0.8)
                    head(ax, p1, p2, "->", scale=9)
                ax.text((xa + xb) / 2, yy + 0.09, r["text"], ha="center", va="center",
                        fontsize=FONT, color=INK, zorder=7,
                        bbox=dict(boxstyle="round,pad=0.05", fc="white", ec="none", alpha=0.9))
            elif r["t"] == "self":
                x = X[r["a"]] + 0.05
                pts = [(x, yy + 0.06), (x + 0.28, yy + 0.06), (x + 0.28, yy - 0.08), (x + 0.02, yy - 0.08)]
                polyline(ax, pts[:-1])
                ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle="-|>", mutation_scale=8,
                                             color=INK, lw=0.9, shrinkA=0, shrinkB=0, zorder=6))
                ax.text(x + 0.34, yy, r["text"], ha="left", va="center", fontsize=FONT,
                        color=INK, zorder=7,
                        bbox=dict(boxstyle="round,pad=0.05", fc="white", ec="none", alpha=0.9))

        sequence_key(ax, 0.2, 0.32)
        save(fig, file_name)


def drum(ax, x, top, w, h, name):
    """Cylinder: the usual symbol for a data store."""
    from matplotlib.patches import Ellipse
    e = 0.12
    ax.add_patch(Rectangle((x - w / 2, top - h + e / 2), w, h - e, fc=STORE_FILL, ec="none", zorder=4))
    ax.plot([x - w / 2, x - w / 2], [top - e / 2, top - h + e / 2], color=INK, lw=0.9, zorder=5)
    ax.plot([x + w / 2, x + w / 2], [top - e / 2, top - h + e / 2], color=INK, lw=0.9, zorder=5)
    ax.add_patch(Ellipse((x, top - h + e / 2), w, e, fc=STORE_FILL, ec=INK, lw=0.9, zorder=4))
    ax.add_patch(Rectangle((x - w / 2 + 0.01, top - h + e / 2), w - 0.02, e / 2 + 0.03,
                           fc=STORE_FILL, ec="none", zorder=4))
    ax.add_patch(Ellipse((x, top - e / 2), w, e, fc=STORE_HEAD, ec=INK, lw=0.9, zorder=5))
    ax.text(x, top - h / 2 - 0.03, name, ha="center", va="center", fontsize=FONT,
            fontweight="bold", color=INK, zorder=6)


def sequence_key(ax, x, y):
    ax.text(x, y, "Key:", fontsize=FONT + 1, fontweight="bold", color=INK, va="center")
    ax.add_patch(FancyArrowPatch((x + 0.5, y), (x + 1.1, y), arrowstyle="-|>",
                                 mutation_scale=9, color=INK, lw=0.9))
    ax.text(x + 1.2, y, "call", fontsize=FONT, va="center", color=INK)
    polyline(ax, [(x + 1.6, y), (x + 2.2, y)], dashed=True, lw=0.8)
    head(ax, (x + 1.6, y), (x + 2.2, y), "->", scale=9)
    ax.text(x + 2.3, y, "reply", fontsize=FONT, va="center", color=INK)
    ax.add_patch(Rectangle((x + 2.8, y - 0.1), 0.1, 0.2, fc="white", ec=INK, lw=0.8))
    ax.text(x + 3.0, y, "activation", fontsize=FONT, va="center", color=INK)
    ax.text(x, y - 0.2, "[ ] = guard condition    (A7, R06) = UML activity step and requirement",
            fontsize=FONT, va="center", color=INK)


def draw_sequence_diagrams():
    # ------------------------------------------------ SD1: run the analysis
    s = Seq([("R", "Researcher", "actor"),
             ("NB", ":AnalysisNotebook", "py"),
             ("DP", ":DataPipeline", "py"),
             ("QC", ":QualityChecker", "py"),
             ("SA", ":StatisticalAnalysis", "py"),
             ("EX", ":DashboardExporter", "py"),
             ("RC", ":Reproducibility\nChecker", "py"),
             ("RAW", ":RawDataStore", "store"),
             ("OS", ":OutputStore", "store")], dx=1.75)
    s.msg("R", "NB", "Restart Kernel and Run All Cells", "start")
    s.msg("NB", "DP", "run Section 1 (Data)", "dp_on")
    s.msg("DP", "RAW", "fingerprint(path) for each of 8 files  (A1, R01)")
    s.msg("DP", "RAW", "read_excel(file, sheet)  (A2, R01, R02)")
    s.ret("RAW", "DP", "costs_raw, outcomes_raw")
    s.selfm("DP", "build_panel(): 72 rows  (A3, R02)")
    s.msg("DP", "QC", "check(C1–C8)  (A4, R03)", "qc1")
    s.gap("brk1")
    s.ret("QC", "DP", "ValueError", "brk1_a")
    s.ret("DP", "NB", "notebook stops; fix extraction (back to A2)", "brk1_b")
    s.selfm("DP", "scale_spending(): per property, per km  (A5, R04)")
    s.msg("DP", "OS", "to_csv: company_year_dataset, data_dictionary, quality_checks")
    s.ret("DP", "NB", "panel (72 rows)", "dp_off")
    s.msg("NB", "SA", "run Section 2 (Analysis) with panel", "sa_on")
    s.gap("par")
    s.selfm("SA", "describe_trends()  (A6, RQ1, R05)")
    s.msg("SA", "OS", "to_csv: rq1_*.csv, rq1_company_trends.png")
    s.gap("par_sep")
    s.gap("loop")
    s.selfm("SA", "fit_model(panel, outcome)  (A7, RQ2, R06)")
    s.selfm("SA", "cluster_t(y, X): CR3 + wild bootstrap  (A8, R07)")
    s.selfm("SA", "minimum detectable effect  (A9, R08)", "loop_end")
    s.selfm("SA", "estimate_with_uncertainty() for 4 checks  (A10, RQ3, R09)")
    s.msg("SA", "OS", "to_csv: rq2_*.csv, rq3_sensitivity.csv", "par_end")
    s.ret("SA", "NB", "result tables", "sa_off")
    s.msg("NB", "EX", "export_dashboard_tables()  (A11, R10)", "ex_on")
    s.msg("EX", "OS", "to_csv: dash_trends, dash_results, dash_detectability", "ex_off")
    s.msg("NB", "RC", "check reproducibility  (A12, R13)", "rc_on")
    s.msg("RC", "RAW", "fingerprint every raw file again")
    s.msg("RC", "QC", "check(C9 raw files unchanged)")
    s.msg("RC", "OS", "read_csv(reproducibility_manifest)")
    s.gap("alt")
    s.msg("RC", "OS", "to_csv(manifest): save fingerprints", "alt_a")
    s.ret("RC", "NB", "message: run the notebook again", "alt_b")
    s.gap("alt_sep")
    s.msg("RC", "QC", "check(C10 outputs identical)", "alt_c")
    s.gap("brk2")
    s.ret("QC", "RC", "ValueError", "brk2_a")
    s.ret("RC", "NB", "notebook stops; fix code, re-run from A1", "brk2_b")
    s.gap("alt_end")
    s.gap("after_alt")
    s.msg("RC", "OS", "to_csv: manifest, quality_checks", "rc_off")
    s.ret("NB", "R", "all checks C1–C10 passed", "end")

    s.fragment("break", "[a check fails]  (D1: No)", "brk1", "brk1_b", "NB", "QC", pad_l=0.55, pad_r=0.75)
    s.fragment("par", "[RQ1 trends]", "par", "par_end", "SA", "OS",
               [("par_sep", "[RQ2 and RQ3 models]")], pad_l=0.85, pad_r=0.5)
    s.fragment("loop", "[for each of the 3 outcomes]", "loop", "loop_end", "SA", "RC",
               pad_l=0.7, pad_r=0.3)
    s.fragment("alt", "[first run: no manifest yet]", "alt", "alt_end", "NB", "OS",
               [("alt_sep", "[second run]")], pad_l=0.65, pad_r=0.75)
    s.fragment("break", "[C9 or C10 fails]  (D2: No)", "brk2", "brk2_b", "NB", "RC",
               pad_l=0.45, pad_r=0.45)
    s.activation("NB", "start", "end")
    s.activation("DP", "dp_on", "dp_off")
    s.activation("SA", "sa_on", "sa_off")
    s.activation("EX", "ex_on", "ex_off")
    s.activation("RC", "rc_on", "rc_off")
    s.draw("uml_sequence_1_run_analysis",
           "UML sequence diagram SD1: run the analysis (Python code and data pipeline)",
           "RunAnalysis",
           ["SD1 · Run the analysis",
            "Scenario: the researcher runs the whole notebook",
            "UML steps A1–A12, decisions D1 and D2",
            "Requirements R01–R10, R13"])

    # ------------------------------------------- SD2: refresh the dashboard
    s = Seq([("R", "Researcher", "actor"),
             ("DB", ":Dashboard", "pbi"),
             ("PM", ":PowerBIDataModel", "pbi"),
             ("OS", ":OutputStore", "store")], dx=2.6)
    s.msg("R", "DB", "Home → Refresh", "db_on")
    s.msg("DB", "PM", "refresh()", "pm_on")
    s.gap("loop")
    s.msg("PM", "OS", "read_csv(file)  (Power Query)", "l1")
    s.ret("OS", "PM", "table", "loop_end")
    s.selfm("PM", "replace the stored table  (R10)")
    s.ret("PM", "DB", "5 tables refreshed (288, 10, 3, 18, 11 rows)", "pm_off")
    s.ret("DB", "R", "pages show the refreshed values", "db_off")
    s.fragment("loop", "[for each of the 5 CSV files]", "loop", "loop_end", "PM", "OS",
               pad_l=0.5, pad_r=0.9)
    s.activation("DB", "db_on", "db_off")
    s.activation("PM", "pm_on", "pm_off")
    s.draw("uml_sequence_2_refresh_dashboard",
           "UML sequence diagram SD2: refresh the dashboard (Power BI)",
           "RefreshDashboard",
           ["SD2 · Refresh the dashboard",
            "Scenario: after SD1, the researcher",
            "reloads the tables into Power BI",
            "UML step A13 · Requirements R10, R11"])

    # --------------------------------------------- SD3: read the dashboard
    s = Seq([("U", "Reader", "actor"),
             ("PG", ":ReportPage", "pbi"),
             ("PM", ":PowerBIDataModel", "pbi")], dx=3.2)
    s.msg("U", "PG", "open a page (page navigator)", "pg_on")
    s.gap("loop")
    s.msg("PG", "PM", "filter(condition), e.g. answers = RQ2", "q1")
    s.ret("PM", "PG", "stored rows (no recalculation, R10)", "loop_end")
    s.gap("after_loop")
    s.ret("PG", "U", "charts with 95% ranges, plain-language messages, alt text")
    s.gap("opt")
    s.msg("U", "PG", "pick a measure or outcome", "o1")
    s.msg("PG", "PM", "filter(condition = chosen measure)")
    s.ret("PM", "PG", "stored rows")
    s.ret("PG", "U", "updated chart and details", "opt_end")
    s.fragment("loop", "[for each visual on the page]", "loop", "loop_end", "PG", "PM",
               pad_l=0.5, pad_r=0.6)
    s.fragment("opt", "[the page has a picker: RQ1 Trends or RQ3 Checks]", "opt", "opt_end",
               "U", "PM", pad_l=0.5, pad_r=0.6)
    s.activation("PG", "pg_on", "opt_end")
    s.draw("uml_sequence_3_read_dashboard",
           "UML sequence diagram SD3: read the dashboard (informed non-specialist)",
           "ReadDashboard",
           ["SD3 · Read the dashboard",
            "Scenario: a reader uses one page",
            "Answers RQ4 · UML steps A13–A16",
            "Requirements R10, R11, R14, R15"])


if __name__ == "__main__":
    draw_class_diagram()
    draw_sequence_diagrams()
