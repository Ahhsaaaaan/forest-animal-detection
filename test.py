from ultralytics import YOLO

model = YOLO("yolov8l.pt")

result = model(source="elephantcross.jpg", show=True, conf=0.5, save=False)