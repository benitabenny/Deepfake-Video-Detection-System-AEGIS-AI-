from flask import Flask, render_template, request, redirect, url_for
import os
from werkzeug.utils import secure_filename
from model import predict_video

app = Flask(__name__)

# ----------------------
# CONFIG
# ----------------------
UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"mp4", "avi", "mov", "mkv"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# ----------------------
# HELPER FUNCTION
# ----------------------
def allowed_file(filename):
    return "." in filename and \
           filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# ----------------------
# HOME (Landing Page)
# ----------------------
@app.route("/")
def home():
    return render_template("home.html")


# ----------------------
# ANALYZE PAGE (Upload + Prediction)
# ----------------------
@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    result = None
    confidence = None

    if request.method == "POST":
        if "video" not in request.files:
            return redirect(request.url)

        video = request.files["video"]

        if video.filename == "":
            return redirect(request.url)

        if video and allowed_file(video.filename):
            filename = secure_filename(video.filename)
            video_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            video.save(video_path)

            # Call your model
            result, confidence = predict_video(video_path)
            confidence = round(confidence * 100, 2)

    return render_template("analyze.html", result=result, confidence=confidence)


# ----------------------
# DASHBOARD (Future History Page)
# ----------------------
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# ----------------------
# ABOUT PAGE
# ----------------------
@app.route("/about")
def about():
    return render_template("about.html")


# ----------------------
# CONTACT PAGE
# ----------------------
@app.route("/contact")
def contact():
    return render_template("contact.html")


# ----------------------
# LOGIN PAGE
# ----------------------
@app.route("/login")
def login():
    return render_template("login.html")


# ----------------------
# SIGNUP PAGE
# ----------------------
@app.route("/signup")
def signup():
    return render_template("signup.html")


if __name__ == "__main__":
    app.run(debug=True)