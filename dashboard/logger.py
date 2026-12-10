import csv
from pathlib import Path
from datetime import datetime

# -----------------------
# Log File
# -----------------------

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "events.csv"

# -----------------------
# Create CSV if it doesn't exist
# -----------------------

if not LOG_FILE.exists():

    with open(LOG_FILE, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "Object",
            "Confidence",
            "Threat"
        ])

# -----------------------
# Log Event
# -----------------------

last_logged = {}

LOG_INTERVAL = 5   # seconds


def log_event(label, confidence, threat):

    now = datetime.now()

    key = label.lower()

    if key in last_logged:

        elapsed = (now - last_logged[key]).total_seconds()

        if elapsed < LOG_INTERVAL:
            return

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            now.strftime("%Y-%m-%d %H:%M:%S"),
            label,
            f"{confidence:.2f}",
            threat
        ])

    last_logged[key] = now

    print(f"[Logged] {label} ({threat})")
