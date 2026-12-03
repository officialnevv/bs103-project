import base64
import io
from pathlib import Path

import numpy as np
from flask import Flask, jsonify, request, send_from_directory
from PIL import Image, ImageOps

from matrix_operations import (
    adjust_brightness,
    flip_horizontal,
    to_black_white,
    to_grayscale,
)

PUBLIC_DIR = Path(__file__).parent / "public"
app = Flask(__name__, static_folder=str(PUBLIC_DIR), static_url_path="")
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


def image_to_url(array):
    output = io.BytesIO()
    Image.fromarray(array).save(output, format="PNG")
    encoded_image = base64.b64encode(output.getvalue()).decode("utf-8")
    return "data:image/png;base64," + encoded_image


@app.route("/")
def home():
    return send_from_directory(PUBLIC_DIR, "index.html")


@app.route("/api/process", methods=["POST"])
def process_image():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded."}), 400

    uploaded_image = request.files["image"]
    image = ImageOps.exif_transpose(Image.open(uploaded_image)).convert("RGB")
    image.thumbnail((1200, 1200))
    original = np.array(image)

    operation = request.form.get("op")

    if operation == "grayscale":
        result = to_grayscale(original)
    elif operation == "brightness":
        brightness = int(request.form.get("brightness", 0))
        result = adjust_brightness(original, brightness)
    elif operation == "flip":
        result = flip_horizontal(original)
    elif operation == "bw":
        threshold = int(request.form.get("threshold", 128))
        result = to_black_white(original, threshold)
    else:
        return jsonify({"error": "Invalid operation."}), 400

    return jsonify({
        "original": image_to_url(original),
        "result": image_to_url(result)
    })


@app.errorhandler(413)
def file_too_large(_error):
    return jsonify({"error": "The image must be smaller than 10 MB."}), 413


if __name__ == "__main__":
    app.run(debug=True)
