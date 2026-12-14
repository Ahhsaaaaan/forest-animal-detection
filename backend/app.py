from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from flask import send_from_directory

from detector import detect_animal

app = Flask(__name__)
CORS(app)  # allow frontend (HTML) to call backend

# Folder to store uploaded images
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/detect", methods=["POST"])
def detect():
    """
    Receives an image, runs animal detection,
    and returns detection + alert info.
    """

    if "image" not in request.files:
        return jsonify({"error": "No image provided"}), 400

    image_file = request.files["image"]

    if image_file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    # Save uploaded image
    image_path = os.path.join(UPLOAD_FOLDER, image_file.filename)
    image_file.save(image_path)

    # Run detection
    result = detect_animal(image_path)

    return jsonify(result)

@app.route("/outputs/<path:filename>")
def serve_output(filename):
    return send_from_directory("outputs", filename)

@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"status": "Forest Animal Detection API running"})


if __name__ == "__main__":
    app.run(debug=True)