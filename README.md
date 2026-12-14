# Forest Road Wildlife Detection

A hackathon prize-winning prototype for detecting roadside wildlife and issuing real-time driver alerts (**STOP** / **SLOW** / **INFO**) to prevent human–wildlife vehicle collisions.

> **Project Context:** This repository contains the working hackathon MVP (a Flask REST API + YOLOv8 Open Images V7 detector + web alert interface) built to demonstrate the core detection-and-alert workflow during our hackathon pitch.

---

## How It Works

1. The frontend (`frontend/index.html`) sends a road/dashcam image to the Flask backend (`POST /detect`).
2. `backend/detector.py` runs **YOLOv8l-OIV7** (pretrained on Open Images V7 so classes like **Elephant** and **Deer** work out of the box without custom labeling).
3. Based on the top detected wildlife species, the API returns a structured alert level and annotated image:
   * `elephant` → **`STOP`** (`ELEPHANT DETECTED AHEAD – STOP VEHICLE`)
   * `deer` → **`SLOW`** (`DEER DETECTED AHEAD – REDUCE SPEED`)
   * Other detected objects → **`INFO`** (`<LABEL> detected – drive cautiously`)
   * None → **`NONE`** (`No wildlife detected`)

---

## Project Structure

```text
forest-animal-detection/
├── backend/
│   ├── app.py              # Flask + CORS API (/detect, /outputs/<filename>)
│   ├── detector.py         # YOLOv8l-OIV7 inference & driver alert logic
│   ├── uploads/
│   └── outputs/
├── frontend/
│   ├── index.html          # Upload & alert preview UI
│   ├── styles.css
│   └── script.js
├── local_test.py           # Local OpenCV test script
├── test.py                 # Minimal YOLO inference check
├── deer.jpg / deerN.jpg / elephant.jpg / elephantN.jpg / elephantcross.jpg
└── requirements.txt
```

---

## Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/Ahhsaaaaan/forest-animal-detection.git
   cd forest-animal-detection
   ```

2. **Install dependencies**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Start the backend API**
   ```bash
   cd backend
   python app.py
   ```
   > **Note on weights:** `yolov8l-oiv7.pt` is excluded from Git and is automatically downloaded by `ultralytics` on first run.

4. **Open the frontend**
   Open `frontend/index.html` in your browser (or serve `frontend/` locally) and upload one of the included sample images (`deer.jpg`, `deerN.jpg`, `elephant.jpg`, `elephantN.jpg`, `elephantcross.jpg`).

---

## Prototype Limitations & Future Roadmap

* **Current MVP:** Single-image upload inference over local Flask (`127.0.0.1:5000`).
* **Planned Production Path:**
  * Continuous dashcam / roadside CCTV stream inference
  * Nighttime & thermal/IR wildlife fine-tuning
  * Edge deployment (NVIDIA Jetson / Raspberry Pi) with audio & V2V warning triggers

---

## License & Credits

Built with [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) (AGPL-3.0) and Flask.
