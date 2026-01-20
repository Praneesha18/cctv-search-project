import cv2

def extract_frames(video_path, fps=1):
    cap = cv2.VideoCapture(video_path)
    video_fps = cap.get(cv2.CAP_PROP_FPS)

    frames = []
    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        timestamp = frame_count / video_fps

        if int(timestamp) % fps == 0:
            frames.append((frame, timestamp))

        frame_count += 1

    cap.release()
    return frames
