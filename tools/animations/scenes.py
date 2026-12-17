"""
Explainer animations for the site, rendered with Manim Community:

    manim -qm --fps 30 tools/animations/scenes.py SeeingVsDoing DataToAnswer CircuitDo BenchmarkRun

Each scene is a short, silent explainer with on-screen text.
"""

from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    ReplacementTransform,
    UP,
    Arrow,
    Circle,
    Create,
    Cross,
    DashedLine,
    FadeIn,
    FadeOut,
    GrowArrow,
    Indicate,
    LaggedStart,
    Line,
    MathTex,
    RoundedRectangle,
    Scene,
    SurroundingRectangle,
    Text,
    Transform,
    VGroup,
    Write,
    config,
)

BACKGROUND = "#0e1726"
INK = "#efefef"
MUTED = "#9aa7b8"
BLUE = "#338ced"
ORANGE = "#e76624"
AQUA = "#00a888"
RED = "#eb6263"
FONT = "Inter"

config.background_color = BACKGROUND


def label(text: str, size: float = 30, color: str = INK, weight: str = "NORMAL") -> Text:
    return Text(text, font=FONT, font_size=size, color=color, weight=weight)


def node(name: str, position, color: str = BLUE, radius: float = 0.42) -> VGroup:
    circle = Circle(radius=radius, color=color, stroke_width=5).set_fill(color, opacity=0.18)
    circle.move_to(position)
    letter = MathTex(name, color=INK, font_size=46).move_to(circle.get_center())
    return VGroup(circle, letter)


def edge(start: VGroup, end: VGroup, color: str = INK, buff: float = 0.5) -> Arrow:
    return Arrow(
        start[0].get_center(),
        end[0].get_center(),
        buff=buff,
        color=color,
        stroke_width=5,
        max_tip_length_to_length_ratio=0.16,
    )


def caption(text: str) -> Text:
    return label(text, size=26, color=MUTED).to_edge(DOWN, buff=0.45)


class SeeingVsDoing(Scene):
    """Conditioning keeps the confounder's influence; intervening cuts it."""

    def construct(self) -> None:
        title = label("Seeing is not doing", 46, weight="BOLD").to_edge(UP, buff=0.5)
        self.play(Write(title), run_time=1.2)

        z = node("Z", UP * 1.85)
        x = node("X", LEFT * 2.6 + DOWN * 0.45)
        y = node("Y", RIGHT * 2.6 + DOWN * 0.45)
        names = VGroup(
            label("clutter", 24, MUTED).next_to(z, RIGHT, buff=0.3),
            label("grip force", 24, MUTED).next_to(x, DOWN, buff=0.25),
            label("pick succeeds", 24, MUTED).next_to(y, DOWN, buff=0.25),
        )
        zx, zy, xy = edge(z, x), edge(z, y), edge(x, y)
        self.play(LaggedStart(FadeIn(z), FadeIn(x), FadeIn(y), lag_ratio=0.25), FadeIn(names))
        self.play(GrowArrow(zx), GrowArrow(zy), GrowArrow(xy))
        self.wait(0.6)

        seeing = MathTex(r"\text{Seeing: } P(y \mid x)", color=INK, font_size=44).move_to(DOWN * 2.2)
        self.play(Write(seeing))
        backdoor = VGroup(zx.copy().set_color(ORANGE), zy.copy().set_color(ORANGE))
        self.play(Create(backdoor), xy.animate.set_color(BLUE), run_time=1.2)
        note = caption("Firm grips happen in clutter: the answer mixes both effects")
        self.play(FadeIn(note))
        self.wait(2.2)

        doing = MathTex(r"\text{Doing: } P(y \mid do(x))", color=INK, font_size=44).move_to(seeing)
        self.play(FadeOut(note), Transform(seeing, doing), FadeOut(backdoor))
        cut = Cross(VGroup(zx), stroke_color=RED, stroke_width=6).scale(0.35)
        dashed = DashedLine(z[0].get_center(), x[0].get_center(), buff=0.5, color=RED, stroke_width=4, dash_length=0.15)
        self.play(Create(cut), run_time=0.8)
        self.play(ReplacementTransform(zx, dashed), FadeOut(cut))
        ring = Circle(radius=0.56, color=BLUE, stroke_width=4).move_to(x[0].get_center())
        set_label = label("set by the robot", 24, BLUE).next_to(x, LEFT, buff=0.35)
        self.play(Create(ring), FadeIn(set_label))
        note = caption("The robot sets X itself, whatever the clutter: the arrow from Z is cut")
        self.play(FadeIn(note))
        self.wait(2.2)

        formula = MathTex(
            r"P(y \mid do(x)) \;=\; \sum_z P(y \mid x, z)\, P(z)", color=INK, font_size=46
        ).move_to(seeing)
        self.play(FadeOut(note), Transform(seeing, formula))
        box = SurroundingRectangle(formula, color=BLUE, buff=0.18, corner_radius=0.12)
        self.play(Create(box))
        note = caption("Adjust for Z: weigh each clutter level by P(z), not by P(z | x)")
        self.play(FadeIn(note))
        self.wait(3.5)
        self.play(*[FadeOut(mobject) for mobject in self.mobjects])


class DataToAnswer(Scene):
    """Rows of data, a learned graph, an adjustment set and a circuit's exact answer."""

    def construct(self) -> None:
        steps = VGroup(
            label("1  data", 28, MUTED),
            label("2  learn the graph", 28, MUTED),
            label("3  identify", 28, MUTED),
            label("4  causal circuit", 28, MUTED),
        ).arrange(RIGHT, buff=0.9).to_edge(UP, buff=0.45)
        self.play(FadeIn(steps))

        header = VGroup(*[MathTex(name, color=BLUE, font_size=40) for name in "ZXY"]).arrange(RIGHT, buff=0.8)
        rows = VGroup(
            *[
                VGroup(*[MathTex(value, color=INK, font_size=34) for value in row]).arrange(RIGHT, buff=0.82)
                for row in [("1", "1", "1"), ("1", "1", "0"), ("0", "0", "1"), ("1", "0", "0"), ("0", "1", "1"), ("0", "0", "0")]
            ]
        ).arrange(DOWN, buff=0.22)
        table = VGroup(header, rows).arrange(DOWN, buff=0.3).move_to(LEFT * 4.4 + DOWN * 0.3)
        self.play(steps[0].animate.set_color(INK), FadeIn(header), LaggedStart(*[FadeIn(row) for row in rows], lag_ratio=0.15))
        self.wait(0.6)

        z = node("Z", UP * 0.9 + RIGHT * 0.2, radius=0.38)
        x = node("X", LEFT * 1.4 + DOWN * 1.5, radius=0.38)
        y = node("Y", RIGHT * 1.8 + DOWN * 1.5, radius=0.38)
        self.play(steps[0].animate.set_color(MUTED), steps[1].animate.set_color(INK))
        self.play(FadeIn(z), FadeIn(x), FadeIn(y))
        zx, zy, xy = edge(z, x, buff=0.45), edge(z, y, buff=0.45), edge(x, y, buff=0.45)
        self.play(LaggedStart(GrowArrow(zx), GrowArrow(zy), GrowArrow(xy), lag_ratio=0.4), run_time=1.6)
        note = caption("Which variables depend on which, tested on the rows")
        self.play(FadeIn(note))
        self.wait(1.4)

        self.play(steps[1].animate.set_color(MUTED), steps[2].animate.set_color(INK), FadeOut(note))
        adjust = SurroundingRectangle(z, color=ORANGE, buff=0.12, corner_radius=0.15)
        adjust_label = MathTex(r"\text{adjust for } \{Z\}", color=ORANGE, font_size=36).next_to(z, RIGHT, buff=0.4)
        self.play(Create(adjust), Write(adjust_label))
        note = caption("Z opens a back-door path into X: it must be in the adjustment set")
        self.play(FadeIn(note), Indicate(zx, color=ORANGE), Indicate(zy, color=ORANGE))
        self.wait(1.6)

        self.play(steps[2].animate.set_color(MUTED), steps[3].animate.set_color(INK), FadeOut(note))
        graph = VGroup(z, x, y, zx, zy, xy, adjust, adjust_label)
        self.play(graph.animate.scale(0.6).move_to(LEFT * 0.6 + UP * 0.2), FadeOut(table))
        root = label("+", 40, INK, "BOLD")
        root_circle = Circle(radius=0.33, color=BLUE, stroke_width=4).set_fill(BLUE, opacity=0.2)
        root_group = VGroup(root_circle, root).move_to(RIGHT * 3.9 + UP * 0.8)
        products = VGroup(
            *[
                VGroup(Circle(radius=0.28, color=MUTED, stroke_width=3), label("×", 30)).move_to(RIGHT * position + DOWN * 0.5)
                for position in (2.9, 4.9)
            ]
        )
        for product in products:
            product[1].move_to(product[0].get_center())
        wires = VGroup(*[Line(root_circle.get_bottom(), product[0].get_top(), color=MUTED, stroke_width=3) for product in products])
        self.play(FadeIn(root_group), Create(wires), FadeIn(products))
        answer = MathTex(r"P(y \mid do(x))", color=BLUE, font_size=50).next_to(products, DOWN, buff=0.7)
        self.play(Indicate(products[1], color=BLUE), Write(answer))
        note = caption("One pass through the circuit: exact, no sampling")
        self.play(FadeIn(note))
        self.wait(2.6)
        self.play(*[FadeOut(mobject) for mobject in self.mobjects])


class CircuitDo(Scene):
    """How an intervention runs inside a support-deterministic circuit."""

    def construct(self) -> None:
        title = label("do(X) inside a circuit", 42, weight="BOLD").to_edge(UP, buff=0.45)
        self.play(Write(title))

        root = VGroup(Circle(radius=0.38, color=BLUE, stroke_width=5).set_fill(BLUE, opacity=0.2), label("+", 44, weight="BOLD"))
        root.move_to(UP * 1.5)
        products, leaves, wires = VGroup(), VGroup(), VGroup()
        regions = [r"X \le 0.5", r"X > 0.5"]
        for index, side in enumerate((-1, 1)):
            product = VGroup(Circle(radius=0.32, color=MUTED, stroke_width=4), label("×", 34))
            product.move_to(RIGHT * 3.2 * side + DOWN * 0.1)
            products.add(product)
            wires.add(Line(root[0].get_bottom(), product[0].get_top(), color=MUTED, stroke_width=3))
            row = VGroup()
            for offset, text, color in ((-1.35, regions[index], BLUE), (0, r"Z", MUTED), (1.25, r"Y", MUTED)):
                box = RoundedRectangle(width=1.7 if offset < 0 else 1.0, height=0.7, corner_radius=0.15, color=color, stroke_width=3)
                box.move_to(product.get_center() + DOWN * 1.6 + RIGHT * offset)
                row.add(VGroup(box, MathTex(text, color=INK, font_size=32).move_to(box)))
                wires.add(Line(product[0].get_bottom(), box.get_top(), color=MUTED, stroke_width=2))
            leaves.add(row)
        weights = VGroup(
            MathTex("0.4", color=MUTED, font_size=30).move_to(LEFT * 1.9 + UP * 0.95),
            MathTex("0.6", color=MUTED, font_size=30).move_to(RIGHT * 1.9 + UP * 0.95),
        )
        self.play(FadeIn(root), Create(wires), FadeIn(products), FadeIn(leaves), FadeIn(weights), run_time=1.6)
        note = caption("Each branch holds one region of the cause X: the circuit is support-deterministic")
        self.play(FadeIn(note))
        self.wait(2.0)

        self.play(FadeOut(note))
        step_1 = caption("1  do(X > 0.5): keep the branch whose region holds the value")
        self.play(FadeIn(step_1), VGroup(products[0], leaves[0]).animate.set_opacity(0.25), Indicate(leaves[1][0], color=BLUE))
        self.wait(1.6)

        z_leaf = leaves[1][1]
        reweighted = MathTex(r"P(z)", color=ORANGE, font_size=30).move_to(z_leaf[1])
        before = MathTex(r"P(z \mid x)", color=MUTED, font_size=28).next_to(z_leaf, DOWN, buff=0.3)
        step_2 = caption("2  weigh the adjustment set Z by P(z), not P(z | x): that cuts Z → X")
        self.play(FadeOut(step_1), FadeIn(step_2), FadeIn(before))
        self.play(Transform(z_leaf[1], reweighted), z_leaf[0].animate.set_color(ORANGE), FadeOut(before))
        self.wait(1.6)

        step_3 = caption("3  the result is a new circuit over Y: any question about the effect is one pass")
        answer = MathTex(r"P(y \mid do(X > 0.5))", color=BLUE, font_size=44).next_to(leaves[1], DOWN, buff=0.55).shift(LEFT * 1.5)
        self.play(FadeOut(step_2), FadeIn(step_3), Indicate(leaves[1][2], color=BLUE))
        self.play(Write(answer))
        self.wait(2.8)
        self.play(*[FadeOut(mobject) for mobject in self.mobjects])


class BenchmarkRun(Scene):
    """One benchmark run: true graph, a hidden node, a learned graph, scored against the truth."""

    def construct(self) -> None:
        title = label("One benchmark run", 42, weight="BOLD").to_edge(UP, buff=0.45)
        self.play(Write(title))
        layout = {
            "A": LEFT * 1.2 + UP * 1.4,
            "B": RIGHT * 1.2 + UP * 1.4,
            "C": LEFT * 2.2 + UP * 0.0,
            "H": ORIGIN + UP * 0.2,
            "D": RIGHT * 2.2 + UP * 0.0,
            "E": LEFT * 1.2 + DOWN * 1.4,
            "F": RIGHT * 1.2 + DOWN * 1.4,
        }
        true_edges = [("A", "C"), ("B", "D"), ("C", "E"), ("D", "F"), ("H", "E"), ("H", "F")]

        def build(shift, color):
            nodes = {name: node(name, position + shift, color=color, radius=0.32) for name, position in layout.items()}
            return nodes

        truth = build(LEFT * 3.6 + DOWN * 0.3, BLUE)
        truth_edges = {pair: edge(truth[pair[0]], truth[pair[1]], buff=0.38) for pair in true_edges}
        truth_label = label("true graph", 28, MUTED).next_to(VGroup(*truth.values()), UP, buff=0.3)
        self.play(FadeIn(truth_label), LaggedStart(*[FadeIn(mobject) for mobject in truth.values()], lag_ratio=0.08))
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in truth_edges.values()], lag_ratio=0.1), run_time=1.4)
        note = caption("Drawn at random, or a real network; its data are sampled from known mechanisms")
        self.play(FadeIn(note))
        self.wait(1.2)

        hidden = truth["H"]
        dashed = Circle(radius=0.32, color=MUTED, stroke_width=4).move_to(hidden[0].get_center())
        dashed.set_stroke(opacity=0.6)
        self.play(FadeOut(note), Transform(hidden[0], dashed), hidden[1].animate.set_color(MUTED))
        note = caption("Hide a node: a common cause the learner never sees")
        self.play(FadeIn(note))
        self.wait(1.4)

        learned = build(RIGHT * 3.6 + DOWN * 0.3, AQUA)
        learned.pop("H")
        learned_label = label("learned graph", 28, MUTED).next_to(VGroup(*learned.values()), UP, buff=0.3)
        self.play(FadeOut(note), FadeIn(learned_label), LaggedStart(*[FadeIn(mobject) for mobject in learned.values()], lag_ratio=0.08))
        correct = [("A", "C"), ("B", "D"), ("C", "E"), ("D", "F")]
        arrows = [edge(learned[a], learned[b], color=INK, buff=0.38) for a, b in correct]
        bidirected = Arrow(learned["E"][0].get_center(), learned["F"][0].get_center(), buff=0.38, color=AQUA, stroke_width=5)
        bidirected.add_tip(at_start=True)
        false_edge = edge(learned["C"], learned["F"], color=ORANGE, buff=0.38)
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in arrows], lag_ratio=0.15))
        self.play(Create(bidirected))
        note = caption("E ↔ F: the learner marks a hidden common cause instead of a false edge")
        self.play(FadeIn(note))
        self.wait(1.6)
        self.play(FadeOut(note), GrowArrow(false_edge))
        note = caption("Scored against the truth: one false edge (orange), and every adjustment set it picks")
        self.play(FadeIn(note))
        self.wait(1.6)

        scores = VGroup(
            label("adjacency F1", 26, INK),
            label("arrowhead F1", 26, INK),
            label("valid / wrong answers", 26, INK),
            label("error of P(y | do(x))", 26, INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        panel = VGroup(SurroundingRectangle(scores, color=BLUE, buff=0.3, corner_radius=0.15), scores)
        self.play(*[FadeOut(mobject) for mobject in self.mobjects if mobject is not title], FadeIn(panel.move_to(ORIGIN)))
        total = label("× 33,730 runs · 25 learner setups · the same datasets for all", 30, BLUE).next_to(panel, DOWN, buff=0.6)
        self.play(Write(total))
        self.wait(3.0)
        self.play(*[FadeOut(mobject) for mobject in self.mobjects])
