import cv2
import os

input_real = "original_videos/real"
input_fake = "original_videos/fake"

output_real = "dataset/train/real"
output_fake = "dataset/train/fake"

os.makedirs(output_real, exist_ok=True)
os.makedirs(output_fake, exist_ok=True)

def extract(video_folder, output_folder):

    for video in os.listdir(video_folder):

        video_path = os.path.join(video_folder, video)
        cap = cv2.VideoCapture(video_path)

        frame_count = 0
        saved_frames = 0
        max_frames = 50

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            if frame_count % 10 == 0:

                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame = cv2.resize(frame, (96,96))

                frame_name = f"{video}_{frame_count}.jpg"
                cv2.imwrite(os.path.join(output_folder, frame_name), frame)

                saved_frames += 1

            if saved_frames >= max_frames:
                break

            frame_count += 1

        cap.release()

extract(input_real, output_real)
extract(input_fake, output_fake)

print("Frames extracted successfully")