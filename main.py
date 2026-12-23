# About one minute. Edit and press "Run" (Ctrl+Enter). Tex() needs LaTeX, which the
# browser does not have: use Text().
from manimlib import *


class Demo(Scene):
    def construct(self):
        self.intro()
        self.shapes()
        self.graph()
        self.linear_map()
        self.wave()
        self.surface()
        self.outro()

    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1)

    def heading(self, words):
        text = Text(words, font_size=40).to_corner(UL)
        text.set_backstroke(width=5)
        return text

    def intro(self):
        title = Text("manim in the browser", font_size=72)
        subtitle = Text("CPython + WebGPU, on the main thread", font_size=32, color=GREY_A)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), run_time=2)
        self.play(FadeIn(subtitle, UP))
        self.wait(1)
        self.clear_all()

    def shapes(self):
        head = self.heading("Transforming shapes")
        square = Square(3, fill_color=BLUE, fill_opacity=0.8)
        circle = Circle(radius=1.7, fill_color=RED, fill_opacity=0.8)
        triangle = Triangle(fill_color=GREEN, fill_opacity=0.8).scale(2)
        self.play(FadeIn(head), ShowCreation(square))
        self.play(Transform(square, circle))
        self.play(Transform(square, triangle))
        self.play(square.animate.scale(0.4).shift(4 * LEFT))
        copies = VGroup(*[square.copy() for _ in range(5)]).arrange(RIGHT, buff=0.6)
        self.play(Transform(square, copies[0]), *[TransformFromCopy(square, c) for c in copies[1:]])
        self.play(LaggedStart(*[Rotate(m, PI) for m in [square, *copies[1:]]], lag_ratio=0.2), run_time=2)
        self.clear_all()

    def graph(self):
        head = self.heading("Graphs and value trackers")
        axes = Axes((-4, 4), (-2, 2), width=10, height=5)
        sine = axes.get_graph(np.sin, color=BLUE)
        parabola = axes.get_graph(lambda x: 0.25 * x**2 - 1, color=YELLOW)
        x = ValueTracker(-4)
        dot = Dot(radius=0.12, fill_color=RED)
        dot.add_updater(lambda d: d.move_to(axes.i2gp(x.get_value(), sine)))
        self.play(FadeIn(head), ShowCreation(axes))
        self.play(ShowCreation(sine), run_time=1.5)
        self.add(dot)
        self.play(x.animate.set_value(4), run_time=4, rate_func=linear)
        dot.clear_updaters()
        self.play(FadeOut(dot), Transform(sine, parabola), run_time=1.5)
        self.wait(0.5)
        self.clear_all()

    def linear_map(self):
        head = self.heading("A linear transformation")
        plane = NumberPlane((-8, 8), (-5, 5))
        basis = VGroup(
            Arrow(ORIGIN, RIGHT, buff=0, fill_color=GREEN),
            Arrow(ORIGIN, UP, buff=0, fill_color=RED),
        )
        self.play(ShowCreation(plane, lag_ratio=0.05), FadeIn(head), run_time=2)
        self.play(*[GrowArrow(v) for v in basis])
        matrix = [[1, 1], [0, 1]]
        self.play(plane.animate.apply_matrix(matrix), basis.animate.apply_matrix(matrix), run_time=2.5)
        self.wait(0.5)
        plane.prepare_for_nonlinear_transform()
        self.play(
            plane.animate.apply_function(lambda p: p + 0.5 * np.array([np.sin(p[1]), np.sin(p[0]), 0])),
            FadeOut(basis),
            run_time=3,
        )
        self.clear_all()

    def wave(self):
        head = self.heading("Updaters")
        dots = VGroup(*[
            Dot([0.5 * i, 0.5 * j, 0], radius=0.08)
            for i in range(-12, 13)
            for j in range(-5, 6)
        ])
        dots.set_submobject_colors_by_gradient(BLUE, GREEN, YELLOW)
        points = [d.get_center().copy() for d in dots]
        t = ValueTracker(0)

        def ripple(group):
            for dot, p in zip(group, points):
                height = 0.3 * np.sin(3 * np.linalg.norm(p) - t.get_value())
                dot.move_to(p + height * UP)

        self.play(FadeIn(head), FadeIn(dots))
        dots.add_updater(ripple)
        self.play(t.animate.set_value(5 * TAU), run_time=6, rate_func=linear)
        dots.clear_updaters()
        self.clear_all()

    def surface(self):
        head = self.heading("Three dimensions")
        head.fix_in_frame()
        sphere = Sphere(radius=2.5, color=BLUE, opacity=0.8)
        mesh = SurfaceMesh(sphere, stroke_width=1)
        torus = Torus(r1=2.5, r2=0.9, color=TEAL)
        torus_mesh = SurfaceMesh(torus, stroke_width=1)
        self.play(FadeIn(head), self.frame.animate.reorient(20, 70), run_time=1.5)
        self.play(ShowCreation(sphere), ShowCreation(mesh), run_time=2)
        self.play(self.frame.animate.reorient(70, 65), run_time=2)
        self.play(Transform(sphere, torus), Transform(mesh, torus_mesh), run_time=2)
        self.play(self.frame.animate.reorient(-30, 50), run_time=3)
        self.clear_all()
        self.frame.to_default_state()

    def outro(self):
        text = Text("Now change the code and run it again", font_size=44)
        self.play(Write(text), run_time=2)
        self.wait(2)


Demo(window=Window()).run()
