import streamlit as st
import cv2
import numpy as np
import requests
import base64
from pathlib import Path
import sys

# Add parent directory to path to import backend modules
sys.path.insert(0, str(Path(__file__).parent.parent))

st.set_page_config(page_title="🎥 AI Video Analysis", layout="wide")
st.title("🎥 Live AI Video Analysis Dashboard")

# Configuration
BACKEND_URL = "http://localhost:8000"
CONFIDENCE_THRESHOLD = 0.5

# Sidebar
st.sidebar.header("⚙️ Settings")
confidence = st.sidebar.slider("Confidence Threshold", 0.0, 1.0, CONFIDENCE_THRESHOLD)
show_fps = st.sidebar.checkbox("Show FPS", value=True)

# Check backend connection
@st.cache_resource
def check_backend():
    try:
        resp = requests.get(f"{BACKEND_URL}/health", timeout=2)
        return resp.status_code == 200
    except:
        return False

backend_ok = check_backend()
if not backend_ok:
    st.warning("⚠️ Backend not running on http://localhost:8000. Using local inference instead.")
    USE_BACKEND = False
else:
    st.success("✅ Backend connected!")
    USE_BACKEND = True

# Main UI
col1, col2 = st.columns([3, 1])

with col1:
    run = st.checkbox("🎥 Start Webcam", value=False)
    FRAME_WINDOW = st.image([])

with col2:
    st.metric("Detections", 0, help="Objects detected in current frame")
    stats_placeholder = st.empty()

if run:
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        st.error("❌ Could not open webcam")
    else:
        frame_count = 0
        import time
        start_time = time.time()
        
        while run:
            ret, frame = cap.read()
            if not ret:
                st.error("Failed to capture webcam frame")
                break

            frame_count += 1
            
            # Resize for faster processing
            display_frame = cv2.resize(frame, (640, 480))
            
            try:
                if USE_BACKEND:
                    # Send to backend API
                    _, img_bytes = cv2.imencode(".jpg", display_frame)
                    files = {"file": ("image.jpg", img_bytes.tobytes(), "image/jpeg")}
                    response = requests.post(f"{BACKEND_URL}/analyze", files=files, timeout=5)
                    
                    if response.status_code == 200:
                        # Get annotated image from backend
                        annotated_bytes = response.content
                        nparr = np.frombuffer(annotated_bytes, np.uint8)
                        display_frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                else:
                    # Local inference (requires yolo_face.py)
                    try:
                        from backend.yolo_face import run_inference
                        _, img_bytes = cv2.imencode(".jpg", display_frame)
                        detections, annotated_bytes = run_inference(img_bytes.tobytes())
                        nparr = np.frombuffer(annotated_bytes, np.uint8)
                        display_frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                    except ImportError:
                        st.error("⚠️ Backend not available. Install requirements first.")
                        break
                
                # Calculate and display FPS
                if show_fps:
                    elapsed = time.time() - start_time
                    fps = frame_count / elapsed if elapsed > 0 else 0
                    cv2.putText(display_frame, f"FPS: {fps:.1f}", (10, 30),
                               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                # Display frame
                FRAME_WINDOW.image(cv2.cvtColor(display_frame, cv2.COLOR_BGR2RGB))
                
                # Update stats
                with stats_placeholder.container():
                    st.metric("Frames Processed", frame_count)
                    
            except Exception as e:
                st.error(f"Error processing frame: {str(e)}")
                break
        
        cap.release()
        st.success("✅ Webcam stream ended")
