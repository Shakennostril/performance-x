import config
import cv2
import numpy as np

from layout import Layout

# --------------------------------------------------
# Create blank page
# --------------------------------------------------

page = np.full(
    (3508, 2480, 3),
    255,
    dtype=np.uint8
)

layout = Layout()

# --------------------------------------------------
# Open movie
# --------------------------------------------------

movie = cv2.VideoCapture("../input/500.mov")

if not movie.isOpened():
    raise RuntimeError("Couldn't open movie.")

# Read first frame
ret, frame = movie.read()

if not ret:
    raise RuntimeError("Couldn't read frame.")

movie.release()

# --------------------------------------------------
# Resize frame to thumbnail size
# --------------------------------------------------

rect = layout.thumbnail_rect(0)

roi = frame[
    config.ROI_Y:config.ROI_Y + config.ROI_HEIGHT,
    config.ROI_X:config.ROI_X + config.ROI_WIDTH
]

thumb = cv2.resize(
    roi,
    (rect.width, rect.height),
    interpolation=cv2.INTER_AREA
)

# --------------------------------------------------
# Paste thumbnail onto page
# --------------------------------------------------

page[
    rect.y:rect.y + rect.height,
    rect.x:rect.x + rect.width
] = thumb

# Draw border

cv2.rectangle(
    page,
    (rect.x, rect.y),
    (rect.x + rect.width, rect.y + rect.height),
    (0, 0, 0),
    2
)

# Draw frame number

cv2.putText(
    page,
    "0000",
    (rect.x, rect.y - 15),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 0, 0),
    2
)

# --------------------------------------------------
# Save
# --------------------------------------------------

cv2.imwrite("../output/first_thumbnail.png", page)

print("Saved output/first_thumbnail.png")