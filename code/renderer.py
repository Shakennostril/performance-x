"""
renderer.py

Performance X Renderer
Version 0.1.0
"""

from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

import cv2


class Renderer:

    # -----------------------------------------------------

    PAGE_WIDTH = 3508
    PAGE_HEIGHT = 2480

    LEFT_MARGIN = 180
    RIGHT_MARGIN = 80

    TOP_MARGIN = 60

    FRAME_COUNT = 24

    FRAME_WIDTH = 120

    ROWS = {
        "dialogue": 100,
        "waveform": 190,
        "frames": 330,
        "phonemes": 390,
        "mouth": 470,
        "hold": 670,
        "body": 780,
        "head": 880,
        "eyes": 980,
        "misc": 1080,
        "notes": 1200,
    }

    FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"

    # -----------------------------------------------------

    def __init__(self):

        self.page = Image.new(
            "RGB",
            (
                self.PAGE_WIDTH,
                self.PAGE_HEIGHT
            ),
            "white"
        )

        self.draw = ImageDraw.Draw(self.page)

        self.title_font = ImageFont.truetype(
            self.FONT,
            36
        )

        self.label_font = ImageFont.truetype(
            self.FONT,
            20
        )

        self.small_font = ImageFont.truetype(
            self.FONT,
            16
        )

    # -----------------------------------------------------

    def render(self, performance_page):

        self.draw_title()

        self.draw_grid()

        self.draw_dialogue(
            performance_page.dialogue
        )

        self.draw_mouth_events(
            performance_page
        )

    # -----------------------------------------------------

    def draw_title(self):

        self.draw.text(
            (40, 30),
            "Performance X",
            fill="black",
            font=self.title_font
        )

    # -----------------------------------------------------

    def draw_dialogue(self, dialogue):

        self.draw.text(
            (
                self.LEFT_MARGIN + 10,
                self.ROWS["dialogue"] + 10
            ),
            dialogue,
            fill="black",
            font=self.label_font
        )

    # -----------------------------------------------------

    def draw_grid(self):

        left = self.LEFT_MARGIN

        right = left + self.FRAME_COUNT * self.FRAME_WIDTH

        labels = [
            "Dialogue",
            "Waveform",
            "Frames",
            "Phonemes",
            "Mouth",
            "Hold",
            "Body",
            "Head",
            "Eyes",
            "Misc",
            "Notes"
        ]

        for label in labels:

            y = self.ROWS[label.lower()]

            self.draw.line(
                (
                    left,
                    y,
                    right,
                    y
                ),
                fill=(190, 190, 190),
                width=1
            )

            self.draw.text(
                (
                    30,
                    y + 8
                ),
                label,
                fill="black",
                font=self.label_font
            )

        #
        # Bottom
        #

        self.draw.line(
            (
                left,
                2200,
                right,
                2200
            ),
            fill=(190, 190, 190),
            width=1
        )

        #
        # Frame columns
        #

        for i in range(25):

            x = left + i * self.FRAME_WIDTH

            self.draw.line(
                (
                    x,
                    self.ROWS["frames"],
                    x,
                    2200
                ),
                fill=(220, 220, 220),
                width=1
            )

        #
        # Frame numbers
        #

        for i in range(24):

            x = left + i * self.FRAME_WIDTH

            self.draw.text(
                (
                    x + 48,
                    self.ROWS["frames"] + 12
                ),
                str(i),
                fill="black",
                font=self.small_font
            )

    # -----------------------------------------------------

    def draw_mouth_events(self, page):

        thumb_w = 90
        thumb_h = 70

        for event in page.mouth_events:

            frame = event.frame - page.start_frame

            x = self.LEFT_MARGIN + frame * self.FRAME_WIDTH + 15

            y = self.ROWS["mouth"] + 10

            #
            # OpenCV -> Pillow
            #

            rgb = cv2.cvtColor(
                event.image,
                cv2.COLOR_BGR2RGB
            )

            image = Image.fromarray(rgb)

            image = image.resize(
                (
                    thumb_w,
                    thumb_h
                )
            )

            self.page.paste(
                image,
                (
                    x,
                    y
                )
            )

            #
            # Hold Bar
            #

            x2 = x + event.hold_length * self.FRAME_WIDTH

            self.draw.line(
                (
                    x + thumb_w,
                    self.ROWS["hold"] + 20,
                    x2,
                    self.ROWS["hold"] + 20
                ),
                fill="black",
                width=3
            )

    # -----------------------------------------------------

    # -----------------------------------------------------

    def save(self, filename):

        self.page.save(str(filename))