import cv2
import time

def save_video_clip(buffer, cap, output_path, extra_frames=30):
    fourcc = cv2.VideoWriter_fourcc(*'avc1')  
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(cap.get(cv2.CAP_PROP_FPS)) or 25

    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    for frame in list(buffer):
        out.write(frame)

    count = 0
    while count < extra_frames:
        ret, frame = cap.read()
        if not ret:
            break
        out.write(frame)
        count += 1

    out.release()
