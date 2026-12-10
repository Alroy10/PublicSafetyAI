
from pathlib import Path
import gdown

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "best.pt"

if not MODEL_PATH.exists() or MODEL_PATH.stat().st_size == 0:
    url = "https://drive.google.com/uc?id=1buB1hhzd3rC8Ek8n3cQtpeXqnam9IBtR"
    gdown.download(url, str(MODEL_PATH), quiet=False)

if not MODEL_PATH.exists() or MODEL_PATH.stat().st_size == 0:
    raise RuntimeError("Model download failed!")

print("Model downloaded successfully!")
