from ultralytics import YOLO

# Load pretrained YOLOv8 nano model
model = YOLO("yolov8n.pt")

# Start training
model.train(
    data="../dataset/data.yaml",
    epochs=50,
    imgsz=640,
    batch=8,
    name="pothole_detector"
)

print("Training completed successfully")