
from flask import Flask, render_template, Response, jsonify, request
from flask import send_from_directory
import cv2
import os
import numpy as np
import pandas as pd
from pathlib import Path

from detector import process_frame
from status import get_status

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_FILE = BASE_DIR / "logs" / "events.csv"
EVIDENCE_DIR = BASE_DIR / "evidence"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/process_frame", methods=["POST"])
def process_webcam_frame():

    if "frame" not in request.files:
        return jsonify({"error": "No frame received"}), 400

    image_bytes = request.files["frame"].read()

    frame_array = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(frame_array, cv2.IMREAD_COLOR)

    if frame is None:
        return jsonify({"error": "Invalid image"}), 400

    # Resize frame to reduce processing time
    frame = cv2.resize(frame, (640, 480))

    processed_frame = process_frame(frame)

    success, buffer = cv2.imencode(".jpg", processed_frame)

    if not success:
        return jsonify({"error": "Image processing failed"}), 500

    return Response(
        buffer.tobytes(),
        mimetype="image/jpeg"
    )


@app.route("/status")
def status():
    return jsonify(get_status())


@app.route("/incidents")
def incidents():

    if not LOG_FILE.exists():
        return jsonify([])

    df = pd.read_csv(LOG_FILE)

    latest = df.tail(10)
    latest = latest.iloc[::-1]

    return latest.to_json(orient="records")


@app.route("/statistics")
def statistics():

    if not LOG_FILE.exists():
        return jsonify({})

    df = pd.read_csv(LOG_FILE)

    stats = {
        "total": len(df),
        "gun": len(df[df["Object"] == "gun"]),
        "knife": len(df[df["Object"] == "knife"]),
        "fire": len(df[df["Object"] == "fire"]),
        "smoke": len(df[df["Object"] == "smoke"]),
        "heavy": len(df[df["Object"] == "heavy-weapon"])
    }

    return jsonify(stats)


@app.route("/latest_evidence")
def latest_evidence():

    if not EVIDENCE_DIR.exists():
        return jsonify({"image": None})

    images = list(EVIDENCE_DIR.glob("*.jpg"))

    if len(images) == 0:
        return jsonify({"image": None})

    latest = max(images, key=os.path.getmtime)

    return jsonify({"image": latest.name})


@app.route("/evidence/<filename>")
def evidence(filename):

    return send_from_directory(
        EVIDENCE_DIR,
        filename
    )


if __name__ == "__main__":
    app.run(debug=True)
