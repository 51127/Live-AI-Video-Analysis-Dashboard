from deepface import DeepFace
import cv2
import numpy as np
from ultralytics import YOLO

# Load models once at startup
yolo_model = YOLO("yolov8n.pt")

def run_inference(image_bytes):
    np_arr = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    # YOLO detection
    results = yolo_model(frame)
    annotated = frame.copy()
    detections = []

    for r in results[0].boxes:
        x1, y1, x2, y2 = map(int, r.xyxy[0])
        label = yolo_model.names[int(r.cls[0])]
        conf = float(r.conf[0])
        detections.append({"box": [x1, y1, x2, y2], "label": label, "confidence": conf})

        # Draw green rectangle and label
        cv2.rectangle(annotated, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(annotated, label, (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)

    # Encode annotated image to bytes
    _, img_encoded = cv2.imencode('.jpg', annotated)
    return detections, img_encoded.tobytes()
