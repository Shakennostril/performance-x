"""
layout.py

Calculates where thumbnails should be placed on a page.
"""

from dataclasses import dataclass


@dataclass
class Rect:
    x: int
    y: int
    width: int
    height: int


class Layout:

    def __init__(
        self,
        page_width=2480,
        page_height=3508,
        margin=80,
        columns=4,
        thumb_width=500,
        thumb_height=281,
        h_gap=40,
        v_gap=80,
    ):

        self.page_width = page_width
        self.page_height = page_height
        self.margin = margin

        self.columns = columns

        self.thumb_width = thumb_width
        self.thumb_height = thumb_height

        self.h_gap = h_gap
        self.v_gap = v_gap

    def thumbnail_rect(self, index):

        col = index % self.columns
        row = index // self.columns

        x = self.margin + col * (self.thumb_width + self.h_gap)
        y = self.margin + row * (self.thumb_height + self.v_gap)

        return Rect(
            x=x,
            y=y,
            width=self.thumb_width,
            height=self.thumb_height,
        )