import cv2
from ultralytics import YOLO
from threat_engine import get_threat, get_color
from alarm import start_alarm, stop_alarm
from evidence import save_evidence
from logger import log_event
# -----------------------
# Load trained model
# -----------------------

model = YOLO(r"C:\PublicSafetyAI\models\best.pt")

# -----------------------
# Open Webcam
# -----------------------

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot access webcam.")
    exit()

print("Press 'q' to quit.")

# -----------------------
# Detection Loop
# -----------------------
try:
    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model(frame, verbose=False)
        danger_found = False
        for result in results:

            boxes = result.boxes

            for box in boxes:

                cls = int(box.cls[0])

                confidence = float(box.conf[0])

                label = model.names[cls]

                threat = get_threat(label)
                if threat in ["CRITICAL"]:
                    danger_found = True
                    save_evidence(frame)
                    log_event(
                                label,
                                confidence,
                                threat
                                )
                color = get_color(threat)

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

                text = f"{label} {confidence:.2f}"

                cv2.putText(
                    frame,
                    text,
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
        if danger_found:
            start_alarm()
        else:
            stop_alarm()
        cv2.imshow("AI Public Safety System", frame)
        
        if cv2.waitKey(1) == ord("q"):
            break
finally:
    stop_alarm()
    cap.release()
    cv2.destroyAllWindows()
cap.release()
cv2.destroyAllWindows()