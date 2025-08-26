from manim import *

class StringTheoryExplanation(Scene):
    def construct(self):
        # Title
        title = MathTex(r"String\\ Theory").scale(1.5)
        self.play(Write(title))
        self.wait(1)

        # Explanation of strings
        string_explanation = MathTex(r"Fundamental\\ objects:\\ tiny\\ vibrating\\ strings").next_to(title, DOWN, buff=1)
        self.play(Write(string_explanation))
        self.wait(2)

        # Dimensions
        dimensions = MathTex(r"Extra\\ spatial\\ dimensions").next_to(string_explanation, DOWN, buff=1)
        self.play(Write(dimensions))
        self.wait(2)

        # Vibrational modes
        vibrational_modes = MathTex(r"Different\\ vibrational\\ modes\\ correspond\\ to\\ different\\ particles").next_to(dimensions, DOWN, buff=1)
        self.play(Write(vibrational_modes))
        self.wait(3)

        # Gravity
        gravity_explanation = MathTex(r"Attempts\\ to\\ unify\\ gravity\\ with\\ other\\ forces").next_to(vibrational_modes, DOWN, buff=1)
        self.play(Write(gravity_explanation))
        self.wait(2)

        # Visual representation of strings (optional)
        # You could add a visual representation of vibrating strings here using Manim's shapes and animations
        # Example:
        # string = Line([-2, 0, 0], [2, 0, 0])
        # self.play(Create(string))
        # self.play(Wiggle(string))

        self.wait(2)
        self.play(*[FadeOut(mob) for mob in self.mobjects])

