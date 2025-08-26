from manim import *

class GravitationExplanation(Scene):
    def construct(self):
        # Create two masses as circles with labels
        mass1 = Circle(radius=0.5, color=BLUE).shift(LEFT*3)
        mass1_label = Text("m₁").next_to(mass1, DOWN)
        mass1_group = VGroup(mass1, mass1_label)

        mass2 = Circle(radius=0.5, color=RED).shift(RIGHT*3)
        mass2_label = Text("m₂").next_to(mass2, DOWN)
        mass2_group = VGroup(mass2, mass2_label)

        # Draw gravitational force arrows between masses
        arrow_1 = Arrow(start=mass1.get_right(), end=mass2.get_left(), buff=0.1, color=YELLOW)
        arrow_2 = Arrow(start=mass2.get_left(), end=mass1.get_right(), buff=0.1, color=YELLOW)

        # Add Newton's law of universal gravitation formula
        formula = Text("F = G × m₁ × m₂ / r²").to_edge(UP)

        # Distance between masses (r)
        distance = Line(mass1.get_right(), mass2.get_left(), color=GREEN)
        r_label = Text("r").next_to(distance.get_center(), UP)

        # Add all elements to scene
        self.play(FadeIn(mass1_group), FadeIn(mass2_group))
        self.play(GrowArrow(arrow_1), GrowArrow(arrow_2))
        self.play(Create(distance), Write(r_label))
        self.play(Write(formula))
        
        # Explanation text
        explanation = Text(
            "Two masses attract each other with a force proportional to the product of their masses\n"
            "and inversely proportional to the square of the distance between them."
        ).scale(0.5).to_edge(DOWN)
        self.play(Write(explanation))
        self.wait(3)
