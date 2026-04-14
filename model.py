import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from video_utils import extract_frames

# Load trained model
model = load_model("xception_best_model.h5")

def predict_video(video_path):

    frames = extract_frames(video_path)

    if frames is None or len(frames) == 0:
        return "ERROR", 0

    frames = np.array(frames)

    preds = model.predict(frames)

    score = np.mean(preds)

    if score > 0.5:
        return "FAKE", float(score)
    else:
        return "REAL", float(1 - score)