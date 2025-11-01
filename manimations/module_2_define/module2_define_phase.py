"""
Module 2: Define Phase - Six Sigma Training Series
Contains 5 scenes covering the Define phase of DMAIC
"""

from manim import *
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import *


class Scene0_Module2Intro(Scene):
    """Intro scene for Module 2 - Define Phase"""
    
    def construct(self):
        self.camera.background_color = BG_COLOR
        
        # "Module 2:" in red at top center
        module_text = Text(
            "Module 2: Define Phase",
            font_size=48,
            color=TITLE_COLOR,
            weight=BOLD
        ).to_edge(UP, buff=1.2)
        
        # Make "Module 2:" red and "Define Phase" black
        module_text[0:9].set_color(PRIMARY_RED)  # "Module 2:"
        
        # Red underline
        underline = Line(
            start=LEFT * 3.5,
            end=RIGHT * 3.5,
            color=PRIMARY_RED,
            stroke_width=4
        ).next_to(module_text, DOWN, buff=0.2)
        
        # Animate
        self.play(Write(module_text), run_time=1.5)
        self.wait(0.5)
        self.play(Create(underline), run_time=0.8)
        self.wait(3)
        
        # Fade out
        self.play(
            FadeOut(module_text),
            FadeOut(underline),
            run_time=1
        )
        self.wait(0.5)


class Scene1_ImprovementOpportunities(Scene):
    """Scene 1: Identifying improvement opportunities in organizations"""
    
    def construct(self):
        self.camera.background_color = BG_COLOR
        
        # Title
        title = Text(
            "Identifying Improvement Opportunities",
            font_size=TITLE_FONT_SIZE,
            color=TITLE_COLOR,
            weight=BOLD
        ).to_edge(UP, buff=0.8)
        
        # Subtitle
        subtitle = Text(
            "Where to Look for Process Improvements",
            font_size=SUBTITLE_FONT_SIZE,
            color=SUBTITLE_COLOR
        ).next_to(title, DOWN, buff=0.2)
        
        # Title appears at 3 seconds
        self.wait(3)
        self.play(Write(title), run_time=1.2)
        
        # Subtitle appears at 7 seconds (wait 2.8s after title animation)
        self.wait(2.8)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=1)
        
        # Create magnifying glass icon
        magnifying_circle = Circle(radius=0.8, color=PRIMARY_RED, stroke_width=6)
        magnifying_handle = Line(
            start=magnifying_circle.get_corner(DR) + DOWN*0.1 + RIGHT*0.1,
            end=magnifying_circle.get_corner(DR) + DOWN*0.6 + RIGHT*0.6,
            color=PRIMARY_RED,
            stroke_width=6
        )
        magnifying_glass = VGroup(magnifying_circle, magnifying_handle).scale(0.6)
        magnifying_glass.next_to(subtitle, DOWN, buff=0.4)
        
        # Key areas + magnifying glass appear at 9 seconds (wait 1s after subtitle)
        self.wait(1)
        self.play(
            Create(magnifying_glass),
            run_time=0.8
        )
        
        # Key areas title appears with magnifying glass
        areas_title = Text(
            "Key Areas to Examine:",
            font_size=HEADING_FONT_SIZE - 2,
            color=DARK_GREY,
            weight=BOLD
        ).next_to(magnifying_glass, DOWN, buff=0.4)
        
        self.play(FadeIn(areas_title, shift=UP*0.2), run_time=0.5)
        self.wait(0.7)
        
        # List of areas with icons
        areas = [
            ("Customer Complaints", "📋"),
            ("Process Bottlenecks", "⚠️"),
            ("Quality Defects", "❌"),
            ("High Costs", "💰"),
            ("Long Cycle Times", "⏱️")
        ]
        
        area_items = VGroup()
        for i, (area, icon) in enumerate(areas):
            # Icon
            icon_text = Text(icon, font_size=24)
            # Area text
            area_text = Text(
                area,
                font_size=BODY_FONT_SIZE - 2,
                color=DARK_GREY
            )
            
            item = VGroup(icon_text, area_text).arrange(RIGHT, buff=0.3)
            area_items.add(item)
        
        area_items.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        area_items.next_to(areas_title, DOWN, buff=0.25)
        
        # Animate each item appearing at specific times
        # Customer Complaints at 11s (wait 1s from 10s)
        self.wait(1)
        self.play(
            FadeIn(area_items[0][0], scale=1.3),
            Write(area_items[0][1]),
            run_time=0.8
        )
        
        # Process Bottlenecks at 16s (wait 4.2s)
        self.wait(4.2)
        self.play(
            FadeIn(area_items[1][0], scale=1.3),
            Write(area_items[1][1]),
            run_time=0.8
        )
        
        # Quality Defects at 21s (wait 4s)
        self.wait(4)
        self.play(
            FadeIn(area_items[2][0], scale=1.3),
            Write(area_items[2][1]),
            run_time=0.8
        )
        
        # High Costs at 25s (wait 3.2s)
        self.wait(3.2)
        self.play(
            FadeIn(area_items[3][0], scale=1.3),
            Write(area_items[3][1]),
            run_time=0.8
        )
        
        # Long Cycle Times at 27s (wait 1s)
        self.wait(1)
        self.play(
            FadeIn(area_items[4][0], scale=1.3),
            Write(area_items[4][1]),
            run_time=0.8
        )
        
        # Hold briefly after final bullet (no highlight effect)
        self.wait(5)


class Scene2_ProjectScope(Scene):
    """Scene 2: Defining project scope & objectives"""
    
    def construct(self):
        self.camera.background_color = BG_COLOR
        
        # Title
        title = Text(
            "Defining Project Scope & Objectives",
            font_size=TITLE_FONT_SIZE,
            color=TITLE_COLOR,
            weight=BOLD
        ).to_edge(UP, buff=0.8)
        
        # Title at 0:04
        self.wait(4)
        self.play(Write(title), run_time=1.2)
        
        # Create target/bullseye icon
        circles = VGroup(
            Circle(radius=0.9, color=PRIMARY_RED, fill_opacity=0.3, stroke_width=4),
            Circle(radius=0.6, color=ACCENT_RED, fill_opacity=0.5, stroke_width=4),
            Circle(radius=0.3, color=PRIMARY_RED, fill_opacity=0.8, stroke_width=4)
        )
        target = circles.move_to(UP*0.5)
        
        # Circles (target) and subtitle at 0:08
        scope_title = Text(
            "Clear Scope Prevents:",
            font_size=HEADING_FONT_SIZE - 2,
            color=DARK_GREY,
            weight=BOLD
        ).next_to(target, DOWN, buff=0.35)
        self.wait(2.8)  # from ~5.2s to ~8.0s
        self.play(
            LaggedStart(*[GrowFromCenter(c) for c in circles], lag_ratio=0.3),
            FadeIn(scope_title, shift=UP*0.2),
            run_time=1.0
        )
        
        # Problems prevented by clear scope
        problems = [
            "Scope Creep",
            "Wasted Resources",
            "Unclear Deliverables",
            "Missed Deadlines"
        ]
        
        problem_items = VGroup()
        for problem in problems:
            # X mark
            x_mark = Text("✗", font_size=22, color=PRIMARY_RED, weight=BOLD)
            # Problem text
            problem_text = Text(
                problem,
                font_size=BODY_FONT_SIZE - 2,
                color=DARK_GREY
            )
            
            item = VGroup(x_mark, problem_text).arrange(RIGHT, buff=0.3)
            problem_items.add(item)
        
        problem_items.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        problem_items.next_to(scope_title, DOWN, buff=0.25)
        
        # Animate problems at specific times
        # Current ~9.0s after circles+subtitle (run_time 1.0)
        # 1) Scope Creep at 0:10
        self.wait(1.0)
        self.play(FadeIn(problem_items[0][0], scale=1.3), Write(problem_items[0][1]), run_time=0.6)
        # 2) Wasted Resources at 0:15
        self.wait(4.4)
        self.play(FadeIn(problem_items[1][0], scale=1.3), Write(problem_items[1][1]), run_time=0.6)
        # 3) Unclear Deliverables at 0:19
        self.wait(4.0)
        self.play(FadeIn(problem_items[2][0], scale=1.3), Write(problem_items[2][1]), run_time=0.6)
        # 4) Missed Deadlines at 0:21
        self.wait(2.0)
        self.play(FadeIn(problem_items[3][0], scale=1.3), Write(problem_items[3][1]), run_time=0.6)
        
        # Transition to SMART near 0:27
        self.wait(4.8)
        self.play(FadeOut(scope_title), FadeOut(problem_items), run_time=0.4)
        self.wait(0.2)
        
        objectives_title = Text(
            "SMART Objectives:",
            font_size=HEADING_FONT_SIZE - 2,
            color=PRIMARY_RED,
            weight=BOLD
        ).next_to(target, DOWN, buff=0.35)
        
        # SMART Objectives title at 0:27
        self.play(Write(objectives_title), run_time=0.8)
        
        # SMART acronym
        smart_items = [
            ("S", "Specific", PRIMARY_RED),
            ("M", "Measurable", ACCENT_RED),
            ("A", "Achievable", PRIMARY_RED),
            ("R", "Relevant", ACCENT_RED),
            ("T", "Time-bound", PRIMARY_RED)
        ]
        
        smart_group = VGroup()
        for letter, word, color in smart_items:
            letter_text = Text(
                letter,
                font_size=28,
                color=color,
                weight=BOLD
            )
            word_text = Text(
                word,
                font_size=BODY_FONT_SIZE - 2,
                color=DARK_GREY
            )
            
            item = VGroup(letter_text, word_text).arrange(RIGHT, buff=0.3)
            smart_group.add(item)
        
        smart_group.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        smart_group.next_to(objectives_title, DOWN, buff=0.25)
        
        # Animate SMART appearing at specific times
        # After title (ends at ~27.8s):
        # S at 0:29
        self.wait(1.2)
        self.play(FadeIn(smart_group[0][0], scale=1.2), Write(smart_group[0][1]), run_time=0.6)  # ends ~29.6
        # M at 0:32
        self.wait(2.4)
        self.play(FadeIn(smart_group[1][0], scale=1.2), Write(smart_group[1][1]), run_time=0.6)  # ends ~32.6
        # A at 0:36
        self.wait(3.4)
        self.play(FadeIn(smart_group[2][0], scale=1.2), Write(smart_group[2][1]), run_time=0.6)  # ends ~36.6
        # R at 0:39
        self.wait(2.4)
        self.play(FadeIn(smart_group[3][0], scale=1.2), Write(smart_group[3][1]), run_time=0.6)  # ends ~39.6
        # T at 0:42
        self.wait(2.4)
        self.play(FadeIn(smart_group[4][0], scale=1.2), Write(smart_group[4][1]), run_time=0.6)
        
        self.wait(5)


class Scene3_ProjectCharter(Scene):
    """Scene 3: Project Charter (problem statement, goals, stakeholders)"""
    
    def construct(self):
        self.camera.background_color = BG_COLOR
        
        # Title
        title = Text(
            "Project Charter",
            font_size=TITLE_FONT_SIZE,
            color=TITLE_COLOR,
            weight=BOLD
        ).to_edge(UP, buff=0.8)
        
        subtitle = Text(
            "The Foundation of Your Project",
            font_size=SUBTITLE_FONT_SIZE,
            color=SUBTITLE_COLOR
        ).next_to(title, DOWN, buff=0.2)
        
        # Title at 0:01
        self.wait(1.0)
        self.play(Write(title), run_time=0.8)
        
        # Subtitle at 0:03
        self.wait(2.0)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=0.8)
        
        # Hold until doc at 0:06
        self.wait(2.2)
        
        # Create document icon
        doc_rect = RoundedRectangle(
            width=2,
            height=2.5,
            corner_radius=0.1,
            color=PRIMARY_RED,
            fill_opacity=0.1,
            stroke_width=4
        )
        
        # Lines on document
        lines = VGroup(*[
            Line(LEFT*0.6, RIGHT*0.6, color=MEDIUM_GREY, stroke_width=2)
            for _ in range(5)
        ]).arrange(DOWN, buff=0.25).move_to(doc_rect.get_center())
        
        document = VGroup(doc_rect, lines).scale(0.6).next_to(subtitle, DOWN, buff=0.3)
        
        # Red note/document at 0:06
        self.play(
            Create(doc_rect),
            LaggedStart(*[Create(line) for line in lines], lag_ratio=0.2),
            run_time=0.8
        )
        
        # 'Key Components' at 0:11
        self.wait(5.2)
        
        # Key components title
        components_title = Text(
            "Key Components:",
            font_size=HEADING_FONT_SIZE,
            color=DARK_GREY,
            weight=BOLD
        ).next_to(document, DOWN, buff=0.3)
        
        self.play(FadeIn(components_title, shift=UP*0.2), run_time=0.6)
        
        # Charter components with interactive boxes
        components = [
            ("Problem Statement", "What needs to be fixed?"),
            ("Project Goals", "What will success look like?"),
            ("Stakeholders", "Who is involved?"),
            ("Scope", "What's included and excluded?"),
            ("Timeline", "When will it be completed?"),
            ("Resources", "What do we need?")
        ]
        
        # Prepare component groups
        comp_groups = []
        for i, (comp, desc) in enumerate(components):
            box = RoundedRectangle(width=5, height=1.2, corner_radius=0.15, color=PRIMARY_RED, fill_opacity=0.15, stroke_width=4)
            comp_text = Text(comp, font_size=HEADING_FONT_SIZE - 2, color=PRIMARY_RED, weight=BOLD).move_to(box.get_top() + DOWN*0.35)
            desc_text = Text(desc, font_size=BODY_FONT_SIZE - 2, color=DARK_GREY, slant=ITALIC).next_to(comp_text, DOWN, buff=0.15)
            g = VGroup(box, comp_text, desc_text)
            g.next_to(components_title, DOWN, buff=0.5)
            comp_groups.append(g)
        
        # Timed appearances for each component
        current = None
        
        # 0:13 Problem Statement (start of FadeIn at exactly 13s)
        self.wait(1.4)
        self.play(FadeIn(comp_groups[0], shift=UP*0.4), run_time=0.6)
        current = comp_groups[0]
        
        # 0:19 Project Goals
        self.wait(5.4)
        self.play(FadeOut(current, shift=UP*0.4, scale=0.98), FadeIn(comp_groups[1], shift=UP*0.4), run_time=0.6)
        current = comp_groups[1]
        
        # 0:25 Stakeholders
        self.wait(5.4)
        self.play(FadeOut(current, shift=UP*0.4, scale=0.98), FadeIn(comp_groups[2], shift=UP*0.4), run_time=0.6)
        current = comp_groups[2]
        
        # 0:32 Scope
        self.wait(6.4)
        self.play(FadeOut(current, shift=UP*0.4, scale=0.98), FadeIn(comp_groups[3], shift=UP*0.4), run_time=0.6)
        current = comp_groups[3]
        
        # 0:40 Timeline
        self.wait(7.4)
        self.play(FadeOut(current, shift=UP*0.4, scale=0.98), FadeIn(comp_groups[4], shift=UP*0.4), run_time=0.6)
        current = comp_groups[4]
        
        # 0:46 Resources (stay until audio ends)
        self.wait(4.4)
        self.play(FadeOut(current, shift=UP*0.4, scale=0.98), FadeIn(comp_groups[5], shift=UP*0.4), run_time=0.6)
        
        # Hold on 'Resources'; do not fade out so it remains until audio end in merge
        self.wait(6)


class Scene4_VoiceOfCustomer(Scene):
    """Scene 4: Voice of Customer (VoC) & Critical to Quality (CTQ) requirements"""
    
    def construct(self):
        self.camera.background_color = BG_COLOR
        
        # Title
        title = Text(
            "Voice of Customer (VoC)",
            font_size=TITLE_FONT_SIZE,
            color=TITLE_COLOR,
            weight=BOLD
        ).to_edge(UP, buff=0.8)
        
        subtitle = Text(
            "Understanding Customer Needs",
            font_size=SUBTITLE_FONT_SIZE,
            color=SUBTITLE_COLOR
        ).next_to(title, DOWN, buff=0.3)
        
        # Title at 0:01
        self.wait(1.0)
        self.play(Write(title), run_time=0.6)
        
        # Subtitle at 0:02
        self.wait(0.4)
        self.play(FadeIn(subtitle, shift=UP*0.2), run_time=0.4)
        
        # Customer icon (person with speech bubble)
        head = Circle(radius=0.35, color=PRIMARY_RED, fill_opacity=0.3, stroke_width=3)
        body = Line(
            start=head.get_bottom(),
            end=head.get_bottom() + DOWN*0.8,
            color=PRIMARY_RED,
            stroke_width=4
        )
        
        # Speech bubble
        bubble = RoundedRectangle(
            width=1.6,
            height=1,
            corner_radius=0.15,
            color=ACCENT_RED,
            fill_opacity=0.2,
            stroke_width=3
        ).next_to(head, RIGHT, buff=0.4).shift(UP*0.2)
        
        bubble_tail = Polygon(
            bubble.get_left() + LEFT*0.1,
            bubble.get_left() + LEFT*0.3 + DOWN*0.2,
            bubble.get_left() + DOWN*0.1,
            color=ACCENT_RED,
            fill_opacity=0.2,
            stroke_width=3
        )
        
        customer_icon = VGroup(head, body, bubble, bubble_tail).scale(0.7)
        customer_icon.next_to(subtitle, DOWN, buff=0.8).shift(LEFT*2.5)
        
        # Customer + speech bubble at 0:06
        self.wait(3.6)
        self.play(
            LaggedStart(
                Create(head),
                Create(body),
                Create(bubble),
                Create(bubble_tail),
                lag_ratio=0.25
            ),
            run_time=0.8
        )
        
        # VoC text in bubble
        voc_text = Text("Needs\n& Wants", font_size=18, color=DARK_GREY)
        voc_text.move_to(bubble.get_center())
        self.play(FadeIn(voc_text, scale=0.8), run_time=0.3)
        
        # Arrow pointing to CTQ
        arrow = Arrow(
            start=customer_icon.get_right() + RIGHT*0.3,
            end=customer_icon.get_right() + RIGHT*2,
            color=PRIMARY_RED,
            stroke_width=6,
            buff=0
        )
        
        # Arrow at 0:10
        self.wait(0.4)
        self.play(GrowArrow(arrow), run_time=0.6)
        
        # CTQ Box - INCREASED SIZE to fit content properly
        ctq_box = RoundedRectangle(
            width=3.2,
            height=2.5,
            corner_radius=0.2,
            color=PRIMARY_RED,
            fill_opacity=0.15,
            stroke_width=4
        ).next_to(arrow, RIGHT, buff=0.3)
        
        ctq_title = Text(
            "CTQ Requirements",
            font_size=HEADING_FONT_SIZE - 8,
            color=PRIMARY_RED,
            weight=BOLD
        ).move_to(ctq_box.get_top() + DOWN*0.5)
        
        # CTQ box + title at 0:15 (nudge later to correct early start)
        self.wait(5.0)
        self.play(Create(ctq_box), Write(ctq_title), run_time=0.6)
        
        # CTQ characteristics
        ctq_items = VGroup(
            Text("✓ Measurable", font_size=20, color=DARK_GREY),
            Text("✓ Specific", font_size=20, color=DARK_GREY),
            Text("✓ Actionable", font_size=20, color=DARK_GREY)
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        ctq_items.next_to(ctq_title, DOWN, buff=0.35)
        
        # Bullets at 0:21, 0:24, 0:28 (relative to CTQ play end)
        # CTQ ends 0.6s after its start; schedule waits accordingly
        self.wait(5.4)
        self.play(FadeIn(ctq_items[0], shift=RIGHT*0.2), run_time=0.4)
        self.wait(2.6)
        self.play(FadeIn(ctq_items[1], shift=RIGHT*0.2), run_time=0.4)
        self.wait(3.6)
        self.play(FadeIn(ctq_items[2], shift=RIGHT*0.2), run_time=0.4)
        
        # Example transformation - positioned in lower middle area
        example_label = Text(
            "Example:",
            font_size=BODY_FONT_SIZE,
            color=ACCENT_RED,
            weight=BOLD
        ).shift(DOWN*1.5)
        
        # 'Example' at 0:33
        self.wait(4.0)
        self.play(FadeIn(example_label, shift=UP*0.2), run_time=0.5)
        
        # VoC example
        voc_example = Text(
            '"Fast service"',
            font_size=BODY_FONT_SIZE,
            color=DARK_GREY,
            slant=ITALIC
        ).next_to(example_label, DOWN, buff=0.35).shift(LEFT*2.5)
        
        # Arrow
        example_arrow = Arrow(
            start=voc_example.get_right() + RIGHT*0.2,
            end=voc_example.get_right() + RIGHT*1.2,
            color=ACCENT_RED,
            stroke_width=4
        )
        
        # CTQ example
        ctq_example = Text(
            '"Wait time < 5 minutes"',
            font_size=BODY_FONT_SIZE,
            color=PRIMARY_RED,
            weight=BOLD
        ).next_to(example_arrow, RIGHT, buff=0.2)
        
        # 'Fast service' at 0:35
        self.wait(2.0)
        self.play(Write(voc_example), run_time=0.5)
        # Arrow at 0:40
        self.wait(5.0)
        self.play(GrowArrow(example_arrow), run_time=0.5)
        # 'Wait time < 5 minutes' at 0:44 (stay on screen until audio end)
        self.wait(4.0)
        self.play(Write(ctq_example), run_time=0.6)
        
        # Hold to allow merge to align with full audio length
        self.wait(6)


class Scene5_SIPOC(Scene):
    """Scene 5: SIPOC diagramming (Suppliers, Inputs, Process, Outputs, Customers)"""
    
    def construct(self):
        self.camera.background_color = BG_COLOR
        
        # Title
        title = Text(
            "SIPOC Diagram",
            font_size=TITLE_FONT_SIZE,
            color=TITLE_COLOR,
            weight=BOLD
        ).to_edge(UP, buff=0.8)
        
        subtitle = Text(
            "High-Level Process Mapping",
            font_size=SUBTITLE_FONT_SIZE,
            color=SUBTITLE_COLOR
        ).next_to(title, DOWN, buff=0.2)
        
        # Title at 0:00 (instant add)
        self.add(title)
        # Subtitle at 0:02
        self.wait(2.0)
        self.play(FadeIn(subtitle, shift=UP*0.2), run_time=0.4)
        
        # SIPOC components
        sipoc_elements = [
            ("S", "Suppliers", "Who provides inputs?"),
            ("I", "Inputs", "What is needed?"),
            ("P", "Process", "What are the steps?"),
            ("O", "Outputs", "What is produced?"),
            ("C", "Customers", "Who receives output?")
        ]
        
        sipoc_boxes = VGroup()
        
        for letter, word, question in sipoc_elements:
            # Box - INCREASED SIZE to fit text properly
            box = Rectangle(
                width=1.85,
                height=1.75,
                color=PRIMARY_RED,
                fill_opacity=0.1,
                stroke_width=3
            )
            
            # Letter (large)
            letter_text = Text(
                letter,
                font_size=32,
                color=PRIMARY_RED,
                weight=BOLD
            ).move_to(box.get_top() + DOWN*0.35)
            
            # Word
            word_text = Text(
                word,
                font_size=BODY_FONT_SIZE - 4,
                color=DARK_GREY,
                weight=BOLD
            ).next_to(letter_text, DOWN, buff=0.12)
            
            # Question
            question_text = Text(
                question,
                font_size=SMALL_FONT_SIZE - 8,
                color=MEDIUM_GREY,
                slant=ITALIC
            ).next_to(word_text, DOWN, buff=0.1)
            
            sipoc_group = VGroup(box, letter_text, word_text, question_text)
            sipoc_boxes.add(sipoc_group)
        
        # Arrange horizontally
        sipoc_boxes.arrange(RIGHT, buff=0.2)
        sipoc_boxes.scale(0.72).next_to(subtitle, DOWN, buff=0.4)
        
        # Animate SIPOC elements at exact times
        # 0:11 Suppliers (index 0)
        box, letter, word, question = sipoc_boxes[0]
        self.wait(8.0)  # from ~2.4s to ~10.4s
        self.play(Create(box), run_time=0.3)
        self.play(Write(letter), run_time=0.2)
        self.play(FadeIn(word, shift=UP*0.2), FadeIn(question, shift=UP*0.2), run_time=0.3)
        
        # 0:15 Inputs (index 1)
        box, letter, word, question = sipoc_boxes[1]
        self.wait(3.6)
        self.play(Create(box), run_time=0.3)
        self.play(Write(letter), run_time=0.2)
        self.play(FadeIn(word, shift=UP*0.2), FadeIn(question, shift=UP*0.2), run_time=0.3)
        
        # 0:21 Process (index 2)
        box, letter, word, question = sipoc_boxes[2]
        self.wait(5.8)
        self.play(Create(box), run_time=0.3)
        self.play(Write(letter), run_time=0.2)
        self.play(FadeIn(word, shift=UP*0.2), FadeIn(question, shift=UP*0.2), run_time=0.3)
        
        # 0:27 Outputs (index 3)
        box, letter, word, question = sipoc_boxes[3]
        self.wait(6.0)
        self.play(Create(box), run_time=0.3)
        self.play(Write(letter), run_time=0.2)
        self.play(FadeIn(word, shift=UP*0.2), FadeIn(question, shift=UP*0.2), run_time=0.3)
        
        # 0:32 Customers (index 4)
        box, letter, word, question = sipoc_boxes[4]
        self.wait(4.6)
        self.play(Create(box), run_time=0.3)
        self.play(Write(letter), run_time=0.2)
        self.play(FadeIn(word, shift=UP*0.2), FadeIn(question, shift=UP*0.2), run_time=0.3)
        
        # Benefits text
        benefits_title = Text(
            "Benefits:",
            font_size=HEADING_FONT_SIZE,
            color=DARK_GREY,
            weight=BOLD
        ).next_to(sipoc_boxes, DOWN, buff=0.6)
        
        benefits = VGroup(
            Text("• Clear process boundaries", font_size=SMALL_FONT_SIZE, color=DARK_GREY),
            Text("• Identifies key stakeholders", font_size=SMALL_FONT_SIZE, color=DARK_GREY),
            Text("• Common understanding", font_size=SMALL_FONT_SIZE, color=DARK_GREY)
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        benefits.next_to(benefits_title, DOWN, buff=0.3)
        
        # 0:42 Benefits subtitle
        self.wait(9.0)
        self.play(FadeIn(benefits_title, shift=UP*0.2), run_time=0.4)
        
        # 0:44 first bullet
        self.wait(2.0)
        self.play(FadeIn(benefits[0], shift=RIGHT*0.2), run_time=0.3)
        # 0:46 second bullet
        self.wait(2.0)
        self.play(FadeIn(benefits[1], shift=RIGHT*0.2), run_time=0.3)
        # 0:49 third bullet
        self.wait(3.0)
        self.play(FadeIn(benefits[2], shift=RIGHT*0.2), run_time=0.3)
        
        # Hold to allow merge to align with full audio length
        self.wait(6)


# Closing scene for Module 2
class Scene6_Module2Closing(Scene):
    """Closing scene for Module 2"""
    
    def construct(self):
        self.camera.background_color = BG_COLOR
        
        # Main title - shifted up more to center content better
        title = Text(
            "Module 2 Complete!",
            font_size=TITLE_FONT_SIZE,
            color=TITLE_COLOR,
            weight=BOLD
        ).shift(UP*2.3)
        
        # Title at 0:01
        self.wait(1.0)
        self.play(Write(title), run_time=0.6)
        
        # Checkmark at 0:02
        checkmark = Text("✓", font_size=90, color=PRIMARY_RED, weight=BOLD)
        checkmark.next_to(title, DOWN, buff=0.3)
        self.wait(0.4)
        self.play(FadeIn(checkmark, scale=0.5), run_time=0.4)
        
        # Summary at 0:04
        summary = Text(
            "You've learned the Define Phase",
            font_size=SUBTITLE_FONT_SIZE,
            color=DARK_GREY
        ).next_to(checkmark, DOWN, buff=0.3)
        self.wait(1.2)
        self.play(FadeIn(summary, shift=UP*0.3), run_time=0.5)
        
        # Key topics covered
        topics = VGroup(
            Text("✓ Identifying Opportunities", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("✓ Project Scope & Objectives", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("✓ Project Charter", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("✓ Voice of Customer & CTQ", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("✓ SIPOC Diagram", font_size=BODY_FONT_SIZE, color=DARK_GREY)
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        topics.next_to(summary, DOWN, buff=0.35)
        
        # Bullets timed precisely
        # 0:07 Identifying Opportunities
        self.wait(2.5)
        self.play(FadeIn(topics[0], shift=RIGHT*0.3), run_time=0.5)
        # 0:11 Project Scope & Objectives
        self.wait(3.5)
        self.play(FadeIn(topics[1], shift=RIGHT*0.3), run_time=0.5)
        # 0:14 Project Charter
        self.wait(3.0)
        self.play(FadeIn(topics[2], shift=RIGHT*0.3), run_time=0.5)
        # 0:18 Voice of Customer & CTQ
        self.wait(3.5)
        self.play(FadeIn(topics[3], shift=RIGHT*0.3), run_time=0.5)
        # 0:23 SIPOC Diagram
        self.wait(4.5)
        self.play(FadeIn(topics[4], shift=RIGHT*0.3), run_time=0.5)
        
        # Next module teaser - positioned below the topics list
        next_text = Text(
            "Next: Module 3 - Measure Phase",
            font_size=HEADING_FONT_SIZE,
            color=ACCENT_RED,
            slant=ITALIC
        ).next_to(topics, DOWN, buff=0.5)
        
        # Next text at 0:30
        self.wait(6.4)
        self.play(FadeIn(next_text, shift=UP*0.2), run_time=0.6)
        
        # Hold to allow merge to align with full audio length
        self.wait(6)
