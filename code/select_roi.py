import cv2

MOVIE = "../input/500.mov"

# ----------------------------------------
# Open movie
# ----------------------------------------

cap = cv2.VideoCapture(MOVIE)

if not cap.isOpened():
    raise RuntimeError("Couldn't open movie.")

ret, frame = cap.read()

cap.release()

if not ret:
    raise RuntimeError("Couldn't read first frame.")

# ----------------------------------------
# Let the user choose a crop region
# ----------------------------------------

print()
print("==========================================")
print(" Draw a rectangle around the performance")
print(" Press ENTER when finished")
print(" Press C to cancel")
print("==========================================")
print()

roi = cv2.selectROI(
    "Select Performance Area",
    frame,
    showCrosshair=True,
    fromCenter=False
)

cv2.destroyAllWindows()

x, y, w, h = roi

print()
print("ROI Selected")
print("--------------------------")
print(f"x      = {x}")
print(f"y      = {y}")
print(f"width  = {w}")
print(f"height = {h}")
print()

print("Copy these values into config.py later.")