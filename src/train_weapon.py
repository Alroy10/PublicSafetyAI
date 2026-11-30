from ultralytics import YOLO
import torch


def main():
    print("=" * 50)
    print("CUDA Available:", torch.cuda.is_available())

    if torch.cuda.is_available():
        print("GPU:", torch.cuda.get_device_name(0))
    else:
        print("Running on CPU")

    print("=" * 50)

    model = YOLO("yolov8n.pt")

    model.train(
        data=r"C:\PublicSafetyAI\datasets\weapon_detection\data.yaml",
        epochs=50,
        imgsz=640,
        batch=16,
        device=0,
        workers=0,      # IMPORTANT
        project="runs",
        name="weapon_detector",
        patience=10,
        save=True,
        plots=True,
        verbose=True
    )


if __name__ == "__main__":
    main()