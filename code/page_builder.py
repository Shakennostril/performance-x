"""
page_builder.py

Builds one PerformancePage from a movie.
"""

import cv2
import numpy as np

import config

from performance_page import PerformancePage, MouthEvent
from mouth_extractor import MouthExtractor


class PageBuilder:

    FRAMES_PER_PAGE = 24

    def __init__(self):

        self.extractor = MouthExtractor(config.MOVIE_FILE)

        # Mouth change threshold
        self.threshold = 2.0

    def close(self):

        self.extractor.close()

    def build(self, page_number: int) -> PerformancePage:

        start_frame = page_number * self.FRAMES_PER_PAGE
        end_frame = start_frame + self.FRAMES_PER_PAGE - 1

        page = PerformancePage(
            page_number=page_number,
            start_frame=start_frame,
            end_frame=end_frame
        )

        previous_binary = None
        last_event = None

        for frame in range(start_frame, end_frame + 1):

            mouth = self.extractor.get_mouth(frame)

            if mouth is None:
                continue

            gray = cv2.cvtColor(
                mouth,
                cv2.COLOR_BGR2GRAY
            )

            #
            # Ignore the white background.
            # Only compare the mouth drawing.
            #

            _, binary = cv2.threshold(
                gray,
                220,
                255,
                cv2.THRESH_BINARY_INV
            )

            #
            # First frame is always NEW
            #

            if previous_binary is None:

                event = MouthEvent(
                    frame=frame,
                    image=mouth,
                    score=999.0,
                    hold_length=1,
                    label="NEW"
                )

                page.mouth_events.append(event)

                previous_binary = binary
                last_event = event

                continue

            #
            # Compare against LAST CHANGED mouth
            #

            diff = cv2.absdiff(previous_binary, binary)

            score = float(np.mean(diff))

            if score > self.threshold:

                event = MouthEvent(
                    frame=frame,
                    image=mouth,
                    score=score,
                    hold_length=1,
                    label="NEW"
                )

                page.mouth_events.append(event)

                previous_binary = binary
                last_event = event

            else:

                #
                # Same mouth.
                # Increase hold length.
                #

                if last_event is not None:
                    last_event.hold_length += 1

        return page