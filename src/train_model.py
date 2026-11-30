from ultralytics import YOLO

model = YOLO("yolo11s.pt")

model.train(
    data=r"C:\PublicSafetyAI\datasets\combined\data.yaml",
    epochs=100,
    imgsz=640,
    batch=16,
    workers=0,
    device=0,
    patience=20,
    project="runs",
    name="public_safety_detector"
)