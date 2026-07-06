"""
renderer.py

Performance Sheet Renderer
"""

import cv2
import numpy as np

import config


# --------------------------------------------------------
# Layout
# --------------------------------------------------------

LEFT = 160
RIGHT = 80

TOP = 60

FRAME_WIDTH = 90

ROWS = {
    "dialogue": 60,
    "waveform": 120,
    "frames": 180,
    "phonemes": 220,
    "mouth": 270,
    "hold": 390,
    "body": 440,
    "head": 490,
    "eyes": 540,
    "misc": 590,
}


class Renderer:

    def __init__(self):

        self.page = np.full(
            (
                config.PAGE_HEIGHT,
                config.PAGE_WIDTH,
                3
            ),
            255,
            dtype=np.uint8
        )

    # ----------------------------------------------------

    def draw_grid(self):

        x0 = LEFT
        x1 = LEFT + FRAME_WIDTH * 24

        #
        # Horizontal lines
        #

        for row in ROWS.values():

            cv2.line(
                self.page,
                (LEFT, row),
                (x1, row),
                (210, 210, 210),
                1
            )

        #
        # Bottom line
        #

        cv2.line(
            self.page,
            (LEFT, 640),
            (x1, 640),
            (210, 210, 210),
            1
        )

        #
        # Vertical frame lines
        #

        for i in range(25):

            x = LEFT + i * FRAME_WIDTH

            cv2.line(
                self.page,
                (x, ROWS["frames"]),
                (x, 640),
                (220, 220, 220),
                1
            )

        #
        # Left labels
        #

        labels = [
            ("Dialogue", ROWS["dialogue"] + 18),
            ("Waveform", ROWS["waveform"] + 18),
            ("Frame", ROWS["frames"] + 18),
            ("Phoneme", ROWS["phonemes"] + 18),
            ("Mouth", ROWS["mouth"] + 18),
            ("Hold", ROWS["hold"] + 18),
            ("Body", ROWS["body"] + 18),
            ("Head", ROWS["head"] + 18),
            ("Eyes", ROWS["eyes"] + 18),
            ("Misc", ROWS["misc"] + 18),
        ]

        for text, y in labels:

            cv2.putText(
                self.page,
                text,
                (20, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (0, 0, 0),
                1
            )

        #
        # Frame Numbers
        #

        for i in range(24):

            x = LEFT + i * FRAME_WIDTH

            cv2.putText(
                self.page,
                str(i),
                (x + 34, ROWS["frames"] + 18),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (0, 0, 0),
                1
            )

    # ----------------------------------------------------

    def draw_dialogue(self, text):

        cv2.putText(
            self.page,
            text,
            (LEFT + 10, ROWS["dialogue"] + 18),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (0, 0, 0),
            2
        )

    # ----------------------------------------------------

    def draw_mouths(self, performance_page):

        thumb_w = 70
        thumb_h = 50

        for event in performance_page.mouth_events:

            frame = event.frame - performance_page.start_frame

            x = LEFT + frame * FRAME_WIDTH + 10

            y = ROWS["mouth"] + 8

            thumb = cv2.resize(
                event.image,
                (thumb_w, thumb_h)
            )

            self.page[
                y:y + thumb_h,
                x:x + thumb_w
            ] = thumb

            #
            # Hold Bar
            #

            hold_end = x + FRAME_WIDTH * event.hold_length

            cv2.line(
                self.page,
                (x + thumb_w + 5, ROWS["hold"] + 20),
                (hold_end - 5, ROWS["hold"] + 20),
                (0, 0, 0),
                2
            )

    # ----------------------------------------------------

    def save(self, filename):

        cv2.imwrite(filename, self.page)