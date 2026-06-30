from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from io import BytesIO
import base64
import sys
from pathlib import Path

# Add backend directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

try:
    from yolo_face import run_inference
except ImportError as e:
    print(f"Warning: Could not import yolo_face: {e}")

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    image_bytes = await file.read()
    detections, annotated_img_bytes = run_inference(image_bytes)
    
    WEAPON_LABELS = {"knife", "gun", "pistol", "rifle"}
    BAG_LABELS = {"backpack", "handbag", "suitcase", "bag"}

    alert = None
    for det in detections:
        if det["label"] in WEAPON_LABELS:
            alert = "Weapon detected!"
        # Add more suspicious activity logic here

    # Encode image to base64 for JSON transport
    img_base64 = base64.b64encode(annotated_img_bytes).decode("utf-8")

    return {
        "detections": detections,
        "alert": alert,
        "image": img_base64
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)