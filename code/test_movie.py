import cv2

movie_path = "../input/500.mov"

cap = cv2.VideoCapture(movie_path)

if not cap.isOpened():
    raise RuntimeError(f"Couldn't open {movie_path}")

ret, frame = cap.read()

if not ret:
    raise RuntimeError("Couldn't read first frame.")

cv2.imwrite("../output/frame0000.png", frame)

cap.release()

print("Saved first frame to output/frame0000.png")