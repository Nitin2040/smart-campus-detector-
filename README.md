# Smart Campus AI

An AI-powered campus monitoring prototype built with **YOLOv8**, **ByteTrack** (`supervision`), **OpenCV**, and **Streamlit**. Upload images or videos to run object detection, person tracking, and event logging through a web dashboard.

## Features

- **Image Detection** — Upload `.jpg`, `.jpeg`, or `.png` images, visualize YOLOv8 bounding boxes, and download the annotated result.
- **Video Detection & Tracking** — Upload `.mp4` videos to detect and track individuals across frames with ByteTrack and download the processed video.
- **Event Engine** — In-memory event manager (`event_engine/event_manager.py`) with modular rule helpers for:
  - Helmet violation detection (`event_engine/helmet_violation.py`) — *currently triggered with a placeholder flag (`helmet_detected = False`) in `backend/detector.py` pending a dedicated helmet model*
  - Crowd density alerts (`event_engine/crowd_detection.py`) — helper module ready to integrate (default threshold: `20`)
  - Restricted zone intrusion (`event_engine/restricted_zone.py`) — helper module ready to integrate
- **Trajectory Tracking Helpers** — `tracking/bytetrack/tracker.py` and `tracking/trajectory_analysis.py` utilities for tracking centers over time.
- **Event Log Dashboard** — Displays logged events in a Streamlit table with timestamps.

## Project Structure

```text
smart-campus-ai/
├── backend/
│   └── detector.py             # YOLOv8 image/video detection & ByteTrack loop
├── event_engine/
│   ├── __init__.py
│   ├── crowd_detection.py      # Crowd threshold alert helper
│   ├── event_manager.py        # In-memory event store (add_event / get_events)
│   ├── helmet_violation.py     # Helmet violation event helper
│   └── restricted_zone.py      # Restricted zone intrusion helper
├── frontend/
│   └── app.py                  # Streamlit web UI
├── tracking/
│   ├── bytetrack/
│   │   └── tracker.py          # Supervision ByteTrack wrapper
│   └── trajectory_analysis.py  # Track center history utility
├── .gitignore
├── requirements.txt
└── README.md
```

## Tech Stack

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [Supervision](https://github.com/roboflow/supervision) (ByteTrack)
- [OpenCV](https://opencv.org/)
- [Streamlit](https://streamlit.io/)
- [NumPy](https://numpy.org/)

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Nitin2040/smart-campus-detector-.git
cd smart-campus-detector-
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Model weights

`backend/detector.py` loads `detection/yolo/yolov8n.pt`. Model weight files (`*.pt`) are excluded from Git via `.gitignore`, so Ultralytics will automatically download `yolov8n.pt` on first run (or you can place it manually at `detection/yolo/yolov8n.pt`).

### 5. Run the application

```bash
streamlit run frontend/app.py
```

Open the local URL printed by Streamlit (typically `http://localhost:8501`) in your browser.

## Future Improvements

- Plug in a trained helmet-detection model to replace the placeholder flag in `backend/detector.py`.
- Wire `crowd_detection.py`, `restricted_zone.py`, and `tracking/trajectory_analysis.py` into the live video pipeline.
- Persist events to a database instead of in-memory storage.
- Support live RTSP/webcam streams in addition to file uploads.
