from ultralytics import YOLO
import cv2
import os
import uuid

model = YOLO("../model/best.pt")

VIDEO_OUTPUT_FOLDER = "static/video_outputs"

os.makedirs(
    VIDEO_OUTPUT_FOLDER,
    exist_ok=True
)

def detect_video(video_path):

    cap = cv2.VideoCapture(video_path)

    width = int(
        cap.get(
            cv2.CAP_PROP_FRAME_WIDTH
        )
    )

    height = int(
        cap.get(
            cv2.CAP_PROP_FRAME_HEIGHT
        )
    )

    fps = cap.get(
    cv2.CAP_PROP_FPS
)

    if fps <= 0:
       fps = 30

    output_name = (
        f"{uuid.uuid4()}.mp4"
    )

    output_path = os.path.join(
        VIDEO_OUTPUT_FOLDER,
        output_name
    )

    fourcc = cv2.VideoWriter_fourcc(
    *'avc1'
)

    writer = cv2.VideoWriter(
    output_path,
    fourcc,
    fps,
    (width, height)
)

    total_potholes = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model(
    frame,
    imgsz=1280,
    conf=0.10
)
        print("Detections:", len(results[0].boxes))

        annotated = results[0].plot()

        total_potholes += len(
            results[0].boxes
        )

        writer.write(
            annotated
        )

    cap.release()

    writer.release()
    
    print(
    "Saved Video:",
    output_path
)

    print(
     "Size:",
    os.path.getsize(
        output_path
    )
)
    return (
        output_path,
        total_potholes
    )