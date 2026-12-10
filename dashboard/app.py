from flask import Flask, render_template, Response, jsonify
from flask import send_from_directory
import cv2
import os
from detector import get_frame
from status import get_status
import pandas as pd
from pathlib import Path
app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_FILE = BASE_DIR / "logs" / "events.csv"
EVIDENCE_DIR = BASE_DIR / "evidence"

def generate_frames():

    while True:

        frame = get_frame()

        if frame is None:
            break

        ret, buffer = cv2.imencode(".jpg", frame)

        frame_bytes = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            frame_bytes +
            b'\r\n'
        )




@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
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

    return latest.to_json(
        orient="records"
    )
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

    return jsonify({
        "image": latest.name
    })
@app.route("/evidence/<filename>")
def evidence(filename):

    return send_from_directory(
        EVIDENCE_DIR,
        filename
    )
if __name__ == "__main__":
    app.run(debug=True)
