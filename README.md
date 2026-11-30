# 🚨 AI Public Safety & Threat Detection System

A real-time AI-powered surveillance system that detects threats like **guns, knives, fire, and smoke** through a live webcam feed — triggering audio alarms, saving evidence, and displaying everything on a live web dashboard.

---

## 🎥 Demo

> Live webcam → YOLO detection → Flask dashboard at `http://localhost:5000`

---

## 🔍 What It Detects

| Class | Threat Level | Action |
|---|---|---|
| Smoke | WARNING | Log + Evidence |
| Knife | MEDIUM | Log + Evidence |
| Gun | HIGH | Log + Evidence |
| Heavy Weapon | CRITICAL | Log + Evidence + 🔊 Alarm |
| Fire | CRITICAL | Log + Evidence + 🔊 Alarm |

---

## 🛠️ Tech Stack

- **YOLOv11** — Real-time object detection (custom trained)
- **OpenCV** — Webcam capture, bounding boxes, screenshots
- **Flask** — Web server + MJPEG video streaming
- **Pygame** — Audio alarm system
- **Pandas** — Incident log queries
- **PyTorch + CUDA** — GPU-accelerated inference
- **HTML/CSS/JS** — Live web dashboard

---

## 📁 Project Structure

```
PublicSafetyAI/
├── dashboard/
│   ├── app.py              # Flask web server
│   ├── detector.py         # YOLO detection pipeline
│   ├── threat_engine.py    # Threat level mapping
│   ├── alarm.py            # Audio alarm (pygame)
│   ├── evidence.py         # Screenshot capture
│   ├── logger.py           # CSV event logger
│   ├── status.py           # In-memory status store
│   ├── templates/
│   │   └── index.html      # Dashboard UI
│   └── static/
│       └── style.css       # Dark theme styles
├── src/
│   ├── merge_dataset.py    # Merge 4 datasets → 1
│   ├── train_model.py      # Train YOLOv11 on custom data
│   ├── detect.py           # CLI detection (no dashboard)
│   └── detect_webcam.py    # Webcam detection (no dashboard)
├── assests/
│   └── alarm.mp3           # Alarm sound
├── models/                 # Place best.pt here (see below)
├── datasets/               # Place datasets here (see below)
├── logs/                   # Auto-created: events.csv
├── evidence/               # Auto-created: screenshots
├── requirements.txt
├── gpu_test.py             # Check CUDA availability
└── webcam.py               # Quick YOLO webcam test
```

---

## ⚙️ Setup & Installation

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/PublicSafetyAI.git
cd PublicSafetyAI
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Download the trained model
> Download `best.pt` from the link below and place it in `models/`
>
> 📥 **[Download best.pt — Google Drive](YOUR_DRIVE_LINK_HERE)**

### 5. Run the dashboard
```bash
cd dashboard
python app.py
```

Open your browser at **http://127.0.0.1:5000**

---

## 🏋️ Train Your Own Model (Optional)

### 1. Prepare datasets
Place your raw datasets in `datasets/raw/` with this structure:
```
datasets/raw/
├── gun/
├── knife/
├── heavy_weapon/
└── fire_smoke/
```
Each folder needs `train/`, `valid/`, `test/` splits with `images/` and `labels/`.

### 2. Merge datasets
```bash
python src/merge_dataset.py
```

### 3. Train
```bash
python src/train_model.py
```
Requires a CUDA-capable GPU. Copy the best weights to `models/best.pt`.

---

## 🌐 Dashboard Features

| Panel | Updates every |
|---|---|
| Live camera feed (MJPEG) | Real-time |
| Threat status + confidence | 500 ms |
| Alarm indicator | 500 ms |
| Recent incidents table | 1 second |
| Detection statistics | 1 second |
| Latest evidence screenshot | 2 seconds |

---

## ✅ GPU Check
```bash
python gpu_test.py
```
Should print `True` and your GPU name if CUDA is set up correctly.

---

## 📋 Requirements

- Python 3.11 or 3.12
- NVIDIA GPU with CUDA (for training; CPU works for inference but slower)
- Webcam

---

## 📄 License

MIT License — feel free to use and modify.
