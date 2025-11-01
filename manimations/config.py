"""
Configuration file for Six Sigma video series
Defines color scheme, fonts, and common styling
"""

from manim import *

# Color Scheme: Red and White/Grey tones
PRIMARY_RED = "#C41E3A"  # Professional red
ACCENT_RED = "#E63946"   # Lighter red for highlights
DARK_GREY = "#2B2D42"    # Dark grey for text
MEDIUM_GREY = "#8D99AE"  # Medium grey
LIGHT_GREY = "#EDF2F4"   # Light grey background
WHITE = "#FFFFFF"
BLACK = "#000000"

# Background color
BG_COLOR = WHITE

# Text colors
TITLE_COLOR = PRIMARY_RED
SUBTITLE_COLOR = DARK_GREY
BODY_TEXT_COLOR = DARK_GREY
HIGHLIGHT_COLOR = ACCENT_RED

# Common sizes - Reduced for better fit
TITLE_FONT_SIZE = 44
SUBTITLE_FONT_SIZE = 32
HEADING_FONT_SIZE = 30
BODY_FONT_SIZE = 24
SMALL_FONT_SIZE = 20

# Animation timings - Increased for voiceover
FADE_IN_TIME = 0.8
FADE_OUT_TIME = 0.6
TRANSFORM_TIME = 1.0
PAUSE_TIME = 2.5

# Layout
TITLE_Y_POS = 3.2
SUBTITLE_Y_POS = 2.5
CONTENT_START_Y = 2.0
