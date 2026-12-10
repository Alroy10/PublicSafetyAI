import cv2
from ultralytics import YOLO

from threat_engine import get_threat, get_color
from alarm import start_alarm, stop_alarm
from evidence import save_evidence
from logger import log_event
from status import update_status

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "best.pt"

model = YOLO(str(MODEL_PATH))



# -----------------------
# Class-wise Confidence Thresholds
# -----------------------
CLASS_CONFIDENCE = {
    "gun": 0.80,
    "heavy-weapon": 0.60,
    "knife": 0.20,
    "fire": 0.45,
    "smoke": 0.40
}

# Open webcam
camera = cv2.VideoCapture(0)




def get_frame():

    success, frame = camera.read()

    if not success:
        return None


    

    results = model(
                frame,
                conf=0.25,
                iou=0.50,
                verbose=False
)

    danger_found = False
    highest_label = "None"
    highest_confidence = 0.0
    highest_threat = "SAFE"

    for result in results:

        for box in result.boxes:

            cls = int(box.cls[0])

            confidence = float(box.conf[0])

            label = model.names[cls]

            # -----------------------
            # Apply class-wise confidence threshold
            # -----------------------
            required_conf = CLASS_CONFIDENCE.get(label, 0.25)

            if confidence < required_conf:
                continue

            threat = get_threat(label)

            priority = {
                "UNKNOWN": 0,
                "WARNING": 1,
                "MEDIUM": 2,
                "HIGH": 3,
                "CRITICAL": 4
}

            if priority.get(threat, 0) > priority.get(highest_threat, 0):
                highest_label = label
                highest_confidence = confidence
                highest_threat = threat
            color = get_color(threat)

            if threat != "UNKNOWN":

                

                save_evidence(frame)

                log_event(
                    label,
                    confidence,
                    threat
                )
            if threat in ["CRITICAL"]:
                danger_found = True

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            cv2.putText(
                frame,
                f"{label} {confidence:.2f}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

            cv2.putText(
                frame,
                threat,
                (x1, y2 + 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )
    update_status(
    highest_label,
    highest_confidence,
    highest_threat,
    danger_found
    )
    if danger_found:
        start_alarm()
    else:
        stop_alarm()

    return frame
