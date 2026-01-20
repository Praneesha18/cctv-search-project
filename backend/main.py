from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from services import process_video, search_video
import shutil

# 1️⃣ Create app FIRST
app = FastAPI()

# 2️⃣ Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3️⃣ Routes
@app.post("/upload-video")
async def upload_video(video: UploadFile = File(...)):
    path = f"temp_{video.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(video.file, buffer)

    message = process_video(path)
    return {"message": message}


@app.post("/search")
async def search(query: dict):
    intervals = search_video(query["query"])
    return {"intervals": intervals}
