# 🎥 Video-AI Project - Setup & Run Guide

## 📋 Project Structure

```
video-ai/project/
├── backend/
│   ├── main.py           ← FastAPI server
│   ├── yolo_face.py      ← YOLO + DeepFace inference
│   └── yolov8n.pt        ← YOLO model (auto-downloads on first run)
├── frontend/
│   └── app.py            ← Streamlit web interface
├── requirements.txt      ← Python dependencies
├── docker-compose.yml    ← Docker setup (optional)
└── README.md
```

---

## ✅ What This App Does

This is a **real-time video analysis system** with:

- 🎥 **Live webcam capture** via Streamlit
- 🤖 **YOLO object detection** (faces, people, objects)
- 😊 **Emotion detection** via DeepFace
- 📊 **FPS counter** and performance metrics
- 🔌 **Backend API** for processing video frames

---

## 🚀 How to Run

### **Step 1: Install Dependencies**

```powershell
cd "c:\Users\srima\OneDrive\Desktop\my code\video-ai\project"
pip install -r requirements.txt
```

**What will be installed:**
- ✅ streamlit - Web UI framework
- ✅ opencv-python - Video processing
- ✅ ultralytics - YOLO object detection
- ✅ deepface - Emotion detection
- ✅ fastapi - Backend server
- ✅ uvicorn - ASGI server
- ✅ requests - HTTP client

**Time to install:** ~5-10 minutes (first time downloads ML models)

---

### **Step 2: Start Backend (Terminal 1)**

```powershell
cd "c:\Users\srima\OneDrive\Desktop\my code\video-ai\project"
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

You should see:
```
✅ Uvicorn running on http://127.0.0.1:8000
INFO: Application startup complete
```

**⚠️ Keep this terminal running!**

---

### **Step 3: Start Frontend (Terminal 2)**

```powershell
cd "c:\Users\srima\OneDrive\Desktop\my code\video-ai\project\frontend"
streamlit run app.py
```

You should see:
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

Browser opens automatically at `http://localhost:8501`

---

## 🎬 How to Use

1. **Allow webcam access** when prompted by browser
2. **Click the "🎥 Start Webcam" checkbox**
3. **Watch the live video** with:
   - 🟩 Green boxes around detected objects
   - 📊 FPS counter (if enabled)
   - 🎯 Confidence scores
   - 😊 Emotion detection

4. **Adjust settings** in the sidebar:
   - Confidence threshold (0.0-1.0)
   - Show/hide FPS counter

---

## 📊 Performance Tips

| Setting | Speed | Accuracy |
|---------|-------|----------|
| 640x480 (default) | ⚡ Fast | ✅ Good |
| 320x240 | ⚡⚡ Very Fast | ⚠️ Lower |
| 1280x720 | 🐢 Slower | 🎯 Better |

**For better performance:**
- Reduce resolution in settings
- Close other apps
- Use a decent camera

---

## 🐳 Alternative: Docker Setup

If you prefer Docker (no installation needed locally):

```powershell
cd "c:\Users\srima\OneDrive\Desktop\my code\video-ai\project"
docker-compose up
```

Then open: `http://localhost:8501`

---

## 🔧 Troubleshooting

### ❌ "ModuleNotFoundError: No module named 'streamlit'"

**Solution:**
```powershell
pip install streamlit opencv-python ultralytics deepface fastapi uvicorn requests
```

---

### ❌ "ERROR: Cannot access webcam"

**Solutions:**
1. **Check browser permissions:**
   - Open DevTools (F12)
   - Check if browser has webcam permission
   - Grant permission if prompted

2. **Check if webcam is in use:**
   - Close other apps using webcam (Zoom, Teams, etc.)

3. **Restart Streamlit:**
   ```powershell
   # Kill the process
   Ctrl+C
   
   # Restart
   streamlit run app.py
   ```

---

### ❌ "OSError: [Errno -2147480994] An error occurred when trying to connect the webcam"

**Solution:**
1. Restart browser
2. Allow webcam permission again
3. Restart Streamlit

---

### ❌ "ConnectionError: Cannot connect to backend"

**Solution:**
- Make sure backend is running (Terminal 1)
- Check if port 8000 is in use: `netstat -ano | findstr :8000`
- Restart backend

---

### ❌ "Model download failed"

**Solution:**
The first run downloads YOLO and DeepFace models (~500MB). Make sure:
- You have internet connection
- At least 1GB free space
- Wait 2-3 minutes for downloads to complete

---

## 📡 API Endpoints

Backend available at: `http://localhost:8000`

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Check if backend is running |
| `/analyze` | POST | Analyze image (returns annotated image) |
| `/docs` | GET | Swagger UI documentation |

**Test in browser console:**
```javascript
fetch('http://localhost:8000/health').then(r => r.json()).then(console.log)
```

---

## 🎯 Features Breakdown

### YOLO Object Detection
- Detects: People, faces, animals, objects
- Real-time processing
- Bounding boxes with confidence scores

### DeepFace Emotion Detection
- Detects: Happy, Sad, Angry, Surprised, Fear, Disgust, Neutral
- Works on detected faces only
- Runs on GPU (if available) for speed

### Streamlit UI
- Responsive web interface
- Real-time video streaming
- Adjustable settings
- Performance metrics

---

## 📊 Expected Output

When running correctly, you should see:

```
┌──────────────────────────────────────────┐
│  🎥 Live AI Video Analysis Dashboard     │
├──────────────────────────────────────────┤
│                                          │
│  [  🎥 Start Webcam checkbox ✅ checked] │
│                                          │
│  ┌────────────────────────────────────┐  │
│  │ Live Video Feed:                   │  │
│  │ • Green boxes around objects       │  │
│  │ • FPS: 25.3                        │  │
│  │ • Object: person (0.95)            │  │
│  │ • Emotion: Happy                   │  │
│  └────────────────────────────────────┘  │
│                                          │
│  ⚙️ Settings:                            │
│  • Confidence: 0.5                       │
│  • Show FPS: ✅                          │
│                                          │
└──────────────────────────────────────────┘
```

---

## 🎨 Customization

### Change detection confidence:
Edit `frontend/app.py`:
```python
CONFIDENCE_THRESHOLD = 0.5  # Change this value (0.0-1.0)
```

### Change resolution:
Edit `frontend/app.py`:
```python
display_frame = cv2.resize(frame, (640, 480))  # Change to (1280, 720) for better quality
```

### Enable emotion detection:
The backend already has it, but you can enhance it in `backend/yolo_face.py`

---

## 📚 Full Quick Start

```powershell
# Terminal 1 - Backend
cd "c:\Users\srima\OneDrive\Desktop\my code\video-ai\project"
pip install -r requirements.txt
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload

# Terminal 2 - Frontend (after backend starts)
cd "c:\Users\srima\OneDrive\Desktop\my code\video-ai\project\frontend"
streamlit run app.py

# Browser opens automatically at http://localhost:8501
# Click checkbox to start webcam
```

---

## ✨ You're All Set!

Your video-ai app is ready to use! 🚀

**Next steps:**
1. Install dependencies
2. Start backend
3. Start frontend
4. Check your webcam!

Enjoy! 🎥

---

**Tip:** The first run takes longer because it downloads the ML models. Subsequent runs will be much faster!
