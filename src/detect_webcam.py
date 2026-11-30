from ultralytics import YOLO
import cv2

# Load your trained model
model = YOLO(r"C:\PublicSafetyAI\src\runs\detect\runs\weapon_detector\weights\best.pt")

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run detection
    results = model(frame)

    # Draw detections
    annotated_frame = results[0].plot()

    cv2.imshow("Public Safety AI", annotated_frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()