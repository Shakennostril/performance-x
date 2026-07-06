import cv2
import numpy as np

import config
from mouth_extractor import MouthExtractor

extractor = MouthExtractor(config.MOVIE_FILE)

previous = None

THRESHOLD = 2.0

print()
print("Frame   Status")
print("-----------------------")

for frame in range(24):

    mouth = extractor.get_mouth(frame)

    if mouth is None:
        continue

    gray = cv2.cvtColor(mouth, cv2.COLOR_BGR2GRAY)

    if previous is None:

        print(f"{frame:04d}    NEW")

        filename = f"../output/mouth_{frame:04d}.png"
        cv2.imwrite(filename, mouth)

        previous = gray

        continue

    diff = cv2.absdiff(previous, gray)

    score = np.mean(diff)

    if score > THRESHOLD:

        print(f"{frame:04d}    NEW   ({score:.2f})")

        filename = f"../output/mouth_{frame:04d}.png"
        cv2.imwrite(filename, mouth)

        previous = gray

    else:

        print(f"{frame:04d}    HOLD  ({score:.2f})")

extractor.close()