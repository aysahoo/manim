from manim import *

class ConversationalStringTheory(Scene):
    def construct(self):
        # Create characters
        self.setup_characters()

        # Introduction conversation
        self.introduction_dialogue()

        # Main explanation
        self.explain_basic_concept()
        self.explain_particle_vibrations()
        self.explain_extra_dimensions()
        self.explain_force_unification()

        # Conclusion
        self.conclusion_dialogue()

    def setup_characters(self):
        """Create the two characters and their positions"""
        # Professor (right side) - knowledgeable expert
        self.professor_circle = Circle(radius=0.8, color=BLUE, fill_opacity=0.8).shift(RIGHT*4 + DOWN*2)
        self.professor_label = Text("Professor\nDr. String", font_size=20, color=WHITE).move_to(self.professor_circle.get_center())

        # Student (left side) - curious learner
        self.student_circle = Circle(radius=0.8, color=GREEN, fill_opacity=0.8).shift(LEFT*4 + DOWN*2)
        self.student_label = Text("Student\nAlex", font_size=20, color=WHITE).move_to(self.student_circle.get_center())

        # Show characters
        self.play(
            Create(self.professor_circle),
            Write(self.professor_label),
            Create(self.student_circle),
            Write(self.student_label)
        )

    def create_speech_bubble(self, text, character_position, is_professor=True):
        """Create a speech bubble for dialogue"""
        bubble_color = BLUE if is_professor else GREEN
        bubble_width = 6 if len(text) > 50 else 4

        # Create bubble
        bubble = RoundedRectangle(
            width=bubble_width,
            height=1.2,
            corner_radius=0.3,
            color=bubble_color,
            fill_opacity=0.9
        )

        # Position bubble above character
        if is_professor:
            bubble.next_to(self.professor_circle, UP*2)
        else:
            bubble.next_to(self.student_circle, UP*2)

        # Add text
        text_obj = Text(text, font_size=20, color=WHITE).move_to(bubble.get_center())

        # Add pointer
        pointer = Triangle(color=bubble_color, fill_opacity=0.9)
        if is_professor:
            pointer.scale(0.3).next_to(bubble, DOWN, buff=0).shift(RIGHT*0.5)
        else:
            pointer.scale(0.3).next_to(bubble, DOWN, buff=0).shift(LEFT*0.5)

        return VGroup(bubble, text_obj, pointer)

    def introduction_dialogue(self):
        """Opening conversation between student and professor"""
        # Student asks question
        student_bubble1 = self.create_speech_bubble(
            "Professor, I've heard about string theory\nbut I'm still confused. Can you explain it simply?",
            self.student_circle.get_center(),
            is_professor=False
        )

        self.play(Create(student_bubble1))
        self.wait(3)
        self.play(FadeOut(student_bubble1))

        # Professor responds
        professor_bubble1 = self.create_speech_bubble(
            "Of course! String theory is actually simpler\nthan you might think. Let me break it down for you.",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble1))
        self.wait(2)
        self.play(FadeOut(professor_bubble1))

    def explain_basic_concept(self):
        """Explain the fundamental concept of strings"""
        # Professor explains
        professor_bubble = self.create_speech_bubble(
            "Imagine that everything in the universe - you, me, this table,\neven light - is made of tiny, vibrating strings!",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble))

        # Show particle transforming to string
        particle = Circle(radius=0.3, color=RED, fill_opacity=0.7).shift(UP*1)
        particle_label = Text("A Particle", font_size=24).next_to(particle, DOWN)

        string_line = Line(LEFT*0.5, RIGHT*0.5, color=YELLOW).move_to(particle.get_center())
        string_label = Text("A Tiny String", font_size=24, color=YELLOW).next_to(string_line, DOWN)

        self.play(Create(particle), Write(particle_label))
        self.wait(1)

        self.play(
            Transform(particle, string_line),
            Transform(particle_label, string_label)
        )

        self.wait(2)
        self.play(FadeOut(professor_bubble))

        # Student asks follow-up
        student_bubble = self.create_speech_bubble(
            "Like guitar strings? So different vibrations\nmake different things?",
            self.student_circle.get_center(),
            is_professor=False
        )

        self.play(Create(student_bubble))
        self.wait(2)
        self.play(FadeOut(student_bubble))

        # Professor confirms
        professor_bubble2 = self.create_speech_bubble(
            "Exactly! Just like different notes come from\na guitar string vibrating differently.",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble2))
        self.wait(2)

        # Clear the scene
        self.play(
            FadeOut(professor_bubble2),
            FadeOut(string_line),
            FadeOut(string_label)
        )

    def explain_particle_vibrations(self):
        """Show how different vibrations create different particles"""
        # Professor introduces the concept
        professor_bubble = self.create_speech_bubble(
            "Different vibration patterns create different particles.\nLet me show you what I mean.",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble))
        self.wait(2)
        self.play(FadeOut(professor_bubble))

        # Show different particles from vibrations
        title = Text("Different Vibrations = Different Particles", font_size=28, color=BLUE).to_edge(UP)

        # Create different vibration patterns
        photon_vib = self.create_vibration_pattern(frequency=3, amplitude=0.3, color=YELLOW).shift(LEFT*3 + UP*0.5)
        photon_label = Text("Light Photon", font_size=20, color=YELLOW).next_to(photon_vib, DOWN)

        electron_vib = self.create_vibration_pattern(frequency=1.5, amplitude=0.4, color=RED).shift(UP*0.5)
        electron_label = Text("Electron", font_size=20, color=RED).next_to(electron_vib, DOWN)

        quark_vib = self.create_vibration_pattern(frequency=2.5, amplitude=0.2, color=GREEN).shift(RIGHT*3 + UP*0.5)
        quark_label = Text("Quark", font_size=20, color=GREEN).next_to(quark_vib, DOWN)

        self.play(Write(title))
        self.play(
            Create(photon_vib), Write(photon_label),
            Create(electron_vib), Write(electron_label),
            Create(quark_vib), Write(quark_label)
        )

        explanation = Text(
            "Just like different musical notes,\ndifferent vibration patterns make different particles!",
            font_size=20, color=WHITE
        ).to_edge(DOWN)

        self.play(Write(explanation))
        self.wait(3)

        # Student responds
        student_bubble = self.create_speech_bubble(
            "That's amazing! So the properties of particles\ndepend on how their strings vibrate?",
            self.student_circle.get_center(),
            is_professor=False
        )

        self.play(Create(student_bubble))
        self.wait(2)
        self.play(FadeOut(student_bubble))

        # Professor confirms
        professor_bubble2 = self.create_speech_bubble(
            "Precisely! Mass, charge, spin - all come from\nthe way these fundamental strings vibrate.",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble2))
        self.wait(2)

        # Clear scene
        self.play(
            FadeOut(title), FadeOut(photon_vib), FadeOut(photon_label),
            FadeOut(electron_vib), FadeOut(electron_label),
            FadeOut(quark_vib), FadeOut(quark_label),
            FadeOut(explanation), FadeOut(professor_bubble2)
        )

    def explain_extra_dimensions(self):
        """Explain the concept of extra dimensions"""
        # Professor introduces extra dimensions
        professor_bubble = self.create_speech_bubble(
            "Here's where it gets really interesting.\nString theory says our universe has more dimensions!",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble))

        # Show our familiar dimensions
        space_3d = Text("Our familiar 3D space", font_size=24, color=BLUE).shift(LEFT*3 + UP*1)
        time = Text("+ time = 4D spacetime", font_size=24, color=BLUE).next_to(space_3d, DOWN)

        self.play(Write(space_3d), Write(time))
        self.wait(2)
        self.play(FadeOut(professor_bubble))

        # Student is confused
        student_bubble = self.create_speech_bubble(
            "More dimensions? But I only see 3 dimensions!\nWhere are the others?",
            self.student_circle.get_center(),
            is_professor=False
        )

        self.play(Create(student_bubble))
        self.wait(2)
        self.play(FadeOut(student_bubble))

        # Professor explains
        professor_bubble2 = self.create_speech_bubble(
            "The extra dimensions are curled up so tightly\nthat they're too small for us to see!",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble2))

        # Show curled up dimensions
        tiny_dimensions = Circle(radius=0.1, color=RED).shift(RIGHT*3)
        tiny_label = Text("Extra dimensions\n(curled up)", font_size=16, color=RED).next_to(tiny_dimensions, RIGHT)

        string_3d = self.create_3d_string().shift(RIGHT*3 + UP*1)
        string_3d_label = Text("String moving in\n10+ dimensions", font_size=16, color=YELLOW).next_to(string_3d, DOWN)

        self.play(Create(tiny_dimensions), Write(tiny_label))
        self.play(Create(string_3d), Write(string_3d_label))

        self.wait(3)
        self.play(FadeOut(professor_bubble2))

        # Student understands
        student_bubble2 = self.create_speech_bubble(
            "Oh! Like how a garden hose looks 1D from far away\nbut is really 3D up close?",
            self.student_circle.get_center(),
            is_professor=False
        )

        self.play(Create(student_bubble2))
        self.wait(2)
        self.play(FadeOut(student_bubble2))

        # Professor agrees
        professor_bubble3 = self.create_speech_bubble(
            "Perfect analogy! The extra dimensions are\nrolled up smaller than atoms.",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble3))
        self.wait(2)

        # Clear scene
        self.play(
            FadeOut(space_3d), FadeOut(time),
            FadeOut(tiny_dimensions), FadeOut(tiny_label),
            FadeOut(string_3d), FadeOut(string_3d_label),
            FadeOut(professor_bubble3)
        )

    def explain_force_unification(self):
        """Explain how string theory unifies forces"""
        # Professor introduces force unification
        professor_bubble = self.create_speech_bubble(
            "The most exciting part: string theory might\nunify all the forces of nature!",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble))

        # Show different forces
        forces_title = Text("The Four Fundamental Forces", font_size=28, color=BLUE).to_edge(UP)

        gravity = Text("Gravity", font_size=20, color=PURPLE).shift(LEFT*3 + UP*0.5)
        electromagnetism = Text("Electromagnetism", font_size=20, color=RED).shift(RIGHT*3 + UP*0.5)
        strong = Text("Strong Nuclear", font_size=20, color=GREEN).shift(LEFT*3 + DOWN*0.5)
        weak = Text("Weak Nuclear", font_size=20, color=YELLOW).shift(RIGHT*3 + DOWN*0.5)

        self.play(Write(forces_title))
        self.play(Write(gravity), Write(electromagnetism), Write(strong), Write(weak))
        self.wait(2)
        self.play(FadeOut(professor_bubble))

        # Student asks about unification
        student_bubble = self.create_speech_bubble(
            "Physicists have been trying to unify these forces\nfor decades. How does string theory do it?",
            self.student_circle.get_center(),
            is_professor=False
        )

        self.play(Create(student_bubble))
        self.wait(2)
        self.play(FadeOut(student_bubble))

        # Professor explains unification
        professor_bubble2 = self.create_speech_bubble(
            "In string theory, all forces are just different\nvibrations of the same fundamental strings!",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble2))

        # Show unification animation
        unified_string = self.create_vibration_pattern(frequency=2, amplitude=0.5, color=GOLD).scale(1.5)
        unified_label = Text("All forces unified!", font_size=24, color=GOLD).next_to(unified_string, DOWN)

        self.play(
            Transform(gravity, unified_string),
            Transform(electromagnetism, unified_string),
            Transform(strong, unified_string),
            Transform(weak, unified_string)
        )
        self.play(Write(unified_label))

        self.wait(3)
        self.play(FadeOut(professor_bubble2))

        # Student is impressed
        student_bubble2 = self.create_speech_bubble(
            "That's incredible! So string theory could be\nthe 'Theory of Everything'?",
            self.student_circle.get_center(),
            is_professor=False
        )

        self.play(Create(student_bubble2))
        self.wait(2)
        self.play(FadeOut(student_bubble2))

        # Professor confirms
        professor_bubble3 = self.create_speech_bubble(
            "Yes! That's the dream. String theory might explain\nall of physics with one elegant framework.",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble3))
        self.wait(2)

        # Clear scene
        self.play(
            FadeOut(forces_title), FadeOut(unified_string), FadeOut(unified_label),
            FadeOut(professor_bubble3)
        )

    def conclusion_dialogue(self):
        """Wrap up the conversation"""
        # Professor summarizes
        professor_bubble = self.create_speech_bubble(
            "So to summarize: Everything is made of vibrating strings.\nDifferent vibrations create different particles and forces.\nExtra dimensions exist but are hidden from us.",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble))
        self.wait(3)
        self.play(FadeOut(professor_bubble))

        # Student thanks
        student_bubble = self.create_speech_bubble(
            "Wow, that makes so much more sense now!\nThank you for explaining it so clearly.",
            self.student_circle.get_center(),
            is_professor=False
        )

        self.play(Create(student_bubble))
        self.wait(2)
        self.play(FadeOut(student_bubble))

        # Professor final note
        professor_bubble2 = self.create_speech_bubble(
            "You're welcome! String theory is still being developed,\nbut it might hold the key to understanding our universe.",
            self.professor_circle.get_center(),
            is_professor=True
        )

        self.play(Create(professor_bubble2))
        self.wait(3)
        self.play(FadeOut(professor_bubble2))

        # Final title
        final_title = Text(
            "String Theory: One of the most promising\ncandidates for a Theory of Everything",
            font_size=32, color=BLUE
        ).to_edge(UP)

        final_note = Text(
            "Thanks for learning with us!\nKeep asking questions about the universe.",
            font_size=24, color=GREEN
        ).to_edge(DOWN)

        self.play(Write(final_title), Write(final_note))
        self.wait(4)

    # Helper methods
    def create_vibration_pattern(self, frequency=2, amplitude=0.3, color=YELLOW):
        """Create a vibration pattern for strings"""
        vibration = VGroup()
        for i in range(-20, 21):
            x = i * 0.08
            y = amplitude * np.sin(frequency * PI * x * 0.1)
            point = Dot(point=[x, y, 0], radius=0.02, color=color)
            vibration.add(point)
        return vibration

    def create_3d_string(self):
        """Create a string moving in 3D (represented in 2D)"""
        string_3d = VGroup()
        for i in range(-15, 16):
            x = i * 0.1
            y = 0.3 * np.sin(PI * x * 0.3)
            # Use color to represent third dimension
            color_intensity = (np.sin(PI * x * 0.1) + 1) / 2
            point = Dot(point=[x, y, 0], radius=0.03, color=interpolate_color(BLUE, RED, color_intensity))
            string_3d.add(point)
        return string_3d



