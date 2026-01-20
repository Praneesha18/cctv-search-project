from video_processing import extract_frames
from clip_model import encode_image, encode_text
from vector_db import VectorDB
from interval_builder import build_intervals

vector_db = VectorDB()

def process_video(video_path):
    frames = extract_frames(video_path)

    for frame, timestamp in frames:
        image_vec = encode_image(frame)
        vector_db.add(image_vec, timestamp)

    return "Video processed and indexed successfully"


def search_video(query):
    text_vec = encode_text(query)
    timestamps = vector_db.search(text_vec)
    intervals = build_intervals(timestamps)
    return intervals
