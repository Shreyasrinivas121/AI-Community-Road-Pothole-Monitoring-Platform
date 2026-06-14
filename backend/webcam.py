from ultralytics import YOLO
import cv2
import os
from datetime import datetime

model = YOLO("../model/best.pt")

def start_webcam():

    cap = cv2.VideoCapture(
        0,
        cv2.CAP_DSHOW
    )

    if not cap.isOpened():

        print("Camera not found")
        return

    os.makedirs(
        "static/captures",
        exist_ok=True
    )

    print("Press C to capture")
    print("Press ESC to exit")

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model(frame)

        annotated = results[0].plot()

        cv2.imshow(
            "Live Pothole Detection",
            annotated
        )

        key = cv2.waitKey(1)

        if key != -1:
            print("Key pressed:", key)

        if key == ord("c") or key == ord("C"):

            filename = datetime.now().strftime(
                "%Y%m%d_%H%M%S.jpg"
            )

            filepath = os.path.join(
                "static/captures",
                filename
            )

            cv2.imwrite(
                filepath,
                annotated
            )

            print("Saved:", filepath)

        elif key == 27:

            break

    cap.release()
    cv2.destroyAllWindows()