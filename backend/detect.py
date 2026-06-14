from ultralytics import YOLO
import cv2
import os
import uuid

# Load trained model
model = YOLO("../model/best.pt")

OUTPUT_FOLDER = "static/outputs"

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)

def detect_potholes(image_path):

    image = cv2.imread(image_path)

    results = model(image)

    pothole_count = 0

    for result in results:

        boxes = result.boxes

        for box in boxes:

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            confidence = float(
                box.conf[0]
            )

            if confidence > 0.5:

                pothole_count += 1

                cv2.rectangle(
                    image,
                    (x1, y1),
                    (x2, y2),
                    (0, 0, 255),
                    2
                )

                cv2.putText(
                    image,
                    "Pothole",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 0, 255),
                    2
                )

    # Unique filename
    output_filename = (
        f"{uuid.uuid4()}.jpg"
    )

    output_path = os.path.join(
        OUTPUT_FOLDER,
        output_filename
    )

    cv2.imwrite(
        output_path,
        image
    )

    return (
        output_path,
        pothole_count
    )