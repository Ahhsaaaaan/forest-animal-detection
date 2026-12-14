from ultralytics import YOLO
from PIL import Image
import os

# Load model once (important for performance & clean design)
MODEL_PATH = "yolov8l-oiv7.pt"
model = YOLO(MODEL_PATH)

# Define which animals we care about (demo-focused)
TARGET_ANIMALS = {
    "elephant": {
        "alert": "STOP",
        "message": "⚠️ ELEPHANT DETECTED AHEAD – STOP VEHICLE"
    },
    "deer": {
        "alert": "SLOW",
        "message": "⚠️ DEER DETECTED AHEAD – REDUCE SPEED"
    }
}


def detect_animal(image_path: str, output_dir: str = "outputs"):
    """
    Runs YOLO detection on an image and returns structured result.
    """

    # Create output directory if not exists
    os.makedirs(output_dir, exist_ok=True)

    # Run prediction
    results = model.predict(source=image_path, conf=0.3, verbose=False)
    result = results[0]

    boxes = result.boxes
    names = model.names

    detected_objects = []

    # Extract detections
    if boxes is not None:
        for box, conf, cls in zip(boxes.xyxy, boxes.conf, boxes.cls):
            label = names[int(cls)]
            confidence = float(conf)

            detected_objects.append({
                "label": label,
                "confidence": round(confidence, 2),
                "box": box.tolist()
            })

    # If nothing detected
    if not detected_objects:
        return {
            "animal": None,
            "confidence": 0.0,
            "alert_level": "NONE",
            "alert_message": "No wildlife detected",
            "output_image": None
        }

    # Pick the highest confidence detection
    detected_objects.sort(key=lambda x: x["confidence"], reverse=True)
    top_detection = detected_objects[0]

    label = top_detection["label"].lower()
    confidence = top_detection["confidence"]

    # Determine alert logic
    if label in TARGET_ANIMALS:
        alert_level = TARGET_ANIMALS[label]["alert"]
        alert_message = TARGET_ANIMALS[label]["message"]
    else:
        alert_level = "INFO"
        alert_message = f"{label.upper()} detected – drive cautiously"

    # Save annotated image
    output_image_path = os.path.join(
        output_dir,
        f"detected_{os.path.basename(image_path)}"
    )
    annotated_frame = result.plot()
    Image.fromarray(annotated_frame[..., ::-1]).save(output_image_path)

    # Final structured response
    return {
        "animal": label,
        "confidence": confidence,
        "alert_level": alert_level,
        "alert_message": alert_message,
        "output_image": output_image_path
    }