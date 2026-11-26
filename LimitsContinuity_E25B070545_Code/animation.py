"""
M3 Animation Video Project — Limits and Continuity
Student : Satya Prakash | URN : E25B070545 | Batch : Hopper | Lab : Debugger

Learning objective:
  By the end of this video, the viewer will be able to explain the difference
  between the limit of f(x) as x -> a and the value f(a), and use the
  three-condition test to decide whether a function is continuous at a point.

Six scenes follow the storyboard structure from the project brief:
  Scene1_Hook, Scene2_Concept, Scene3_Intuition,
  Scene4_WorkedExample, Scene5_Interpretation, Scene6_Summary

The video has no audio. Each scene pauses for as long as it takes to read
the matching section of script.md aloud, so a voice-over can be recorded
over the finished video.

Render (1080p, 30 fps), from this folder:
  manim -r 1920,1080 --frame_rate 30 animation.py Scene1_Hook Scene2_Concept \
        Scene3_Intuition Scene4_WorkedExample Scene5_Interpretation Scene6_Summary
(see build.sh for rendering plus joining into one MP4)

Uses only Text/MarkupText (no LaTeX installation needed).
"""

from manim import *

# ---------------------------------------------------------------- style ----
FONT = "Avenir Next"          # body text
MFONT = "STIX Two Text"       # math text
BG = "#101418"
C_F = BLUE_C                  # the function / graph
C_L = YELLOW                  # the limit L
C_VAL = RED_C                 # the function value f(a)
C_OK = GREEN_C                # continuity / success
C_DIM = GREY_B

config.background_color = BG

STUDENT = dict(name="Satya Prakash", urn="E25B070545", batch="Hopper", lab="Debugger")

# Pacing: about 2.8 spoken words per second (~170 words per minute).
WORDS_PER_SEC = 2.8


def T(s, size=34, color=WHITE, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


def M(markup, size=40, color=WHITE):
    """Math in a serif font. Pango markup: <i>x</i>, x<sup>2</sup>, a<sub>n</sub>."""
    return MarkupText(markup, font=MFONT, font_size=size, color=color)


def Frac(num, den, size=40, color=WHITE):
    n, d = M(num, size, color), M(den, size, color)
    w = max(n.width, d.width) + 0.2
    bar = Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=2.5, color=color)
    n.next_to(bar, UP, buff=0.1)
    d.next_to(bar, DOWN, buff=0.1)
    return VGroup(n, bar, d)


def Lim(sub, size=40, color=WHITE):
    """'lim' with the approach written underneath, e.g. Lim('<i>x</i> → 2')."""
    word = M("lim", size, color)
    below = M(sub, int(size * 0.55), color).next_to(word, DOWN, buff=0.06)
    return VGroup(word, below)


def hole(point, color=C_F, r=0.09):
    return Circle(radius=r, color=color, stroke_width=4).set_fill(BG, 1).move_to(point)


def axis_numbers(ax, xs, ys, size=22):
    g = VGroup()
    for x in xs:
        g.add(T(str(x), size, C_DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.15))
    for y in ys:
        g.add(T(str(y), size, C_DIM).next_to(ax.c2p(0, y), LEFT, buff=0.15))
    return g


def scene_tag(n, title):
    return T(f"{n} · {title}", 22, C_DIM).to_corner(UL, buff=0.35)


class PacedScene(Scene):
    """beat(text) starts a narration segment; sync() waits until it has had time to be read."""

    def beat(self, text, gap=0.4):
        self.sync()
        self._end = self.renderer.time + len(text.split()) / WORDS_PER_SEC + gap

    def sync(self):
        rem = getattr(self, "_end", 0) - self.renderer.time
        if rem > 0.02:
            self.wait(rem)


# The narration (identical to script.md); used only to time each segment.
N = {
    "1a": "Hello! I am Satya Prakash, URN E25B070545, from batch Hopper, lab Debugger. In this video, we explore limits and continuity.",
    "1b": "Let's start with a puzzle. Consider the function f of x equals x squared minus 4, divided by x minus 2.",
    "1c": "What is f of 2? Plug it in: the top becomes 4 minus 4, which is zero, and the bottom becomes 2 minus 2, also zero. Zero over zero is undefined. So f of 2 does not exist.",
    "1d": "And yet, when we draw the graph, it looks like an ordinary straight line, with a single missing point, a hole, at x equals 2. The function clearly seems to be heading somewhere. Where? And does it matter that the point itself is missing? Answering this is exactly what limits and continuity are about.",
    "2a": "First, notation. f is a function, a is the input point we approach, and L is a real number. We write: the limit as x approaches a of f of x equals L.",
    "2b": "In words: as x gets closer and closer to a, from both sides, but never actually equal to a, the outputs f of x get as close as we like to L.",
    "2c": "Precisely: for every epsilon greater than zero, there is a delta greater than zero, such that whenever x is within delta of a, but not equal to a, f of x is within epsilon of L.",
    "2d": "Notice the condition x not equal to a. The limit only looks at the neighbourhood of a. It completely ignores what happens exactly at a.",
    "2e": "Continuity is where the two meet. f is continuous at a when three conditions hold. One: f of a is defined. Two: the limit as x approaches a exists. Three: the limit equals f of a.",
    "2f": "Our goal: by the end of this video, you will be able to tell the difference between a limit and a function value, and use this three step test to check continuity.",
    "3a": "Back to our function with the hole at x equals 2. Let's walk towards the hole from the left. At x equals 1.9, f is 3.9. At 1.99, f is 3.99. At 1.999, f is 3.999.",
    "3b": "Now from the right. At 2.1, f is 4.1. At 2.01, 4.01. At 2.001, 4.001.",
    "3c": "From both sides, the outputs close in on the same height: 4. So the limit as x approaches 2 is 4, even though f of 2 itself is undefined.",
    "3d": "Here is the epsilon delta idea in pictures. The yellow band is a tolerance of epsilon around 4. The green window is a delta neighbourhood around 2. Inside the green window, the graph stays inside the yellow band.",
    "3e": "Make the band thinner, and we can still shrink the window to keep the graph inside. Because this works for every epsilon, no matter how small, the limit is truly 4.",
    "4a": "Now a worked example. Define f of x as x squared minus 4 over x minus 2 when x is not 2, and f of 2 equals 1. Is f continuous at x equals 2? Let's apply the three step test.",
    "4b": "Step one. Is f of 2 defined? Yes. By the second rule, f of 2 equals 1.",
    "4c": "Step two. Does the limit exist? For x not equal to 2, factor the numerator: x squared minus 4 is x minus 2 times x plus 2. Since x is not 2, x minus 2 is not zero, so we may cancel it. That leaves x plus 2.",
    "4d": "As x approaches 2 from the left, x plus 2 approaches 4. From the right, it also approaches 4. The left and right limits agree, so the limit exists and equals 4.",
    "4e": "Step three. Compare. The limit is 4, but f of 2 is 1. Four is not equal to one, so the third condition fails. f is not continuous at x equals 2.",
    "4f": "Notice how the cancellation step needed x not equal to 2. That is exactly the limit's rule of ignoring the point itself.",
    "5a": "What do these numbers mean on the graph? The limit, 4, is the height of the hole: where the curve is heading. The value f of 2 equals 1 is where the point actually sits.",
    "5b": "The discontinuity is this gap between where the graph is going and where the point is. To fix it, redefine f of 2 to be 4. The point moves up, fills the hole, and now the limit equals the function value. The function becomes continuous, and you can trace the graph without lifting your pencil.",
    "5c": "This is called a removable discontinuity, because one value fixes it. Other discontinuities cannot be fixed this way. In a jump discontinuity, the left and right limits are different, so the limit does not exist. In an infinite discontinuity, like one over x at zero, the function grows without bound.",
    "5d": "In every case, the test is the same: check f of a, check the limit, and compare.",
    "6a": "Let's recap three key takeaways. One: a limit describes where f of x is heading as x approaches a, not the value at a. Two: a limit exists only when the left and right limits agree. Three: f is continuous at a exactly when f of a is defined, the limit exists, and the two are equal.",
    "6b": "Thanks for watching! References, credits and the AI disclosure are on screen.",
}

F_NUM = "<i>x</i><sup>2</sup> − 4"
F_DEN = "<i>x</i> − 2"


# ======================================================= Scene 1: Hook ====
class Scene1_Hook(PacedScene):
    def construct(self):
        # ---- Opening frame: title, concept, student details
        title = T("Limits and Continuity", 72, WHITE, weight=BOLD)
        concept = T("Concept: the limit of f(x) as x → a  vs.  the value f(a)", 30, C_L)
        course = T("M3 · Linear Algebra and Calculus · Animation Video Project", 24, C_DIM)
        info = VGroup(
            T(f"Name: {STUDENT['name']}", 30),
            T(f"URN: {STUDENT['urn']}", 30),
            T(f"Batch: {STUDENT['batch']}", 30),
            T(f"Lab: {STUDENT['lab']}", 30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        box = SurroundingRectangle(info, color=C_F, buff=0.3, corner_radius=0.15)
        card = VGroup(title, concept, course, VGroup(box, info)).arrange(DOWN, buff=0.45)

        self.beat(N["1a"])
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(concept, shift=UP * 0.2), FadeIn(course))
        self.play(Create(box), FadeIn(info, lag_ratio=0.2))
        self.sync()
        self.play(FadeOut(card))

        # ---- The puzzle
        self.add(scene_tag(1, "Hook"))
        f_lhs = M("<i>f</i>(<i>x</i>) =", 48)
        f_frac = Frac(F_NUM, F_DEN, 48)
        f_def = VGroup(f_lhs, f_frac).arrange(RIGHT, buff=0.25).move_to(UP * 1.5)
        self.beat(N["1b"])
        self.play(Write(f_def), run_time=2)
        self.sync()

        self.beat(N["1c"])
        q = M("<i>f</i>(2) = ?", 44, C_VAL).next_to(f_def, DOWN, buff=0.8)
        self.play(FadeIn(q))
        sub = VGroup(M("<i>f</i>(2) =", 44), Frac("2<sup>2</sup> − 4", "2 − 2", 44)).arrange(RIGHT, buff=0.25)
        sub.move_to(q)
        self.play(TransformMatchingShapes(q, sub))
        self.wait(0.6)
        zero = VGroup(M("<i>f</i>(2) =", 44), Frac("0", "0", 44)).arrange(RIGHT, buff=0.25).move_to(sub)
        self.play(ReplacementTransform(sub, zero))
        undef = T("undefined!", 40, C_VAL).next_to(zero, RIGHT, buff=0.5)
        self.play(Write(undef))
        self.sync()

        # ---- Graph with a hole
        self.beat(N["1d"])
        self.play(FadeOut(zero), FadeOut(undef), f_def.animate.scale(0.7).to_corner(UR, buff=0.5))
        ax = Axes(x_range=[-1, 5, 1], y_range=[-1, 7, 1], x_length=7.5, y_length=5.6,
                  axis_config={"color": C_DIM, "include_tip": True}).shift(LEFT * 1.6 + DOWN * 0.4)
        labels = ax.get_axis_labels(M("<i>x</i>", 32), M("<i>y</i>", 32))
        nums = axis_numbers(ax, [1, 2, 3, 4], [2, 4, 6])
        self.play(Create(ax), FadeIn(labels), FadeIn(nums))
        graph = ax.plot(lambda x: x + 2, x_range=[-0.8, 4.6], color=C_F, stroke_width=5)
        h = hole(ax.c2p(2, 4))
        self.play(Create(graph), run_time=2)
        self.play(FadeIn(h, scale=2))
        arrow = Arrow(ax.c2p(3.3, 5.9), ax.c2p(2.12, 4.12), color=C_L, buff=0.05)
        qm = T("Where is f heading?", 28, C_L).next_to(arrow.get_start(), UR, buff=0.1)
        self.play(GrowArrow(arrow), Write(qm))
        self.play(Indicate(h, color=C_L, scale_factor=1.8))
        self.sync()
        self.play(*[FadeOut(m) for m in self.mobjects])


# ==================================================== Scene 2: Concept ====
class Scene2_Concept(PacedScene):
    def construct(self):
        self.add(scene_tag(2, "Concept Introduction"))
        heading = T("What is a limit?", 48, weight=BOLD).to_edge(UP, buff=0.7)
        self.play(Write(heading))

        lim = Lim("<i>x</i> → <i>a</i>", 64)
        body = M("<i>f</i>(<i>x</i>)  =  ", 64)
        L = M("<i>L</i>", 64, C_L)
        stmt = VGroup(lim, body, L).arrange(RIGHT, buff=0.25).move_to(UP * 1.2)
        body[0][0].set_color(C_F)  # the letter f

        self.beat(N["2a"])
        self.play(Write(stmt), run_time=2)
        notes = VGroup(
            T("f : the function", 26, C_F),
            T("a : the input point x approaches", 26),
            T("L : a real number — the limit", 26, C_L),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(stmt, DOWN, buff=0.6)
        self.play(FadeIn(notes, lag_ratio=0.4), run_time=2)
        self.sync()

        self.beat(N["2b"])
        words = T("As x gets closer to a (from both sides, x ≠ a),\n"
                  "f(x) gets as close as we like to L.", 32).next_to(stmt, DOWN, buff=0.6)
        self.play(FadeOut(notes), FadeIn(words, shift=UP * 0.2))
        self.sync()

        self.beat(N["2c"])
        formal = VGroup(
            M("For every  ε > 0  there is a  δ > 0  such that", 36),
            VGroup(
                M("0 &lt; |<i>x</i> − <i>a</i>|", 40),
                M("&lt; δ   ⟹   |<i>f</i>(<i>x</i>) − <i>L</i>| &lt; ε", 40),
            ).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, buff=0.35).next_to(stmt, DOWN, buff=0.8)
        self.play(FadeOut(words), Write(formal), run_time=3)
        self.sync()

        self.beat(N["2d"])
        key = formal[1][0]
        rect = SurroundingRectangle(key, color=C_VAL, buff=0.1)
        note = T("this means x ≠ a : the value at a is ignored!", 28, C_VAL).next_to(formal, DOWN, buff=0.45)
        self.play(Create(rect), Write(note))
        self.sync()
        self.play(*[FadeOut(m) for m in [heading, stmt, formal, rect, note]])

        # ---- Continuity definition
        self.beat(N["2e"])
        h2 = T("Continuity at a point", 48, weight=BOLD).to_edge(UP, buff=0.7)
        intro = M("<i>f</i>  is continuous at  <i>x</i> = <i>a</i>  when:", 38).next_to(h2, DOWN, buff=0.6)
        c1 = M("①   <i>f</i>(<i>a</i>) is defined", 40, C_VAL)
        c2 = VGroup(M("②  ", 40, C_L), Lim("<i>x</i> → <i>a</i>", 40, C_L),
                    M("<i>f</i>(<i>x</i>)  exists", 40, C_L)).arrange(RIGHT, buff=0.15)
        c3 = VGroup(M("③  ", 40, C_OK), Lim("<i>x</i> → <i>a</i>", 40, C_OK),
                    M("<i>f</i>(<i>x</i>)  =  <i>f</i>(<i>a</i>)", 40, C_OK)).arrange(RIGHT, buff=0.15)
        conds = VGroup(c1, c2, c3).arrange(DOWN, aligned_edge=LEFT, buff=0.45).next_to(intro, DOWN, buff=0.6)
        self.play(Write(h2), FadeIn(intro))
        for c in conds:
            self.play(FadeIn(c, shift=RIGHT * 0.3), run_time=1.2)
            self.wait(1.2)
        self.sync()

        self.beat(N["2f"])
        goal = T("Learning goal: distinguish  lim f(x)  from  f(a),\n"
                 "and use the 3-step test to check continuity.", 30, WHITE)
        gbox = SurroundingRectangle(goal, color=C_OK, buff=0.25, corner_radius=0.12)
        VGroup(goal, gbox).to_edge(DOWN, buff=0.4)
        self.play(Create(gbox), FadeIn(goal))
        self.sync()
        self.play(*[FadeOut(m) for m in self.mobjects])


# ================================================== Scene 3: Intuition ====
class Scene3_Intuition(PacedScene):
    def construct(self):
        self.add(scene_tag(3, "Visual Intuition"))
        ax = Axes(x_range=[0, 4.5, 1], y_range=[0, 7, 1], x_length=7, y_length=5.8,
                  axis_config={"color": C_DIM}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        nums = axis_numbers(ax, [1, 2, 3, 4], [2, 4, 6])
        labels = ax.get_axis_labels(M("<i>x</i>", 30), M("<i>y</i>", 30))
        graph = ax.plot(lambda x: x + 2, x_range=[0, 4.3], color=C_F, stroke_width=5)
        h = hole(ax.c2p(2, 4))
        fdef = VGroup(M("<i>f</i>(<i>x</i>) =", 34), Frac(F_NUM, F_DEN, 34)).arrange(RIGHT, buff=0.2)
        fdef.to_corner(UR, buff=0.5)
        self.play(Create(ax), FadeIn(nums), FadeIn(labels), FadeIn(fdef))
        self.play(Create(graph), FadeIn(h))

        # Table of values on the right
        head = VGroup(M("<i>x</i>", 34), M("<i>f</i>(<i>x</i>)", 34)).arrange(RIGHT, buff=1.4)
        head.next_to(fdef, DOWN, buff=0.6).shift(LEFT * 0.2)
        hline = Line(head.get_left() + LEFT * 0.3, head.get_right() + RIGHT * 0.3, color=C_DIM)
        hline.next_to(head, DOWN, buff=0.12)
        self.play(FadeIn(head), Create(hline))
        rows = VGroup()

        def add_row(xs, ys, color):
            r = VGroup(T(xs, 28, color), T(ys, 28, color))
            r[0].move_to([head[0].get_x(), 0, 0])
            r[1].move_to([head[1].get_x(), 0, 0])
            anchor = rows[-1] if len(rows) else hline
            r.set_y(anchor.get_y() - 0.5)
            rows.add(r)
            return r

        def walker(start, color):
            xt = ValueTracker(start)
            dot = always_redraw(lambda: Dot(ax.c2p(xt.get_value(), xt.get_value() + 2), color=color, radius=0.09))
            xdot = always_redraw(lambda: Dot(ax.c2p(xt.get_value(), 0), color=color, radius=0.07))
            ydot = always_redraw(lambda: Dot(ax.c2p(0, xt.get_value() + 2), color=color, radius=0.07))
            vline = always_redraw(lambda: DashedLine(ax.c2p(xt.get_value(), 0),
                                                     ax.c2p(xt.get_value(), xt.get_value() + 2),
                                                     color=color, stroke_width=2))
            hl = always_redraw(lambda: DashedLine(ax.c2p(0, xt.get_value() + 2),
                                                  ax.c2p(xt.get_value(), xt.get_value() + 2),
                                                  color=color, stroke_width=2))
            return xt, VGroup(vline, hl, dot, xdot, ydot)

        # From the left
        self.beat(N["3a"])
        xl, gl = walker(0.6, ORANGE)
        self.play(FadeIn(gl))
        for xv, yv in [("1.9", "3.9"), ("1.99", "3.99"), ("1.999", "3.999")]:
            self.play(xl.animate.set_value(float(xv)), run_time=1.6)
            self.play(FadeIn(add_row(xv, yv, ORANGE), shift=LEFT * 0.2), run_time=0.6)
            self.wait(0.5)
        self.sync()

        # From the right
        self.beat(N["3b"])
        xr, gr = walker(3.6, TEAL)
        self.play(FadeIn(gr))
        for xv, yv in [("2.1", "4.1"), ("2.01", "4.01"), ("2.001", "4.001")]:
            self.play(xr.animate.set_value(float(xv)), run_time=1.3)
            self.play(FadeIn(add_row(xv, yv, TEAL), shift=LEFT * 0.2), run_time=0.5)
        self.sync()

        # Conclusion
        self.beat(N["3c"])
        y4 = DashedLine(ax.c2p(0, 4), ax.c2p(4.3, 4), color=C_L, stroke_width=3)
        res = VGroup(Lim("<i>x</i> → 2", 38, C_L), M("<i>f</i>(<i>x</i>) = 4", 38, C_L)).arrange(RIGHT, buff=0.15)
        res2 = M("but  <i>f</i>(2)  is undefined", 32, C_VAL)
        concl = VGroup(res, res2).arrange(DOWN, buff=0.25).next_to(rows, DOWN, buff=0.5)
        self.play(Create(y4), Indicate(h, color=C_L, scale_factor=1.6))
        self.play(Write(res))
        self.play(FadeIn(res2))
        self.sync()

        # ---- epsilon-delta picture
        self.play(FadeOut(VGroup(gl, gr, rows, head, hline, concl, y4)))
        eps = ValueTracker(1.0)
        band = always_redraw(lambda: Rectangle(
            width=ax.c2p(4.4, 0)[0] - ax.c2p(0, 0)[0],
            height=ax.c2p(0, 4 + eps.get_value())[1] - ax.c2p(0, 4 - eps.get_value())[1],
            stroke_width=0, fill_color=C_L, fill_opacity=0.22,
        ).move_to(ax.c2p(2.2, 4)))
        window = always_redraw(lambda: Rectangle(
            width=ax.c2p(2 + eps.get_value(), 0)[0] - ax.c2p(2 - eps.get_value(), 0)[0],
            height=ax.c2p(0, 7)[1] - ax.c2p(0, 0)[1],
            stroke_width=0, fill_color=C_OK, fill_opacity=0.22,
        ).move_to(ax.c2p(2, 3.5)))
        inside = always_redraw(lambda: ax.plot(
            lambda x: x + 2, x_range=[2 - eps.get_value() * 0.98, 2 + eps.get_value() * 0.98],
            color=C_OK, stroke_width=9))
        hole_top = always_redraw(lambda: hole(ax.c2p(2, 4)))
        readout = always_redraw(lambda: VGroup(
            M(f"ε = {eps.get_value():.2f}", 36, C_L),
            M(f"δ = {eps.get_value():.2f}", 36, C_OK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(fdef, DOWN, buff=1.0))
        rule = T("(here δ = ε works,\n since f(x) − 4 = x − 2)", 24, C_DIM)

        self.beat(N["3d"])
        self.play(FadeIn(band))
        self.play(FadeIn(window))
        self.add(inside, hole_top)
        self.play(FadeIn(readout))
        rule.next_to(readout, DOWN, buff=0.4)
        self.play(FadeIn(rule))
        self.sync()

        self.beat(N["3e"])
        self.play(eps.animate.set_value(0.5), run_time=2.5)
        self.wait(0.5)
        self.play(eps.animate.set_value(0.2), run_time=2.5)
        self.wait(0.5)
        self.play(eps.animate.set_value(0.08), run_time=2)
        self.sync()
        self.play(*[FadeOut(m) for m in self.mobjects])


# ============================================ Scene 4: Worked Example ====
class Scene4_WorkedExample(PacedScene):
    def construct(self):
        self.add(scene_tag(4, "Worked Example"))
        # Piecewise definition
        lhs = M("<i>f</i>(<i>x</i>) =", 40)
        case1 = VGroup(Frac(F_NUM, F_DEN, 36), M(",   <i>x</i> ≠ 2", 36)).arrange(RIGHT, buff=0.2)
        case2 = VGroup(M("1", 36), M(",   <i>x</i> = 2", 36)).arrange(RIGHT, buff=0.2)
        cases = VGroup(case1, case2).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        case2[1].align_to(case1[1], LEFT)
        brace = Brace(cases, LEFT, buff=0.15)
        pw = VGroup(lhs, brace, cases)
        lhs.next_to(brace, LEFT, buff=0.15)
        pw.to_corner(UL, buff=0.6).shift(DOWN * 0.35)
        question = M("Is  <i>f</i>  continuous at  <i>x</i> = 2 ?", 36, C_L).next_to(pw, RIGHT, buff=1.0)

        # Checklist on the right
        checks = VGroup(
            M("①  <i>f</i>(2) defined?", 30, C_VAL),
            M("②  limit exists?", 30, C_L),
            M("③  limit = <i>f</i>(2)?", 30, C_OK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).to_edge(RIGHT, buff=0.9).shift(DOWN * 0.8)
        cbox = SurroundingRectangle(checks, color=C_DIM, buff=0.3, corner_radius=0.1)

        self.beat(N["4a"])
        self.play(Write(pw), run_time=2.5)
        self.play(FadeIn(question))
        self.play(Create(cbox), FadeIn(checks, lag_ratio=0.3))
        self.sync()
        self.play(FadeOut(question))

        work_anchor = LEFT * 2.6 + DOWN * 0.4

        def mark(i, ok):
            s = T("✓" if ok else "✗", 36, C_OK if ok else C_VAL).next_to(checks[i], RIGHT, buff=0.3)
            return s

        # Step 1
        self.beat(N["4b"])
        s1t = T("Step 1:  is f(2) defined?", 32, C_VAL)
        s1 = M("<i>x</i> = 2  uses the 2nd rule   ⟹   <i>f</i>(2) = 1", 36)
        step1 = VGroup(s1t, s1).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(work_anchor)
        self.play(FadeIn(s1t))
        self.play(Indicate(case2, color=C_VAL), Write(s1))
        self.play(FadeIn(mark(0, True), scale=1.5))
        self.sync()
        self.play(FadeOut(step1))

        # Step 2 — algebra
        self.beat(N["4c"])
        s2t = T("Step 2:  does the limit exist?  (x ≠ 2)", 32, C_L)
        a1 = Frac(F_NUM, F_DEN, 38)
        eq = M("=", 38)
        a2 = Frac("(<i>x</i> − 2)(<i>x</i> + 2)", "<i>x</i> − 2", 38)
        row = VGroup(a1, eq, a2).arrange(RIGHT, buff=0.3)
        step2 = VGroup(s2t, row).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(work_anchor + UP * 0.6)
        self.play(FadeIn(s2t))
        self.play(Write(a1))
        self.play(Write(eq), TransformFromCopy(a1, a2), run_time=1.5)
        self.wait(1.5)
        # cancel the common factor (x − 2): numerator chars 0..5 "(x−2)" and the whole denominator
        num_factor = a2[0][0:5]
        den_factor = a2[2]
        x1 = Line(num_factor.get_corner(DL), num_factor.get_corner(UR), color=C_VAL, stroke_width=4)
        x2 = Line(den_factor.get_corner(DL), den_factor.get_corner(UR), color=C_VAL, stroke_width=4)
        why = T("x ≠ 2  so  x − 2 ≠ 0 : safe to cancel", 26, C_VAL).next_to(row, DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(Create(x1), Create(x2), FadeIn(why))
        res = M("=  <i>x</i> + 2", 38, C_F).next_to(row, RIGHT, buff=0.3)
        self.play(Write(res))
        self.sync()

        # one-sided limits
        self.beat(N["4d"])
        lm = VGroup(Lim("<i>x</i> → 2<sup>−</sup>", 36), M("(<i>x</i> + 2) = 4", 36)).arrange(RIGHT, buff=0.15)
        rp = VGroup(Lim("<i>x</i> → 2<sup>+</sup>", 36), M("(<i>x</i> + 2) = 4", 36)).arrange(RIGHT, buff=0.15)
        both = VGroup(lm, rp).arrange(RIGHT, buff=0.8)
        final = VGroup(M("⟹", 36), Lim("<i>x</i> → 2", 36, C_L), M("<i>f</i>(<i>x</i>) = 4", 36, C_L)).arrange(RIGHT, buff=0.2)
        VGroup(both, final).arrange(DOWN, buff=0.4).next_to(why, DOWN, buff=0.45, aligned_edge=LEFT)
        self.play(FadeIn(lm, shift=RIGHT * 0.2))
        self.play(FadeIn(rp, shift=LEFT * 0.2))
        self.play(Write(final))
        self.play(FadeIn(mark(1, True), scale=1.5))
        self.sync()
        self.play(FadeOut(VGroup(step2, x1, x2, why, res, both, final)))

        # Step 3
        self.beat(N["4e"])
        s3t = T("Step 3:  compare", 32, C_OK)
        cmp_ = VGroup(Lim("<i>x</i> → 2", 44, C_L), M("<i>f</i>(<i>x</i>) = 4", 44, C_L),
                      M("≠", 52, C_VAL), M("1 = <i>f</i>(2)", 44, C_VAL)).arrange(RIGHT, buff=0.3)
        verdict = T("f is NOT continuous at x = 2", 36, C_VAL, weight=BOLD)
        step3 = VGroup(s3t, cmp_, verdict).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(work_anchor)
        self.play(FadeIn(s3t))
        self.play(Write(cmp_), run_time=2)
        self.play(FadeIn(mark(2, False), scale=1.5))
        self.play(Write(verdict))
        self.sync()

        self.beat(N["4f"])
        tip = T("The cancellation needed x ≠ 2 —\nexactly the limit's rule of ignoring x = a.", 28, C_L)
        tip.next_to(step3, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(FadeIn(tip, shift=UP * 0.2))
        self.sync()
        self.play(*[FadeOut(m) for m in self.mobjects])


# ============================================ Scene 5: Interpretation ====
class Scene5_Interpretation(PacedScene):
    def construct(self):
        self.add(scene_tag(5, "Interpretation"))
        ax = Axes(x_range=[0, 4.5, 1], y_range=[0, 7, 1], x_length=6.8, y_length=5.8,
                  axis_config={"color": C_DIM}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        nums = axis_numbers(ax, [1, 2, 3, 4], [1, 2, 4, 6])
        graph = ax.plot(lambda x: x + 2, x_range=[0, 4.3], color=C_F, stroke_width=5)
        h = hole(ax.c2p(2, 4))
        pt = Dot(ax.c2p(2, 1), color=C_VAL, radius=0.11)
        self.play(Create(ax), FadeIn(nums))
        self.play(Create(graph), FadeIn(h), FadeIn(pt))

        self.beat(N["5a"])
        lim_lbl = VGroup(Lim("<i>x</i> → 2", 32, C_L), M("<i>f</i>(<i>x</i>) = 4", 32, C_L)).arrange(RIGHT, buff=0.12)
        lim_sub = T("where the graph is heading", 24, C_L)
        lim_g = VGroup(lim_lbl, lim_sub).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(RIGHT, buff=0.8).shift(UP * 1.6)
        val_lbl = M("<i>f</i>(2) = 1", 32, C_VAL)
        val_sub = T("where the point actually is", 24, C_VAL)
        val_g = VGroup(val_lbl, val_sub).arrange(DOWN, aligned_edge=LEFT, buff=0.15).align_to(lim_g, LEFT).shift(DOWN * 1.4)
        a1 = Arrow(lim_g.get_left(), h.get_right(), color=C_L, buff=0.2)
        a2 = Arrow(val_g.get_left(), pt.get_right(), color=C_VAL, buff=0.2)
        self.play(FadeIn(lim_g), GrowArrow(a1))
        self.play(Indicate(h, color=C_L, scale_factor=1.6))
        self.play(FadeIn(val_g), GrowArrow(a2))
        self.play(Indicate(pt, scale_factor=1.6))
        self.sync()

        self.beat(N["5b"])
        gap = DoubleArrow(ax.c2p(2.25, 1), ax.c2p(2.25, 4), color=WHITE, buff=0.05, stroke_width=3)
        gap_lbl = T("gap = discontinuity", 24).next_to(gap, RIGHT, buff=0.1)
        self.play(GrowFromCenter(gap), FadeIn(gap_lbl))
        self.wait(2.5)
        fix = M("redefine  <i>f</i>(2) = 4", 34, C_OK).move_to(val_g, aligned_edge=LEFT)
        self.play(FadeOut(gap), FadeOut(gap_lbl), FadeOut(a2), FadeOut(val_g), FadeIn(fix))
        self.play(pt.animate.move_to(ax.c2p(2, 4)).set_color(C_OK), run_time=2)
        self.remove(h)
        self.play(Flash(pt, color=C_OK))
        cont = T("limit = value  ⟹  continuous", 30, C_OK).next_to(fix, DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(Write(cont))
        pencil = Dot(color=WHITE, radius=0.08).move_to(ax.c2p(0, 2))
        trace = TracedPath(pencil.get_center, stroke_color=C_OK, stroke_width=8)
        self.add(trace, pencil)
        self.play(MoveAlongPath(pencil, graph), run_time=3, rate_func=linear)
        self.sync()
        self.play(*[FadeOut(m) for m in self.mobjects])
        self.add(scene_tag(5, "Interpretation"))

        # ---- Three kinds of discontinuity
        self.beat(N["5c"])

        def panel(xr, yr):
            return Axes(x_range=xr, y_range=yr, x_length=3.6, y_length=3.0,
                        axis_config={"color": C_DIM, "include_tip": False, "stroke_width": 2})

        p1 = panel([0, 4, 1], [0, 6, 1])
        p1g = VGroup(p1, p1.plot(lambda x: x + 2, x_range=[0, 4], color=C_F),
                     hole(p1.c2p(2, 4), r=0.07), Dot(p1.c2p(2, 1), color=C_VAL, radius=0.07))
        p2 = panel([-1, 3, 1], [0, 6, 1])
        p2g = VGroup(p2, p2.plot(lambda x: x + 1, x_range=[-1, 1], color=C_F),
                     p2.plot(lambda x: x + 3, x_range=[1, 3], color=C_F),
                     hole(p2.c2p(1, 2), r=0.07), Dot(p2.c2p(1, 4), color=C_F, radius=0.07))
        p3 = panel([-3, 3, 1], [-4, 4, 1])
        p3g = VGroup(p3, p3.plot(lambda x: 1 / x, x_range=[-3, -0.25], color=C_F),
                     p3.plot(lambda x: 1 / x, x_range=[0.25, 3], color=C_F),
                     DashedLine(p3.c2p(0, -4), p3.c2p(0, 4), color=C_VAL, stroke_width=2))
        caps = [
            ("Removable", "limit exists, but ≠ f(a)\n(or f(a) undefined)", C_OK),
            ("Jump", "left limit ≠ right limit\nlimit does not exist", C_L),
            ("Infinite", "f(x) = 1/x at x = 0\ngrows without bound", C_VAL),
        ]
        cols = VGroup()
        for g, (name, desc, col) in zip([p1g, p2g, p3g], caps):
            cols.add(VGroup(T(name, 32, col, weight=BOLD), g, T(desc, 22)).arrange(DOWN, buff=0.3))
        cols.arrange(RIGHT, buff=0.6).shift(DOWN * 0.2)
        for c in cols:
            self.play(FadeIn(c, shift=UP * 0.3), run_time=1.2)
            self.wait(2.5)
        self.sync()

        self.beat(N["5d"])
        test = T("Always:  check f(a)  →  check the limit  →  compare", 30, WHITE)
        tbox = SurroundingRectangle(test, color=C_OK, buff=0.2, corner_radius=0.1)
        VGroup(test, tbox).to_edge(DOWN, buff=0.3)
        self.play(Create(tbox), Write(test))
        self.sync()
        self.play(*[FadeOut(m) for m in self.mobjects])


# ============================================ Scene 6: Summary & Credits ==
class Scene6_Summary(PacedScene):
    def construct(self):
        self.add(scene_tag(6, "Summary & Credits"))
        h = T("Key takeaways", 50, weight=BOLD).to_edge(UP, buff=0.7)
        t1 = T("1.  A limit is where f(x) is heading as x → a,\n     not the value f(a).", 32, C_L)
        t2 = T("2.  The limit exists only if the left and\n     right limits agree.", 32, C_F)
        t3 = T("3.  f is continuous at a  ⟺  f(a) defined,\n     limit exists, and limit = f(a).", 32, C_OK)
        tk = VGroup(t1, t2, t3).arrange(DOWN, aligned_edge=LEFT, buff=0.55).next_to(h, DOWN, buff=0.7)

        self.beat(N["6a"])
        self.play(Write(h))
        for t in tk:
            self.play(FadeIn(t, shift=RIGHT * 0.3), run_time=1.2)
            self.wait(4.0)
        self.sync()
        self.play(FadeOut(h), FadeOut(tk))

        # ---- Closing frame: credits
        self.beat(N["6b"])
        ch = T("References & Credits", 44, weight=BOLD).to_edge(UP, buff=0.6)
        refs = VGroup(
            T("References", 28, C_L, weight=BOLD),
            T("• J. Stewart, Calculus: Early Transcendentals, 8th ed., Ch. 2 (Limits).", 22),
            T("• G. B. Thomas et al., Thomas' Calculus, 14th ed., Ch. 2 (Limits and Continuity).", 22),
            T("Tools", 28, C_L, weight=BOLD),
            T("• Animation: Manim Community Edition (Python).", 22),
            T("• Music: none used.", 22),
            T("AI disclosure", 28, C_L, weight=BOLD),
            T("• Claude (Anthropic) assisted with the narration script and the animation code.", 22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).next_to(ch, DOWN, buff=0.45)
        sig = T(f"{STUDENT['name']}  ·  URN {STUDENT['urn']}  ·  Batch {STUDENT['batch']}  ·  Lab {STUDENT['lab']}",
                26, C_DIM).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(ch), FadeIn(refs, lag_ratio=0.1), run_time=2)
        self.play(FadeIn(sig))
        self.sync()
        self.wait(5)
        thanks = T("Thank you!", 64, C_OK, weight=BOLD)
        self.play(FadeOut(ch), FadeOut(refs), FadeIn(thanks))
        self.wait(2.5)
        self.play(FadeOut(thanks), FadeOut(sig))
