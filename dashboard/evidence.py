import cv2
from pathlib import Path
from datetime import datetime

# Folder for screenshots
BASE_DIR = Path(__file__).resolve().parent.parent

EVIDENCE_DIR = BASE_DIR / "evidence"
EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

last_saved = None
SAVE_INTERVAL = 5  # seconds


def save_evidence(frame):
    global last_saved

    now = datetime.now()

    if last_saved is not None:
        elapsed = (now - last_saved).total_seconds()
        if elapsed < SAVE_INTERVAL:
            return

    filename = now.strftime("%Y%m%d_%H%M%S.jpg")

    filepath = EVIDENCE_DIR / filename

    cv2.imwrite(str(filepath), frame)

    last_saved = now

    print(f"[Evidence Saved] {filename}")
