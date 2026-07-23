from ultralytics import YOLO

# Load pretrained YOLOv8 model
model = YOLO("yolov8n.pt")

# Train the model
model.train(
    data="C:\\Users\\Dell\\AI-Wildlife-Monitoring\\data.yaml",
    epochs=20,
    imgsz=40,
    batch=8,
    project="../runs",
    name="wildlife_detection"
)