"""
Module 3: Measure Phase - Six Sigma Training Series
Contains 8 scenes following Module 2 style and conventions
"""

from manim import *
import sys
import os

# Add parent directory to path to import shared config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import *


class Scene0_Module3Intro(Scene):
    """Intro scene for Module 3 - Measure Phase (matches Module 2 intro style)"""
    def construct(self):
        self.camera.background_color = BG_COLOR

        module_text = Text(
            "Module 3: Measure Phase",
            font_size=48,
            color=TITLE_COLOR,
            weight=BOLD,
        ).to_edge(UP, buff=1.2)
        # Color just the prefix
        module_text[0:9].set_color(PRIMARY_RED)  # "Module 3:"

        underline = Line(
            start=LEFT * 3.5,
            end=RIGHT * 3.5,
            color=PRIMARY_RED,
            stroke_width=4,
        ).next_to(module_text, DOWN, buff=0.2)

        # Title at 0:00 (instant add)
        self.add(module_text)
        # Underline shortly after
        self.wait(0.3)
        self.play(Create(underline), run_time=0.6)
        
        # Hold to allow merge to align video length to full narration
        self.wait(6)


class Scene1_TypesOfData(Scene):
    """Scene 1: Types of data: qualitative vs quantitative"""
    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text(
            "Types of Data",
            font_size=TITLE_FONT_SIZE,
            color=TITLE_COLOR,
            weight=BOLD,
        ).to_edge(UP, buff=0.8)
        subtitle = Text(
            "Qualitative vs Quantitative",
            font_size=SUBTITLE_FONT_SIZE,
            color=SUBTITLE_COLOR,
        ).next_to(title, DOWN, buff=0.2)

        # Title at 0:00 (instant)
        self.add(title)
        # Subtitle at 0:02
        self.wait(2.0)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=0.4)

        # Two columns
        left_box = RoundedRectangle(width=5.2, height=3.0, corner_radius=0.2, color=PRIMARY_RED, fill_opacity=0.08, stroke_width=4)
        right_box = RoundedRectangle(width=5.2, height=3.0, corner_radius=0.2, color=PRIMARY_RED, fill_opacity=0.08, stroke_width=4)
        group = VGroup(left_box, right_box).arrange(RIGHT, buff=0.5).next_to(subtitle, DOWN, buff=0.4)

        ql_title = Text("Qualitative", font_size=HEADING_FONT_SIZE-2, color=PRIMARY_RED, weight=BOLD).move_to(left_box.get_top()+DOWN*0.5)
        qn_title = Text("Quantitative", font_size=HEADING_FONT_SIZE-2, color=PRIMARY_RED, weight=BOLD).move_to(right_box.get_top()+DOWN*0.5)

        ql_bullets = VGroup(
            Text("• Descriptive (words)", font_size=SMALL_FONT_SIZE, color=DARK_GREY),
            Text("• Examples: reviews, categories", font_size=SMALL_FONT_SIZE, color=DARK_GREY),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).next_to(ql_title, DOWN, buff=0.3)

        qn_bullets = VGroup(
            Text("• Numeric (counts/measurements)", font_size=SMALL_FONT_SIZE, color=DARK_GREY),
            Text("• Examples: time, defects, cost", font_size=SMALL_FONT_SIZE, color=DARK_GREY),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).next_to(qn_title, DOWN, buff=0.3)

        # Qualitative box + title at 0:04
        self.wait(1.6)
        self.play(Create(left_box), Write(ql_title), run_time=0.6)
        # Qualitative bullet 1 at 0:07
        self.wait(2.4)
        self.play(FadeIn(ql_bullets[0], shift=UP*0.2), run_time=0.4)
        # Qualitative bullet 2 at 0:10
        self.wait(2.6)
        self.play(FadeIn(ql_bullets[1], shift=UP*0.2), run_time=0.4)

        # Quantitative box + title at 0:14
        self.wait(3.6)
        self.play(Create(right_box), Write(qn_title), run_time=0.6)
        # Quantitative bullet 1 at 0:17
        self.wait(2.4)
        self.play(FadeIn(qn_bullets[0], shift=UP*0.2), run_time=0.4)
        # Quantitative bullet 2 at 0:20
        self.wait(2.6)
        self.play(FadeIn(qn_bullets[1], shift=UP*0.2), run_time=0.4)

        # Hold to allow merge to match full narration length
        self.wait(6)


class Scene2_DataCollectionSummarization(Scene):
    """Scene 2: Data collection methods and summarization"""
    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Data Collection & Summarization", font_size=TITLE_FONT_SIZE, color=TITLE_COLOR, weight=BOLD).to_edge(UP, buff=0.8)
        subtitle = Text("Methods and Basic Statistics", font_size=SUBTITLE_FONT_SIZE, color=SUBTITLE_COLOR).next_to(title, DOWN, buff=0.2)

        # Title and subtitle at 0:00 (instant)
        self.add(title)
        self.add(subtitle)

        methods = VGroup(
            Text("• Check sheets, forms", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("• Observations, interviews", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("• System logs, sensors", font_size=BODY_FONT_SIZE, color=DARK_GREY),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).next_to(subtitle, DOWN, buff=0.4)

        # Absolute timing (seconds)
        current_t = 0.0
        # 0:02 first bullet
        self.wait(2.0 - current_t); current_t = 2.0
        self.add(methods[0])
        # 0:06 second bullet
        self.wait(6.0 - current_t); current_t = 6.0
        self.add(methods[1])
        # 0:11 third bullet
        self.wait(11.0 - current_t); current_t = 11.0
        self.add(methods[2])

        # Simple visual: mean/median tiles
        stats_title = Text("Summarize:", font_size=HEADING_FONT_SIZE, color=PRIMARY_RED, weight=BOLD).next_to(methods, DOWN, buff=0.6)
        tiles = VGroup(
            RoundedRectangle(width=2.4, height=1.0, corner_radius=0.15, color=PRIMARY_RED, fill_opacity=0.12, stroke_width=4),
            RoundedRectangle(width=2.4, height=1.0, corner_radius=0.15, color=PRIMARY_RED, fill_opacity=0.12, stroke_width=4),
            RoundedRectangle(width=2.4, height=1.0, corner_radius=0.15, color=PRIMARY_RED, fill_opacity=0.12, stroke_width=4),
        ).arrange(RIGHT, buff=0.3).next_to(stats_title, DOWN, buff=0.3)
        labels = VGroup(
            Text("Mean", font_size=SMALL_FONT_SIZE, color=DARK_GREY),
            Text("Median", font_size=SMALL_FONT_SIZE, color=DARK_GREY),
            Text("Std Dev", font_size=SMALL_FONT_SIZE, color=DARK_GREY),
        )
        for i, lab in enumerate(labels):
            lab.move_to(tiles[i].get_center())

        # 0:16 Summarize subtitle
        self.wait(16.0 - current_t); current_t = 16.0
        self.add(stats_title)
        # 0:23 Mean
        self.wait(23.0 - current_t); current_t = 23.0
        self.add(tiles[0], labels[0])
        # 0:25 Median
        self.wait(25.0 - current_t); current_t = 25.0
        self.add(tiles[1], labels[1])
        # 0:30 Std Dev
        self.wait(30.0 - current_t); current_t = 30.0
        self.add(tiles[2], labels[2])

        # Hold to allow merge to match full narration length
        self.wait(6)


class Scene3_SamplingTechniques(Scene):
    """Scene 3: Sampling techniques"""
    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Sampling Techniques", font_size=TITLE_FONT_SIZE, color=TITLE_COLOR, weight=BOLD).to_edge(UP, buff=0.8)
        subtitle = Text("How to choose a representative sample", font_size=SUBTITLE_FONT_SIZE, color=SUBTITLE_COLOR).next_to(title, DOWN, buff=0.2)
        # 0:00 Title (instant)
        self.add(title)
        # 0:06 Subtitle
        self.wait(6.0)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=0.4)

        techniques = [
            ("Random", "Equal chance"),
            ("Stratified", "By subgroups"),
            ("Systematic", "Every k-th"),
            ("Cluster", "Group-based"),
        ]

        rows = VGroup()
        for name, desc in techniques:
            box = RoundedRectangle(width=5.4, height=1.0, corner_radius=0.15, color=PRIMARY_RED, fill_opacity=0.12, stroke_width=4)
            t = Text(name, font_size=HEADING_FONT_SIZE-4, color=PRIMARY_RED, weight=BOLD).move_to(box.get_left()+RIGHT*1.2)
            d = Text(desc, font_size=SMALL_FONT_SIZE, color=DARK_GREY).next_to(t, RIGHT, buff=0.6)
            rows.add(VGroup(box, t, d))
        rows.arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(subtitle, DOWN, buff=0.4)

        # Absolute timed appearances for each row
        current_t = 6.0  # subtitle ended at 6s
        # 0:10 Random
        self.wait(10.0 - current_t); current_t = 10.0
        self.play(FadeIn(rows[0], shift=UP*0.2), run_time=0.4)
        # 0:17 Stratified
        self.wait(17.0 - current_t); current_t = 17.0
        self.play(FadeIn(rows[1], shift=UP*0.2), run_time=0.4)
        # 0:26 Systematic
        self.wait(26.0 - current_t); current_t = 26.0
        self.play(FadeIn(rows[2], shift=UP*0.2), run_time=0.4)
        # 0:33 Cluster
        self.wait(33.0 - current_t); current_t = 33.0
        self.play(FadeIn(rows[3], shift=UP*0.2), run_time=0.4)

        # Hold to allow merge to match full narration length
        self.wait(6)


class Scene4_ProcessMapping(Scene):
    """Scene 4: Process mapping & process flow charts"""
    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Process Mapping", font_size=TITLE_FONT_SIZE, color=TITLE_COLOR, weight=BOLD).to_edge(UP, buff=0.8)
        subtitle = Text("Process Flow Charts", font_size=SUBTITLE_FONT_SIZE, color=SUBTITLE_COLOR).next_to(title, DOWN, buff=0.2)
        # 0:00 title
        self.add(title)
        # 0:02 subtitle
        self.wait(2.0)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=0.4)

        # Simple flow: Start -> Step -> Decision -> End
        start = RoundedRectangle(width=1.8, height=0.9, corner_radius=0.45, color=PRIMARY_RED, fill_opacity=0.12, stroke_width=4)
        start_text = Text("Start", font_size=SMALL_FONT_SIZE, color=DARK_GREY).move_to(start)
        step = RoundedRectangle(width=2.4, height=1.0, corner_radius=0.15, color=PRIMARY_RED, fill_opacity=0.12, stroke_width=4)
        step_text = Text("Step", font_size=SMALL_FONT_SIZE, color=DARK_GREY).move_to(step)
        decision = Polygon(LEFT*1.2, UP*0.7, RIGHT*1.2, DOWN*0.7, color=PRIMARY_RED, fill_opacity=0.12, stroke_width=4)
        decision_text = Text("Decision?", font_size=SMALL_FONT_SIZE, color=DARK_GREY).move_to(decision)
        end = RoundedRectangle(width=1.8, height=0.9, corner_radius=0.45, color=PRIMARY_RED, fill_opacity=0.12, stroke_width=4)
        end_text = Text("End", font_size=SMALL_FONT_SIZE, color=DARK_GREY).move_to(end)

        row = VGroup(VGroup(start, start_text), VGroup(step, step_text), VGroup(decision, decision_text), VGroup(end, end_text)).arrange(RIGHT, buff=0.5).next_to(subtitle, DOWN, buff=0.5)
        arrows = VGroup(
            Arrow(row[0].get_right()+RIGHT*0.05, row[1].get_left()+LEFT*0.05, color=ACCENT_RED, stroke_width=4),
            Arrow(row[1].get_right()+RIGHT*0.05, row[2].get_left()+LEFT*0.05, color=ACCENT_RED, stroke_width=4),
            Arrow(row[2].get_right()+RIGHT*0.05, row[3].get_left()+LEFT*0.05, color=ACCENT_RED, stroke_width=4),
        )

        # Absolute timing for boxes
        current_t = 2.0  # subtitle completed at 2s
        # 0:06 Start
        self.wait(6.0 - current_t); current_t = 6.0
        self.play(Create(row[0][0]), Write(row[0][1]), run_time=0.4)
        # 0:08 Step
        self.wait(8.0 - current_t); current_t = 8.0
        self.play(Create(row[1][0]), Write(row[1][1]), run_time=0.4)
        # 0:10 Decision
        self.wait(10.0 - current_t); current_t = 10.0
        self.play(Create(row[2][0]), Write(row[2][1]), run_time=0.4)
        # 0:14 End
        self.wait(14.0 - current_t); current_t = 14.0
        self.play(Create(row[3][0]), Write(row[3][1]), run_time=0.4)

        # Draw arrows quickly after last box
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.15), run_time=0.6)

        # Hold to allow merge to match narration length
        self.wait(6)


class Scene5_CostOfQuality(Scene):
    """Scene 5: Cost of Quality (CoQ): prevention, appraisal, failure costs"""
    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Cost of Quality (CoQ)", font_size=TITLE_FONT_SIZE, color=TITLE_COLOR, weight=BOLD).to_edge(UP, buff=0.8)
        subtitle = Text("Prevention, Appraisal, Failure", font_size=SUBTITLE_FONT_SIZE, color=SUBTITLE_COLOR).next_to(title, DOWN, buff=0.2)
        # 0:00 Title
        self.add(title)
        # 0:05 Subtitle
        self.wait(5.0)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=0.4)

        cols = VGroup(
            RoundedRectangle(width=3.6, height=3.0, corner_radius=0.15, color=PRIMARY_RED, fill_opacity=0.08, stroke_width=4),
            RoundedRectangle(width=3.6, height=3.0, corner_radius=0.15, color=PRIMARY_RED, fill_opacity=0.08, stroke_width=4),
            RoundedRectangle(width=3.6, height=3.0, corner_radius=0.15, color=PRIMARY_RED, fill_opacity=0.08, stroke_width=4),
        ).arrange(RIGHT, buff=0.4).next_to(subtitle, DOWN, buff=0.4)
        heads = [
            Text("Prevention", font_size=HEADING_FONT_SIZE-4, color=PRIMARY_RED, weight=BOLD),
            Text("Appraisal", font_size=HEADING_FONT_SIZE-4, color=PRIMARY_RED, weight=BOLD),
            Text("Failure", font_size=HEADING_FONT_SIZE-4, color=PRIMARY_RED, weight=BOLD),
        ]
        items = [
            ["Training", "Standards"],
            ["Inspections", "Testing"],
            ["Internal rework", "External returns"],
        ]
        head_v = VGroup(); item_v = VGroup()
        for i, col in enumerate(cols):
            h = heads[i].move_to(col.get_top()+DOWN*0.5)
            head_v.add(h)
            its = VGroup(*[Text(f"• {t}", font_size=SMALL_FONT_SIZE, color=DARK_GREY) for t in items[i]]).arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(h, DOWN, buff=0.3)
            item_v.add(its)

        # Absolute timing control
        current_t = 5.0  # subtitle completed at 5s
        # 0:08 Prevention box + header
        self.wait(8.0 - current_t); current_t = 8.0
        self.play(Create(cols[0]), Write(head_v[0]), run_time=0.4)
        # 0:11 Training
        self.wait(11.0 - current_t); current_t = 11.0
        self.play(FadeIn(item_v[0][0], shift=UP*0.2), run_time=0.3)
        # 0:12 Standards
        self.wait(12.0 - current_t); current_t = 12.0
        self.play(FadeIn(item_v[0][1], shift=UP*0.2), run_time=0.3)

        # 0:13 Appraisal box + header
        self.wait(13.0 - current_t); current_t = 13.0
        self.play(Create(cols[1]), Write(head_v[1]), run_time=0.4)
        # 0:15 Inspections
        self.wait(15.0 - current_t); current_t = 15.0
        self.play(FadeIn(item_v[1][0], shift=UP*0.2), run_time=0.3)
        # 0:16 Testing
        self.wait(16.0 - current_t); current_t = 16.0
        self.play(FadeIn(item_v[1][1], shift=UP*0.2), run_time=0.3)

        # 0:18 Failure box + header
        self.wait(18.0 - current_t); current_t = 18.0
        self.play(Create(cols[2]), Write(head_v[2]), run_time=0.4)
        # 0:20 Internal rework
        self.wait(20.0 - current_t); current_t = 20.0
        self.play(FadeIn(item_v[2][0], shift=UP*0.2), run_time=0.3)
        # 0:22 External returns
        self.wait(22.0 - current_t); current_t = 22.0
        self.play(FadeIn(item_v[2][1], shift=UP*0.2), run_time=0.3)

        # Hold to allow merge to match narration length
        self.wait(6)


class Scene6_MSAIntro(Scene):
    """Scene 6: Measurement System Analysis (intro)"""
    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Measurement System Analysis", font_size=TITLE_FONT_SIZE, color=TITLE_COLOR, weight=BOLD).to_edge(UP, buff=0.8)
        subtitle = Text("Why trust your data?", font_size=SUBTITLE_FONT_SIZE, color=SUBTITLE_COLOR).next_to(title, DOWN, buff=0.2)
        # 0:00 Title
        self.add(title)
        # 0:05 Subtitle
        self.wait(5.0)
        self.play(FadeIn(subtitle, shift=UP*0.3), run_time=0.4)

        # Build sized boxes so each label fits neatly inside
        labels = ["Bias", "Linearity", "Stability", "Repeatability", "Reproducibility", "Resolution"]
        lbls = [Text(l, font_size=SMALL_FONT_SIZE-2, color=DARK_GREY) for l in labels]
        tiles = VGroup()
        for t in lbls:
            # Create a rounded rectangle sized to text with padding
            pad_w, pad_h = 0.9, 0.6
            box_w = max(3.2, t.width + pad_w)
            box_h = max(1.2, t.height + pad_h)
            rect = RoundedRectangle(width=box_w, height=box_h, corner_radius=0.18, color=PRIMARY_RED, fill_opacity=0.08, stroke_width=3)
            t.move_to(rect.get_center())
            tiles.add(VGroup(rect, t))

        # Arrange in a 2x3 grid with larger spacing
        tiles.arrange_in_grid(rows=2, cols=3, buff=0.35)
        tiles.next_to(subtitle, DOWN, buff=0.5)

        # Absolute timings for tiles in label order
        current_t = 5.0  # subtitle at 5s
        # 0:08 Bias (index 0)
        self.wait(8.0 - current_t); current_t = 8.0
        self.play(Create(tiles[0][0]), FadeIn(tiles[0][1], shift=UP*0.1), run_time=0.3)
        # 0:13 Linearity (index 1)
        self.wait(13.0 - current_t); current_t = 13.0
        self.play(Create(tiles[1][0]), FadeIn(tiles[1][1], shift=UP*0.1), run_time=0.3)
        # 0:18 Stability (index 2)
        self.wait(18.0 - current_t); current_t = 18.0
        self.play(Create(tiles[2][0]), FadeIn(tiles[2][1], shift=UP*0.1), run_time=0.3)
        # 0:22 Repeatability (index 3)
        self.wait(22.0 - current_t); current_t = 22.0
        self.play(Create(tiles[3][0]), FadeIn(tiles[3][1], shift=UP*0.1), run_time=0.3)
        # 0:27 Reproducibility (index 4)
        self.wait(27.0 - current_t); current_t = 27.0
        self.play(Create(tiles[4][0]), FadeIn(tiles[4][1], shift=UP*0.1), run_time=0.3)
        # 0:32 Resolution (index 5)
        self.wait(32.0 - current_t); current_t = 32.0
        self.play(Create(tiles[5][0]), FadeIn(tiles[5][1], shift=UP*0.1), run_time=0.3)

        # 0:36 Example line
        ex = Text("Example: 3 operators measure 10 parts twice", font_size=BODY_FONT_SIZE, color=ACCENT_RED).next_to(tiles, DOWN, buff=0.5)
        self.wait(36.0 - current_t); current_t = 36.0
        self.play(FadeIn(ex, shift=UP*0.2), run_time=0.4)

        # Hold to allow merge to match narration length
        self.wait(6)


class Scene7_Module3Closing(Scene):
    """Closing scene for Module 3"""
    def construct(self):
        self.camera.background_color = BG_COLOR

        title = Text("Module 3 Complete!", font_size=TITLE_FONT_SIZE, color=TITLE_COLOR, weight=BOLD).shift(UP*2.3)
        self.play(Write(title), run_time=1.2)
        self.wait(1.0)

        checkmark = Text("✓", font_size=90, color=PRIMARY_RED, weight=BOLD).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(checkmark, scale=0.5), run_time=0.8)

        summary = Text("You've learned the Measure Phase", font_size=SUBTITLE_FONT_SIZE, color=DARK_GREY).next_to(checkmark, DOWN, buff=0.3)
        self.play(FadeIn(summary, shift=UP*0.3), run_time=0.8)

        topics = VGroup(
            Text("✓ Types of Data", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("✓ Data Collection & Summarization", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("✓ Sampling Techniques", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("✓ Process Mapping", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("✓ Cost of Quality", font_size=BODY_FONT_SIZE, color=DARK_GREY),
            Text("✓ MSA (Intro)", font_size=BODY_FONT_SIZE, color=DARK_GREY),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(summary, DOWN, buff=0.35)

        for t in topics:
            self.play(FadeIn(t, shift=RIGHT*0.3), run_time=0.5)
            self.wait(0.5)

        next_text = Text("Next: Module 4 - Analyze Phase", font_size=HEADING_FONT_SIZE, color=ACCENT_RED, slant=ITALIC).next_to(topics, DOWN, buff=0.5)
        self.play(FadeIn(next_text, shift=UP*0.2), run_time=0.8)
        self.wait(1.5)
