# 🛡️ Aegis AI – Deepfake Video Detection System

## 📌 Overview
Aegis AI is a deep learning-based system designed to detect whether a video is real or fake (deepfake). The system uses a pretrained Xception Convolutional Neural Network to analyze video frames and provide predictions along with confidence scores.

---

## 🚀 Features
- Upload video files for analysis  
- Deepfake detection using Xception CNN  
- Frame extraction and preprocessing using OpenCV  
- Confidence score for predictions  
- Flask-based web interface  

---

## 🛠️ Tech Stack
- Python  
- TensorFlow / Keras  
- OpenCV  
- Flask  
- NumPy  

---

## 📂 Project Structure
```
aegis-ai/
│── app.py
│── model.py
│── train.py
│── video_utils.py
│── extract_frames_dataset.py
│── templates/
│── static/
│── uploads/
│── dataset/        (not included)
│── *.h5            (not included)
```

---

## ⚠️ Note on Model & Dataset
- The trained model file (`.h5`) is not included due to large size  
- The dataset is also not included  

To run this project:
- Train the model using `train.py` with your own dataset  
OR  
- Add a pretrained `.h5` model manually  

---

## ▶️ How to Run

1. Clone the repository
```
git clone https://github.com/your-username/aegis-ai.git
cd aegis-ai
```

2. Create virtual environment
```
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```
pip install tensorflow opencv-python flask numpy
```

4. Run the application
```
python app.py
```

5. Open in browser  
http://127.0.0.1:5000

---

## 🧠 How It Works
1. User uploads a video  
2. Frames are extracted using OpenCV  
3. Frames are resized and normalized  
4. Model predicts each frame  
5. Final result is generated  

---

## 📊 Output
- Prediction: REAL / FAKE  
- Confidence Score  

---

## 🔮 Future Improvements
- Real-time detection  
- Improved accuracy with larger datasets  
- Cloud deployment  
- Enhanced UI  

---

## 👩‍💻 Author
Benita Benny

---

## 📌 .gitignore (Recommended)
```
__pycache__/
*.h5
venv/
dataset/
uploads/
```
