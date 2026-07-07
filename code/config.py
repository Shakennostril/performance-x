"""
Performance X
Configuration
"""

from pathlib import Path

# -------------------------------------------------
# Project paths
# -------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CODE_DIR = PROJECT_ROOT / "code"
INPUT_DIR = PROJECT_ROOT / "input"
OUTPUT_DIR = PROJECT_ROOT / "output"
ASSETS_DIR = PROJECT_ROOT / "assets"

# -------------------------------------------------
# Input Files
# -------------------------------------------------

MOVIE_FILE = INPUT_DIR / "500.mov"
AUDIO_FILE = INPUT_DIR / "SwagHeroClip3.wav"

# -------------------------------------------------
# ROI
# -------------------------------------------------

ROI_X = 631
ROI_Y = 1598
ROI_WIDTH = 440
ROI_HEIGHT = 313

# -------------------------------------------------
# Timing
# -------------------------------------------------

FPS = 24
FRAMES_PER_PAGE = 24

# -------------------------------------------------
# Page
# -------------------------------------------------

PAGE_WIDTH = 3508
PAGE_HEIGHT = 2480