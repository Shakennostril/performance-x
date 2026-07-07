"""
layout.py

Performance X
Page Layout Engine

All page geometry lives here.

Nothing in the renderer should contain hard-coded coordinates.
"""

from dataclasses import dataclass


# ---------------------------------------------------------
# Basic Rectangle
# ---------------------------------------------------------

@dataclass(frozen=True)
class Rect:

    x: int
    y: int
    width: int
    height: int

    @property
    def right(self):
        return self.x + self.width

    @property
    def bottom(self):
        return self.y + self.height

    @property
    def centre_x(self):
        return self.x + self.width // 2

    @property
    def centre_y(self):
        return self.y + self.height // 2


# ---------------------------------------------------------
# Layout
# ---------------------------------------------------------

class Layout:

    PAGE_WIDTH = 3508
    PAGE_HEIGHT = 2480

    LEFT_MARGIN = 180
    RIGHT_MARGIN = 80
    TOP_MARGIN = 60
    BOTTOM_MARGIN = 60

    LABEL_WIDTH = 170

    FRAME_COUNT = 24

    GRID_LEFT = LEFT_MARGIN + LABEL_WIDTH

    GRID_WIDTH = PAGE_WIDTH - GRID_LEFT - RIGHT_MARGIN

    FRAME_WIDTH = GRID_WIDTH // FRAME_COUNT

    ROW_HEIGHTS = {
        "dialogue": 70,
        "waveform": 120,
        "frames": 40,
        "phonemes": 60,
        "mouth": 180,
        "hold": 40,
        "body": 55,
        "head": 55,
        "eyes": 55,
        "misc": 55,
        "notes": 150,
    }

    def __init__(self):

        self.rows = {}

        y = self.TOP_MARGIN

        for name, height in self.ROW_HEIGHTS.items():

            self.rows[name] = Rect(
                self.GRID_LEFT,
                y,
                self.GRID_WIDTH,
                height
            )

            y += height

    # -------------------------------------------------

    def row(self, name):

        return self.rows[name]

    # -------------------------------------------------

    def frame(self, index):

        return Rect(
            self.GRID_LEFT + index * self.FRAME_WIDTH,
            self.row("frames").y,
            self.FRAME_WIDTH,
            self.row("notes").bottom - self.row("frames").y
        )

    # -------------------------------------------------

    def cell(self, row_name, frame):

        row = self.row(row_name)

        return Rect(
            self.GRID_LEFT + frame * self.FRAME_WIDTH,
            row.y,
            self.FRAME_WIDTH,
            row.height
        )

    # -------------------------------------------------

    def mouth_cell(self, frame):

        return self.cell("mouth", frame)

    # -------------------------------------------------

    def hold_cell(self, frame):

        return self.cell("hold", frame)

    # -------------------------------------------------

    def body_cell(self, frame):

        return self.cell("body", frame)

    # -------------------------------------------------

    def head_cell(self, frame):

        return self.cell("head", frame)

    # -------------------------------------------------

    def eyes_cell(self, frame):

        return self.cell("eyes", frame)

    # -------------------------------------------------

    def misc_cell(self, frame):

        return self.cell("misc", frame)