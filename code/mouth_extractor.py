"""
mouth_extractor.py

Extract mouth thumbnails from a movie.
"""

import cv2
import config


class MouthExtractor:

    def __init__(self, movie_file):

        self.cap = cv2.VideoCapture(str(movie_file))

        if not self.cap.isOpened():
            raise RuntimeError(f"Couldn't open {movie_file}")

    def close(self):
        self.cap.release()

    def get_mouth(self, frame_number):

        self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)

        ok, frame = self.cap.read()

        if not ok:
            return None

        roi = frame[
            config.ROI_Y:config.ROI_Y + config.ROI_HEIGHT,
            config.ROI_X:config.ROI_X + config.ROI_WIDTH
        ]

        return roi