from ultralytics import YOLO
import supervision as sv
import cv2
import tempfile

print("Loading detector.py...")
from event_engine.helmet_violation import check_helmet
from event_engine.event_manager import add_event
# Load YOLO model
model = YOLO("detection/yolo/yolov8n.pt")

print("YOLO loaded")
# Initialize ByteTrack
tracker = sv.ByteTrack()

print("ByteTrack loaded")
# ---------- IMAGE DETECTION ----------
def detect_image(image_path):
    results = model(image_path)
    annotated = results[0].plot()
    output_path = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg").name
    cv2.imwrite(output_path, annotated)
    return output_path
# ---------- VIDEO TRACKING ----------
def detect_video(video_path):
    cap = cv2.VideoCapture(video_path)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    output_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    seen_ids = set()   # prevents duplicate events
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        results = model(frame)[0]
        detections = sv.Detections.from_ultralytics(results)
        detections = tracker.update_with_detections(detections)
        for box, track_id in zip(detections.xyxy, detections.tracker_id):
            if track_id is None:
                continue
            x1, y1, x2, y2 = map(int, box)
            # ---------- EVENT LOGIC ----------
            if track_id not in seen_ids:
                seen_ids.add(track_id)

                helmet_detected = False  # TODO: replace with real helmet model

                event = check_helmet(
                    person_id=int(track_id),
                    helmet_detected=helmet_detected,
                    camera_id="Camera-1"
                )
                add_event(event)
            # ---------- DRAWING ----------
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )
            cv2.putText(
                frame,
                f"Person #{track_id}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )
        out.write(frame)
    cap.release()
    out.release()
    return output_path