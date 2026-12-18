"""
Write the generated diagrams of the site as theme-aware SVG (colours come from the
site's CSS classes):

    python tools/make_diagrams.py

- graph-zoo.svg: one true graph with a hidden cause, drawn as each kind of graph a
  learner returns;
- learner-family.svg: the learners as a family tree, with what each needs and returns;
- panda-graph.svg: the Panda tower demo's causal graph;
- pour-graph.svg: the declared causal graph of a held cup while pouring.
"""

from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs" / "assets" / "diagrams"

# %% drawing primitives


def marker_defs(prefix: str) -> str:
    return f"""<defs>
<marker id="{prefix}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="arrowhead"/></marker>
<marker id="{prefix}-wrong" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--series-2)"/></marker>
<marker id="{prefix}-circle" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><circle cx="5" cy="5" r="3.4" class="node" style="stroke-width:1.6"/></marker>
</defs>"""


def node(x: float, y: float, name: str, kind: str = "node", radius: float = 17) -> str:
    if kind == "hidden":
        return (
            f'<circle class="hidden-node" cx="{x}" cy="{y}" r="{radius}"/>'
            f'<text x="{x}" y="{y + 5}" text-anchor="middle" class="muted" font-weight="700" font-size="14">{name}</text>'
        )
    if kind == "context":
        return (
            f'<rect class="box-accent" x="{x - 19}" y="{y - 15}" width="38" height="30" rx="6"/>'
            f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-weight="700" font-size="14">{name}</text>'
        )
    return (
        f'<circle class="node" cx="{x}" cy="{y}" r="{radius}"/>'
        f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-weight="700" font-size="14">{name}</text>'
    )


def edge(prefix: str, a, b, start: str = "tail", end: str = "arrow", wrong: bool = False, dashed: bool = False, gap: float = 19) -> str:
    """An edge from point a to point b with the mark at each end: tail, arrow or circle."""
    (x1, y1), (x2, y2) = a, b
    length = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    sx, sy = x1 + ux * gap, y1 + uy * gap
    ex, ey = x2 - ux * gap, y2 - uy * gap
    marks = {"arrow": f"url(#{prefix}-{'wrong' if wrong else 'arrow'})", "circle": f"url(#{prefix}-circle)"}
    attributes = []
    if start in marks:
        attributes.append(f'marker-start="{marks[start]}"')
    if end in marks:
        attributes.append(f'marker-end="{marks[end]}"')
    style = "stroke:var(--series-2)" if wrong else ""
    css = "edge-cut" if dashed else "edge"
    return f'<path class="{css}" style="{style}" d="M{sx:.1f} {sy:.1f} L{ex:.1f} {ey:.1f}" {" ".join(attributes)}/>'


def text(x: float, y: float, content: str, size: float = 13, anchor: str = "start", css: str = "", weight: str = "normal") -> str:
    css_attribute = f' class="{css}"' if css else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}"{css_attribute}>{content}</text>'


def box(x: float, y: float, width: float, height: float, css: str = "box", radius: float = 10) -> str:
    return f'<rect class="{css}" x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}"/>'


def svg(width: int, height: int, label: str, body: list[str]) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )


# %% the graph zoo

LAYOUT = {"X": (40, 70), "Z": (180, 70), "Y": (110, 130), "W": (110, 205), "V": (200, 205), "H": (200, 135), "R": (30, 160)}


def panel(prefix: str, origin, title: str, subtitle: str, edges, hidden: bool = False, context: bool = False, notes=(), names=("X", "Z", "Y", "W", "V")) -> list[str]:
    ox, oy = origin
    at = {name: (x + ox, y + oy) for name, (x, y) in LAYOUT.items()}
    parts = [box(ox, oy, 240, 290, "box", 14)]
    parts.append(text(ox + 14, oy + 26, title, 15, weight="700"))
    parts.append(text(ox + 14, oy + 45, subtitle, 11.5, css="muted"))
    for first, second, start, end, *flags in edges:
        parts.append(edge(prefix, at[first], at[second], start, end, wrong="wrong" in flags, dashed="dashed" in flags))
    for name in names:
        parts.append(node(*at[name], name))
    if hidden:
        parts.append(node(*at["H"], "H", "hidden"))
    if context:
        parts.append(node(*at["R"], "R", "context"))
    for index, note in enumerate(notes):
        parts.append(text(ox + 14, oy + 252 + 17 * index, note, 11.5, css="muted"))
    return parts


def graph_zoo() -> str:
    prefix = "zoo"
    body = [marker_defs(prefix)]
    panels = [
        ("True graph", "what generated the data", [("X", "Y", "tail", "arrow"), ("Z", "Y", "tail", "arrow"), ("Y", "W", "tail", "arrow"), ("H", "W", "tail", "arrow"), ("H", "V", "tail", "arrow")],
         {"hidden": True}, ["H is hidden: a common cause", "of W and V nobody records"]),
        ("CPDAG", "PC · GES · GRaSP · BOSS · exact", [("X", "Y", "tail", "arrow"), ("Z", "Y", "tail", "arrow"), ("Y", "W", "tail", "arrow"), ("V", "W", "tail", "arrow", "wrong")],
         {}, ["assumes no hidden cause, so the", "shared cause becomes V → W (false)"]),
        ("MAG", "the target once H is hidden", [("X", "Y", "tail", "arrow"), ("Z", "Y", "tail", "arrow"), ("Y", "W", "tail", "arrow"), ("V", "W", "arrow", "arrow")],
         {}, ["V ↔ W: a hidden common cause,", "no causal path between them"]),
        ("PAG", "FCI", [("X", "Y", "circle", "arrow"), ("Z", "Y", "circle", "arrow"), ("Y", "W", "tail", "arrow"), ("V", "W", "circle", "arrow")],
         {}, ["o marks what the data cannot", "settle: V o→ W may be V ↔ W"]),
        ("Mixed graph", "RCD · CAM-UV", [("X", "Y", "tail", "arrow"), ("Z", "Y", "tail", "arrow"), ("Y", "W", "tail", "arrow"), ("V", "W", "arrow", "arrow")],
         {}, ["directed edges, plus ↔ for", "pairs that share a hidden cause"]),
        ("DAG", "DirectLiNGAM", [("X", "Y", "tail", "arrow"), ("Z", "Y", "tail", "arrow"), ("Y", "W", "tail", "arrow"), ("V", "W", "tail", "arrow", "wrong")],
         {}, ["every edge directed; with a hidden", "cause it must still pick one"]),
        ("With a regime", "CD-NOD, data from several regimes", [("X", "Y", "tail", "arrow"), ("Z", "Y", "tail", "arrow"), ("Y", "W", "tail", "arrow"), ("R", "Y", "tail", "arrow")],
         {"context": True}, ["R → Y: Y's mechanism changed", "between the regimes"]),
    ]
    for index, (title, subtitle, edges, flags, notes) in enumerate(panels):
        origin = (8 + (index % 4) * 250, 8 + (index // 4) * 302)
        if index == 6:
            body += panel(prefix, origin, title, subtitle, edges, notes=notes, names=("X", "Z", "Y", "W"), **flags)
            continue
        body += panel(prefix, origin, title, subtitle, edges, notes=notes, **flags)
    legend_x, legend_y = 8 + 3 * 250, 8 + 302
    body.append(box(legend_x, legend_y, 240, 290, "box-accent", 14))
    body.append(text(legend_x + 14, legend_y + 26, "Edge marks", 15, weight="700"))
    rows = [
        ("tail", "arrow", "A causes B", False),
        ("tail", "none", "one causes other", False),
        ("arrow", "arrow", "hidden cause", False),
        ("circle", "arrow", "not settled at A", False),
        ("tail", "arrow", "false edge", True),
    ]
    for index, (start, end, label, wrong) in enumerate(rows):
        y = legend_y + 66 + index * 42
        body.append(text(legend_x + 18, y + 5, "A", 13, weight="700"))
        body.append(edge(prefix, (legend_x + 32, y), (legend_x + 102, y), start, end, wrong=wrong, gap=4))
        body.append(text(legend_x + 108, y + 5, "B", 13, weight="700"))
        body.append(text(legend_x + 126, y + 5, label, 11.5, css="muted"))
    return svg(1008, 612, "The same true graph as each kind of graph a learner returns", body)


# %% the learner family


def learner_family() -> str:
    prefix = "family"
    body = [marker_defs(prefix)]
    body.append(box(330, 10, 340, 52, "box-accent", 26))
    body.append(text(500, 42, "Learn a causal graph from data", 16, "middle", weight="800"))
    columns = [
        ("Test independences", "constraint-based", 20, [
            ("PC", "G² · Fisher z · KCI · RCIT", "CPDAG", False),
            ("FCI", "G² · Fisher z · RCIT", "PAG", True),
            ("CD-NOD", "G², several regimes", "CPDAG + regime", False),
            ("Sparse mech. shift", "G², fewest changes between regimes", "CPDAG", False),
        ]),
        ("Search a score", "score- and order-based", 350, [
            ("GES", "BDeu · BIC · generalized score", "CPDAG", False),
            ("GRaSP", "orders of the variables", "CPDAG", False),
            ("BOSS", "best order + backward phase", "CPDAG", False),
            ("Exact search", "best BIC by A* / DP", "CPDAG", False),
            ("DGES", "BIC, exact relations allowed", "CPDAG", False),
        ]),
        ("Fit the functions", "residual independence", 680, [
            ("DirectLiNGAM", "linear, non-Gaussian", "DAG", False),
            ("RCD", "linear, non-Gaussian", "mixed graph", True),
            ("CAM-UV", "nonlinear additive", "mixed graph", True),
        ]),
    ]
    for title, subtitle, x, learners in columns:
        body.append(f'<path class="edge" d="M500 64 C 500 90, {x + 150} 80, {x + 150} 100" marker-end="url(#{prefix}-arrow)"/>')
        body.append(box(x, 104, 300, 54, "box", 12))
        body.append(text(x + 150, 128, title, 15.5, "middle", weight="800"))
        body.append(text(x + 150, 147, subtitle, 12, "middle", css="muted"))
        for index, (name, needs, returns, hidden) in enumerate(learners):
            y = 176 + index * 74
            body.append(f'<path class="edge" d="M{x + 18} 160 V {y + 30} H {x + 34}" marker-end="url(#{prefix}-arrow)"/>')
            body.append(box(x + 38, y, 262, 62, "box-accent" if hidden else "box", 10))
            body.append(text(x + 52, y + 24, name, 15, weight="800"))
            body.append(text(x + 52, y + 46, needs, 11.5, css="muted"))
            badge_width = 12 + 7.2 * len(returns)
            body.append(f'<rect x="{x + 290 - badge_width:.0f}" y="{y + 10}" width="{badge_width:.0f}" height="20" rx="10" style="fill:var(--series-1)"/>')
            body.append(f'<text x="{x + 290 - badge_width / 2:.0f}" y="{y + 24}" text-anchor="middle" font-size="11" font-weight="700" style="fill:#ffffff">{returns}</text>')
            if hidden:
                body.append(text(x + 290, y + 48, "allows hidden causes", 10.5, "end", css="accent-text"))
    body.append(box(20, 560, 960, 56, "box-accent", 14))
    body.append(text(500, 586, "Every graph goes through the same identification step and the same causal circuit", 14.5, "middle", weight="700"))
    body.append(text(500, 605, "valid adjustment set · a range of candidates · or a refusal with its reason", 12, "middle", css="muted"))
    for x in (170, 500, 830):
        body.append(f'<path class="edge" d="M{x} 548 V 556" marker-end="url(#{prefix}-arrow)"/>')
    return svg(1000, 626, "The family of causal learners: what each one needs and what graph it returns", body)


# %% the Panda tower demo's causal graph


def panda_graph() -> str:
    prefix = "panda"
    body = [marker_defs(prefix)]
    pick_up = ["pre-approach velocity", "grasp velocity", "grasp closing velocity", "grasp stall time", "lift velocity", "object friction"]
    place = ["transport velocity", "placing velocity", "release opening velocity", "retract velocity"]
    primary = {"pre-approach velocity", "grasp velocity", "grasp closing velocity", "placing velocity"}
    effect = (760, 250)
    body.append(text(20, 26, "pick up: 6 causes", 14, weight="800"))
    body.append(text(20, 268, "place: 4 causes", 14, weight="800"))
    for index, name in enumerate(pick_up + place):
        y = 40 + index * 33 + (36 if index >= len(pick_up) else 0)
        css = "box-accent" if name in primary else "box"
        body.append(box(20, y, 230, 26, css, 8))
        body.append(text(32, y + 18, name, 12.5, weight="700" if name in primary else "normal"))
        body.append(f'<path class="edge" style="stroke-width:1.4" d="M252 {y + 13} C 450 {y + 13}, 560 {effect[1]}, 652 {effect[1]}" marker-end="url(#{prefix}-arrow)"/>')
    body.append(box(656, 222, 230, 56, "box-accent", 12))
    body.append(text(771, 246, "final height of", 13.5, "middle", weight="700"))
    body.append(text(771, 265, "the stacked cube", 13.5, "middle", weight="700"))
    body.append(text(656, 316, "Each action's tree, fitted on the", 12, css="muted"))
    body.append(text(656, 333, "successful attempts, is a causal circuit", 12, css="muted"))
    body.append(text(656, 350, "over these causes. Highlighted: the", 12, css="muted"))
    body.append(text(656, 367, "primary causes found in tower 1.", 12, css="muted"))
    return svg(900, 400, "The Panda tower demo's causal graph: ten action parameters cause the final height of the stacked cube", body)


# %% the declared causal graph of a held cup while pouring


def pour_graph() -> str:
    prefix = "pour"
    body = [marker_defs(prefix)]
    causes = [
        "mass (from density)",
        "grasp pose",
        "material elasticity",
        "sliding friction",
        "grasp closing velocity",
        "finger squeeze",
        "tilt angle of the pour",
    ]
    held = (560, 170)
    body.append(box(20, 8, 190, 26, "box", 8))
    body.append(text(32, 26, "mass density", 12.5))
    body.append(f'<path class="edge" style="stroke-width:1.4" d="M115 36 V 48" marker-end="url(#{prefix}-arrow)"/>')
    for index, name in enumerate(causes):
        y = 52 + index * 36
        highlighted = name in {"sliding friction", "tilt angle of the pour"}
        body.append(box(20, y, 190, 28, "box-accent" if highlighted else "box", 8))
        body.append(text(32, y + 19, name, 12.5, weight="700" if highlighted else "normal"))
        body.append(f'<path class="edge" style="stroke-width:1.4" d="M212 {y + 14} C 360 {y + 14}, 400 {held[1]}, 488 {held[1]}" marker-end="url(#{prefix}-arrow)"/>')
    body.append(box(492, 146, 140, 48, "box-accent", 24))
    body.append(text(562, 175, "cup held?", 14, "middle", weight="800"))
    body.append(f'<path class="edge" d="M634 170 H 690" marker-end="url(#{prefix}-arrow)"/>')
    body.append(box(694, 146, 200, 48, "box", 12))
    body.append(text(794, 166, "StillGrasping", 13.5, "middle", weight="700"))
    body.append(text(794, 184, "watches the fingers", 11.5, "middle", css="muted"))
    body.append(f'<path class="edge" d="M794 196 V 236" marker-end="url(#{prefix}-arrow)"/>')
    body.append(f'<rect x="684" y="240" width="220" height="48" rx="24" style="fill:none;stroke:var(--cut);stroke-width:2.5"/>')
    body.append(text(794, 260, "✗ cup slipped out", 13.5, "middle", weight="800"))
    body.append(text(794, 278, "during PouringAction", 11.5, "middle", css="muted"))
    body.append(text(492, 240, "declared by the actions,", 12, css="muted"))
    body.append(text(492, 257, "read back with this run's", 12, css="muted"))
    body.append(text(492, 274, "values in the diagnosis", 12, css="muted"))
    return svg(910, 310, "The declared causal graph of a held cup while pouring", body)


def main() -> None:
    for name, content in [
        ("graph-zoo.svg", graph_zoo()),
        ("learner-family.svg", learner_family()),
        ("panda-graph.svg", panda_graph()),
        ("pour-graph.svg", pour_graph()),
    ]:
        (OUT / name).write_text(content)
        print("wrote", name)


if __name__ == "__main__":
    main()
