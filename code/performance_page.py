"""
performance_page.py

Data model for one Performance Sheet page.
One page = 24 frames (1 second at 24fps)
"""

from dataclasses import dataclass, field


# ---------------------------------------------------------
# Mouth Change Event
# ---------------------------------------------------------

@dataclass
class MouthEvent:
    """
    Represents a NEW mouth shape.

    We only store frames where the mouth changes.
    HOLD frames are implied.
    """

    frame: int

    # Cropped mouth image (OpenCV image / numpy array)
    image: object = None

    # Difference score that triggered the change
    score: float = 0.0

    # Number of frames this mouth is held
    hold_length: int = 0

    # Optional label
    label: str = "NEW"


# ---------------------------------------------------------
# Performance Page
# ---------------------------------------------------------

@dataclass
class PerformancePage:
    """
    Represents one printed performance sheet.
    """

    # Page Information

    page_number: int

    start_frame: int

    end_frame: int


    # Dialogue

    dialogue: str = ""


    # Audio

    waveform: object = None


    # One phoneme per frame (or empty)
    phonemes: list[str] = field(default_factory=list)


    # Mouth changes only
    mouth_events: list[MouthEvent] = field(default_factory=list)


    # Animator Notes

    body_notes: list[str] = field(
        default_factory=lambda: [""] * 24
    )

    head_notes: list[str] = field(
        default_factory=lambda: [""] * 24
    )

    eye_notes: list[str] = field(
        default_factory=lambda: [""] * 24
    )

    misc_notes: list[str] = field(
        default_factory=lambda: [""] * 24
    )


    # Freeform notes at bottom of page

    notes: str = ""