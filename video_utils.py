import cv2
import numpy as np

def extract_frames(video_path, frame_interval=10):
    cap = cv2.VideoCapture(video_path)
    frames = []
    count = 0
    max_frames = 30

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if count % frame_interval == 0:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = cv2.resize(frame, (96,96))
            frame = frame / 255.0
            frames.append(frame)

        if len(frames) >= max_frames:
            break

        count += 1

    cap.release()

    if len(frames) == 0:
        return None

    return np.array(frames)
