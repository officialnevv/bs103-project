import io
from pathlib import Path

import numpy as np
from flask import Flask, jsonify, request, send_file, send_from_directory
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


def load_image_as_matrix(file):
    image = ImageOps.exif_transpose(Image.open(file)).convert("RGB")
    image.thumbnail((1200, 1200))
    return np.array(image)


def send_matrix_as_png(matrix):
    output = io.BytesIO()
    Image.fromarray(matrix).save(output, format="PNG")
    output.seek(0)
    return send_file(output, mimetype="image/png")


@app.route("/")
def home():
    return send_from_directory(PUBLIC_DIR, "index.html")


@app.route("/api/process", methods=["POST"])
def process_image():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded."}), 400

    # 1. Read the uploaded image as an RGB matrix
    rgb = load_image_as_matrix(request.files["image"])

    # 2. Apply the selected matrix operation
    operation = request.form.get("op")
    if operation == "grayscale":
        result = to_grayscale(rgb)
    elif operation == "brightness":
        brightness = int(request.form.get("brightness", 0))
        result = adjust_brightness(rgb, brightness)
    elif operation == "flip":
        result = flip_horizontal(rgb)
    elif operation == "bw":
        threshold = int(request.form.get("threshold", 128))
        result = to_black_white(rgb, threshold)
    else:
        return jsonify({"error": "Invalid operation."}), 400

    # 3. Convert the result matrix back to a PNG and send it
    return send_matrix_as_png(result)


@app.errorhandler(413)
def file_too_large(_error):
    return jsonify({"error": "The image must be smaller than 10 MB."}), 413


if __name__ == "__main__":
    app.run(debug=True)
