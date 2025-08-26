from manim import *

class GravitationDialogue(Scene):
    def construct(self):
        # Create two characters as stick figures
        student = VGroup(
            Circle(radius=0.2, color=BLUE).shift(UP*0.5),
            Line(UP*0.3, DOWN*0.5, color=BLUE),
            Line(UP*0.1, LEFT*0.3 + UP*0.1, color=BLUE),
            Line(UP*0.1, RIGHT*0.3 + UP*0.1, color=BLUE),
            Line(DOWN*0.5, LEFT*0.2 + DOWN*0.8, color=BLUE),
            Line(DOWN*0.5, RIGHT*0.2 + DOWN*0.8, color=BLUE)
        ).shift(LEFT*5)
        
        teacher = VGroup(
            Circle(radius=0.2, color=RED).shift(UP*0.5),
            Line(UP*0.3, DOWN*0.5, color=RED),
            Line(UP*0.1, LEFT*0.3 + UP*0.1, color=RED),
            Line(UP*0.1, RIGHT*0.3 + UP*0.1, color=RED),
            Line(DOWN*0.5, LEFT*0.2 + DOWN*0.8, color=RED),
            Line(DOWN*0.5, RIGHT*0.2 + DOWN*0.8, color=RED)
        ).shift(RIGHT*5)
        
        # Labels
        student_label = Tex("Alex", color=BLUE).next_to(student, DOWN)
        teacher_label = Tex("Dr. Smith", color=RED).next_to(teacher, DOWN)
        
        # Show characters
        self.play(FadeIn(student), FadeIn(teacher))
        self.play(Write(student_label), Write(teacher_label))
        self.wait(1)
        
        # Dialogue 1: Student asks about gravity
        dialogue1 = Tex("Why do objects fall down?", color=BLUE).to_edge(UP)
        self.play(Write(dialogue1))
        self.wait(2)
        self.play(FadeOut(dialogue1))
        
        # Teacher's response with animation
        dialogue2 = Tex("Great question! It's because of gravitational force.", color=RED).to_edge(UP)
        self.play(Write(dialogue2))
        
        # Show Earth and apple
        earth = Circle(radius=1, color=GREEN).shift(DOWN*2)
        earth_label = Tex("Earth", color=GREEN).next_to(earth, DOWN)
        apple = Circle(radius=0.2, color=YELLOW).shift(UP*2)
        apple_label = Tex("Apple", color=YELLOW).next_to(apple, UP)
        
        self.play(FadeIn(earth), FadeIn(apple))
        self.play(Write(earth_label), Write(apple_label))
        self.wait(2)
        self.play(FadeOut(dialogue2))
        
        # Student asks follow-up
        dialogue3 = Tex("But how does Earth pull the apple?", color=BLUE).to_edge(UP)
        self.play(Write(dialogue3))
        self.wait(2)
        self.play(FadeOut(dialogue3))
        
        # Teacher explains with formula
        dialogue4 = Tex("Newton discovered the law of universal gravitation:", color=RED).to_edge(UP)
        self.play(Write(dialogue4))
        
        # Show gravitational force arrows
        force_arrow = Arrow(apple.get_bottom(), earth.get_top(), buff=0.1, color=PURPLE)
        force_label = MathTex("F_g", color=PURPLE).next_to(force_arrow, RIGHT)
        
        self.play(GrowArrow(force_arrow), Write(force_label))
        self.wait(2)
        self.play(FadeOut(dialogue4))
        
        # Show the formula
        formula = MathTex("F = G \\frac{m_1 m_2}{r^2}", color=WHITE).scale(1.5)
        self.play(Write(formula))
        self.wait(2)
        
        # Student asks about the formula
        dialogue5 = Tex("What do these symbols mean?", color=BLUE).to_edge(UP)
        self.play(Write(dialogue5))
        self.wait(2)
        self.play(FadeOut(dialogue5))
        
        # Teacher explains each part
        dialogue6 = Tex("Let me break it down for you:", color=RED).to_edge(UP)
        self.play(Write(dialogue6))
        
        # Highlight each part of the formula
        explanations = [
            ("F", "is the gravitational force"),
            ("G", "is the gravitational constant"),
            ("$m_1$, $m_2$", "are the masses of the two objects"),
            ("r", "is the distance between their centers")
        ]
        
        for symbol, explanation in explanations:
            highlight = SurroundingRectangle(formula[0][formula[0].tex_string.find(symbol)], color=YELLOW)
            explain_text = Tex(f"{symbol} {explanation}", color=YELLOW).to_edge(DOWN)
            
            self.play(Create(highlight), Write(explain_text))
            self.wait(2)
            self.play(FadeOut(highlight), FadeOut(explain_text))
        
        self.play(FadeOut(dialogue6))
        
        # Student understanding
        dialogue7 = Tex("So bigger masses = stronger force?", color=BLUE).to_edge(UP)
        self.play(Write(dialogue7))
        self.wait(2)
        self.play(FadeOut(dialogue7))
        
        # Teacher confirms
        dialogue8 = Tex("Exactly! And closer objects = stronger force too!", color=RED).to_edge(UP)
        self.play(Write(dialogue8))
        
        # Demonstrate with animation
        # Make apple move closer to earth
        self.play(apple.animate.shift(DOWN*1))
        
        # Make force arrow thicker to show stronger force
        stronger_arrow = Arrow(apple.get_bottom(), earth.get_top(), buff=0.1, color=PURPLE, stroke_width=8)
        self.play(Transform(force_arrow, stronger_arrow))
        self.wait(2)
        self.play(FadeOut(dialogue8))
        
        # Final understanding
        dialogue9 = Tex("Now I understand gravity! Thanks!", color=BLUE).to_edge(UP)
        self.play(Write(dialogue9))
        self.wait(2)
        
        dialogue10 = Tex("You're welcome! Science is amazing!", color=RED).to_edge(DOWN)
        self.play(Write(dialogue10))
        self.wait(3)
        
        # Final animation - apple falls
        self.play(FadeOut(dialogue9), FadeOut(dialogue10))
        self.play(apple.animate.move_to(earth.get_center() + UP*0.3))
        
        final_text = Tex("And that's how gravity works!", color=GREEN).scale(1.2)
        self.play(Write(final_text))
        self.wait(3)