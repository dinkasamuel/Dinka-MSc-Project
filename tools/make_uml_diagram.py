"""Draw the UML activity diagram for the artefact.

Run from the project folder:
    python tools/make_uml_diagram.py

Writes docs/figures/uml_activity_diagram.png and .svg.
Action IDs (A1-A16) and decision IDs (D1-D3) match docs/uml.md and the
"UML link" column in docs/requirements.md.
"""

from pathlib import Path
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

OUT_DIR = Path(__file__).resolve().parent.parent / "docs" / "figures"

# ---------------------------------------------------------------- layout ---
BOX_W, BOX_H = 1.6, 0.95          # action box size
DIA_W, DIA_H = 1.0, 0.8           # decision diamond size
LABEL_BAND = 1.4                  # width of the lane-name band on the left
RIGHT_EDGE = 17.5

# Swimlanes: name, top, bottom
LANES = [
    ("Data", 10.9, 8.7),
    ("Analysis", 8.7, 4.9),
    ("Dashboard", 4.9, 2.6),
    ("Evaluation", 2.6, 0.0),
]

# Row heights
Y_DATA = 9.6
Y_UPPER, Y_LOWER = 7.55, 5.75
Y_MID = (Y_UPPER + Y_LOWER) / 2
Y_DASH = 3.75
Y_EVAL = 1.55

# Actions: id -> (x, y, short label, requirement IDs)
ACTIONS = {
    "A1": (3.1, Y_DATA, "Load raw Ofwat files; record sources", "R01"),
    "A2": (4.95, Y_DATA, "Extract spending, properties, outcomes", "R01, R02"),
    "A3": (6.8, Y_DATA, "Build company-year table (72 rows)", "R02"),
    "A4": (8.65, Y_DATA, "Define columns; run quality checks", "R03"),
    "A5": (12.05, Y_DATA, "Scale per property; outcome rates", "R04"),
    "A6": (3.4, Y_UPPER, "Describe trends (RQ1)", "R05"),
    "A7": (3.4, Y_LOWER, "Estimate association per outcome (RQ2)", "R06"),
    "A8": (5.25, Y_LOWER, "Few-cluster uncertainty (CR3, wild bootstrap)", "R07"),
    "A9": (7.1, Y_LOWER, "Minimum detectable effect", "R08"),
    "A10": (8.95, Y_LOWER, "Sensitivity checks (RQ3)", "R09"),
    "A11": (12.3, Y_MID, "Export dashboard tables", "R10"),
    "A12": (14.15, Y_MID, "Re-run from raw data; compare outputs", "R13"),
    "A13": (3.4, Y_DASH, "Build dashboard pages", "R11"),
    "A14": (5.25, Y_DASH, "Check wording and uncertainty display", "R14"),
    "A15": (7.1, Y_DASH, "Accessibility checks", "R15"),
    "A16": (7.1, Y_EVAL, "Researcher-led evaluation (RQ4)", "R16"),
}

# Decisions: id -> (x, y, question, question placement)
DECISIONS = {
    "D1": (10.35, Y_DATA, "Checks pass?", "below"),
    "D2": (15.85, Y_MID, "Outputs identical?", "above"),
    "D3": (8.95, Y_EVAL, "Issues found?", "above"),
}

FORK_X, JOIN_X = 2.1, 10.7
BAR_TOP, BAR_BOTTOM = Y_UPPER + 0.3, Y_LOWER - 0.3
START = (1.85, Y_DATA)
END = (10.6, Y_EVAL)

FONT = 7.5
INK = "#222222"
BOX_FILL = "#E8F0FB"
DIA_FILL = "#FFF4D6"
NOTE_FILL = "#FFFBE6"
LANE_FILLS = ["#F7F9FC", "#FFFFFF"]


# --------------------------------------------------------------- helpers ---
def left(n):
    return (ACTIONS[n][0] - BOX_W / 2, ACTIONS[n][1])


def right(n):
    return (ACTIONS[n][0] + BOX_W / 2, ACTIONS[n][1])


def top(n):
    return (ACTIONS[n][0], ACTIONS[n][1] + BOX_H / 2)


def bottom(n):
    return (ACTIONS[n][0], ACTIONS[n][1] - BOX_H / 2)


def d_point(d, side):
    x, y = DECISIONS[d][:2]
    return {
        "left": (x - DIA_W / 2, y),
        "right": (x + DIA_W / 2, y),
        "top": (x, y + DIA_H / 2),
        "bottom": (x, y - DIA_H / 2),
    }[side]


def flow(ax, points, label=None, label_at=None):
    """Draw an orthogonal connector through `points`, arrowhead at the end."""
    for (x1, y1), (x2, y2) in zip(points[:-2], points[1:-1]):
        ax.plot([x1, x2], [y1, y2], color=INK, lw=1.1, solid_capstyle="butt")
    ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle="-|>",
                                 mutation_scale=11, color=INK, lw=1.1,
                                 shrinkA=0, shrinkB=0))
    if label:
        ax.text(*label_at, label, fontsize=FONT, style="italic", color=INK,
                ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"))


def action_box(ax, x, y, w=BOX_W, h=BOX_H, text="", fontsize=FONT):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.12",
                                fc=BOX_FILL, ec=INK, lw=1.0))
    if text:
        ax.text(x, y, text, ha="center", va="center", fontsize=fontsize, color=INK,
                linespacing=1.15)


def diamond(ax, x, y, w=DIA_W, h=DIA_H, text=""):
    ax.add_patch(Polygon([(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)],
                         closed=True, fc=DIA_FILL, ec=INK, lw=1.0))
    if text:
        ax.text(x, y, text, ha="center", va="center", fontsize=FONT + 0.5,
                fontweight="bold", color=INK)


def bar(ax, x, y_top, y_bottom):
    ax.add_patch(Rectangle((x - 0.06, y_bottom), 0.12, y_top - y_bottom, fc=INK, ec=INK))


def start_node(ax, x, y, r=0.15):
    ax.add_patch(Circle((x, y), r, fc=INK, ec=INK))


def end_node(ax, x, y, r=0.17):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.2))
    ax.add_patch(Circle((x, y), r * 0.6, fc=INK, ec=INK))


def note(ax, x0, y0, w, h, text, fold=0.25):
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h - fold), (x0 + w - fold, y0 + h), (x0, y0 + h)]
    ax.add_patch(Polygon(pts, closed=True, fc=NOTE_FILL, ec=INK, lw=1.0))
    ax.plot([x0 + w - fold, x0 + w - fold, x0 + w], [y0 + h, y0 + h - fold, y0 + h - fold],
            color=INK, lw=1.0)
    ax.text(x0 + 0.2, y0 + h / 2, text, ha="left", va="center", fontsize=FONT + 0.5,
            color=INK, linespacing=1.35)


# ------------------------------------------------------------------ draw ---
def draw():
    fig, ax = plt.subplots(figsize=(RIGHT_EDGE * 0.9, 11.8 * 0.9))
    ax.set_xlim(-0.05, RIGHT_EDGE + 0.05)
    ax.set_ylim(-0.1, 11.7)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(0.05, 11.5, "UML activity diagram: wastewater base spending and outcomes artefact",
            fontsize=11, fontweight="bold", color=INK, va="center")

    # Swimlanes
    for i, (name, y_top, y_bottom) in enumerate(LANES):
        ax.add_patch(Rectangle((0, y_bottom), RIGHT_EDGE, y_top - y_bottom,
                               fc=LANE_FILLS[i % 2], ec=INK, lw=1.0))
        ax.add_patch(Rectangle((0, y_bottom), LABEL_BAND, y_top - y_bottom,
                               fc="#DDE5F0", ec=INK, lw=1.0))
        ax.text(LABEL_BAND / 2, (y_top + y_bottom) / 2, name, rotation=90,
                ha="center", va="center", fontsize=11, fontweight="bold", color=INK)

    # Nodes
    start_node(ax, *START)
    end_node(ax, *END)
    for aid, (x, y, label, reqs) in ACTIONS.items():
        body = "\n".join(textwrap.wrap(label, 18))
        action_box(ax, x, y, text=f"{aid}\n{body}\n[{reqs}]")
    for did, (x, y, question, where) in DECISIONS.items():
        diamond(ax, x, y, text=did)
        dy = DIA_H / 2 + 0.2
        ax.text(x, y - dy if where == "below" else y + dy, question, ha="center",
                va="top" if where == "below" else "bottom", fontsize=FONT, color=INK)
    bar(ax, FORK_X, BAR_TOP, BAR_BOTTOM)
    bar(ax, JOIN_X, BAR_TOP, BAR_BOTTOM)

    # Data lane
    flow(ax, [(START[0] + 0.15, Y_DATA), left("A1")])
    flow(ax, [right("A1"), left("A2")])
    flow(ax, [right("A2"), left("A3")])
    flow(ax, [right("A3"), left("A4")])
    flow(ax, [right("A4"), d_point("D1", "left")])
    flow(ax, [d_point("D1", "right"), left("A5")], "Yes", (11.0, Y_DATA + 0.17))
    loop_y = Y_DATA + 0.85
    flow(ax, [d_point("D1", "top"), (DECISIONS["D1"][0], loop_y), (ACTIONS["A2"][0], loop_y), top("A2")],
         "No: fix extraction", (7.7, loop_y))

    # Data -> fork
    route_y = 8.35
    flow(ax, [bottom("A5"), (ACTIONS["A5"][0], route_y), (FORK_X, route_y), (FORK_X, BAR_TOP)])

    # Fork -> two parallel paths
    flow(ax, [(FORK_X, Y_UPPER), left("A6")])
    flow(ax, [(FORK_X, Y_LOWER), left("A7")])
    flow(ax, [right("A7"), left("A8")])
    flow(ax, [right("A8"), left("A9")])
    flow(ax, [right("A9"), left("A10")])
    flow(ax, [right("A6"), (JOIN_X, Y_UPPER)])
    flow(ax, [right("A10"), (JOIN_X, Y_LOWER)])

    # Join -> export -> reproducibility check
    flow(ax, [(JOIN_X, Y_MID), left("A11")])
    flow(ax, [right("A11"), left("A12")])
    flow(ax, [right("A12"), d_point("D2", "left")])
    top_route = 11.15
    flow(ax, [d_point("D2", "right"), (RIGHT_EDGE - 0.3, Y_MID), (RIGHT_EDGE - 0.3, top_route),
              (ACTIONS["A1"][0], top_route), top("A1")],
         "No: fix code, re-run from A1", (12.5, top_route))

    # Analysis -> dashboard
    dash_route = 4.55
    flow(ax, [d_point("D2", "bottom"), (DECISIONS["D2"][0], dash_route), (ACTIONS["A13"][0], dash_route), top("A13")],
         "Yes", (DECISIONS["D2"][0] + 0.3, 5.6))
    flow(ax, [right("A13"), left("A14")])
    flow(ax, [right("A14"), left("A15")])

    # Dashboard -> evaluation
    flow(ax, [bottom("A15"), top("A16")])
    flow(ax, [right("A16"), d_point("D3", "left")])
    flow(ax, [d_point("D3", "right"), (END[0] - 0.17, Y_EVAL)], "No", (10.05, Y_EVAL + 0.17))
    loop_x, low_y = 2.3, 0.35
    flow(ax, [d_point("D3", "bottom"), (DECISIONS["D3"][0], low_y), (loop_x, low_y), (loop_x, Y_DASH), left("A13")],
         "Yes: fix dashboard, re-check from A13", (5.6, low_y))

    # R12 note
    note(ax, 10.0, 2.95, 7.0, 1.55,
         "R12  Traceability (cross-cutting, applies to every action)\n"
         "Each action is tagged in the notebook and dashboard as\n"
         "[RQ · Obj · R · A], so every answer can be traced back\n"
         "to its research question and requirement.")

    # Legend
    lx, ly, lw, lh = 11.9, 0.15, 5.4, 2.3
    ax.add_patch(Rectangle((lx, ly), lw, lh, fc="white", ec=INK, lw=0.8))
    ax.text(lx + 0.15, ly + lh - 0.22, "Key", fontsize=FONT + 1.5, fontweight="bold", color=INK, va="center")
    rows = [ly + lh - 0.62, ly + lh - 1.07, ly + lh - 1.52, ly + lh - 1.97]
    col1, col2 = lx + 0.4, lx + 3.3
    start_node(ax, col1, rows[0], r=0.1)
    end_node(ax, col1, rows[1], r=0.12)
    action_box(ax, col1, rows[2], w=0.5, h=0.3)
    diamond(ax, col1, rows[3], w=0.4, h=0.32)
    bar(ax, col2, rows[0] + 0.15, rows[0] - 0.15)
    ax.add_patch(FancyArrowPatch((col2 - 0.25, rows[1]), (col2 + 0.25, rows[1]), arrowstyle="-|>",
                                 mutation_scale=10, color=INK, lw=1.1))
    pts = [(col2 - 0.25, rows[2] - 0.15), (col2 + 0.25, rows[2] - 0.15), (col2 + 0.25, rows[2] + 0.05),
           (col2 + 0.15, rows[2] + 0.15), (col2 - 0.25, rows[2] + 0.15)]
    ax.add_patch(Polygon(pts, closed=True, fc=NOTE_FILL, ec=INK, lw=0.8))
    ax.add_patch(Rectangle((col2 - 0.25, rows[3] - 0.15), 0.5, 0.3, fc=LANE_FILLS[0], ec=INK, lw=0.8))
    ax.add_patch(Rectangle((col2 - 0.25, rows[3] - 0.15), 0.12, 0.3, fc="#DDE5F0", ec=INK, lw=0.8))
    labels1 = ["Start", "End", "Action (A = action ID)", "Decision (D = decision ID)"]
    labels2 = ["Fork / join", "Flow (order of steps)", "Note", "Swimlane (stage)"]
    for y, t in zip(rows, labels1):
        ax.text(col1 + 0.4, y, t, fontsize=FONT, va="center", color=INK)
    for y, t in zip(rows, labels2):
        ax.text(col2 + 0.4, y, t, fontsize=FONT, va="center", color=INK)
    ax.text(lx + lw - 0.1, ly + lh - 0.22, "[R..] = requirement delivered", fontsize=FONT,
            ha="right", va="center", color=INK, style="italic")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DIR / "uml_activity_diagram.png", dpi=200, bbox_inches="tight",
                facecolor="white", metadata={"Software": None})
    fig.savefig(OUT_DIR / "uml_activity_diagram.svg", bbox_inches="tight",
                facecolor="white", metadata={"Date": None})
    plt.close(fig)
    print("Saved:", OUT_DIR / "uml_activity_diagram.png")


if __name__ == "__main__":
    draw()
