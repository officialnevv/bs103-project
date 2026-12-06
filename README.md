# Image Processing Using Matrices

A Linear Algebra (BS103) group project that applies matrix operations to real digital images using Python and NumPy, with a small Flask web interface to upload images, compare the before/after results, and download the output.

## Idea and Matrix Operations

In memory, an RGB image of height `H` and width `W` is stored as a 3D matrix (array) of shape `(H, W, 3)` with integer pixel values from `0` to `255` across the Red, Green, and Blue channels. All four operations live in `matrix_operations.py` and work purely on NumPy arrays:

1. **Grayscale (`to_grayscale`)**
   Converts each `[R, G, B]` pixel vector into a single brightness value using the luminance dot product:
   `Gray = 0.299 * R + 0.587 * G + 0.114 * B`
   Multiplying the `(H, W, 3)` array by the weight vector `[0.299, 0.587, 0.114]` reduces it to a 2D `(H, W)` matrix, then rounds to `uint8`.

2. **Brightness Adjustment (`adjust_brightness`)**
   Adds a constant integer offset `beta` (from `-100` to `+100`) to every element in the image matrix. The array is cast to `int32` first so values above `255` or below `0` can be clamped cleanly with `np.clip(..., 0, 255)` instead of wrapping around `uint8`.

3. **Horizontal Flip (`flip_horizontal`)**
   Builds a `W x W` anti-diagonal exchange matrix `J` (`np.eye(width)[::-1]`) and multiplies each channel matrix on the right (`rgb[:, :, c] @ J`). Right-multiplying by `J` swaps column `j` with column `W - 1 - j`, mirroring the image horizontally.

4. **Black & White (`to_black_white`)**
   Converts the RGB image to grayscale first, then applies a chosen `threshold` (from `0` to `255`) with `np.where(gray >= threshold, 255, 0)` so every pixel becomes either pure black (`0`) or pure white (`255`).

## Project Structure

```text
bs103-project/
├── matrix_operations.py   # Core matrix math functions
├── app.py                 # Flask backend: load image as matrix, run operation, return PNG
├── public/
│   ├── index.html         # Web UI and step-by-step flow
│   ├── style.css          # Styling and pixel borders
│   └── fonts/             # Local Pixel Operator woff2 fonts
├── docs/                  # Presentation slides (PDF and PPTX)
└── requirements.txt       # Python dependencies
```

## Running Locally or on Vercel

Make sure Python 3.10+ is installed, then open a terminal in the project folder:

```powershell
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py app.py
```

Open `http://127.0.0.1:5000` in your browser, upload an image (up to 10 MB; large photos are resized to max `1200px` on the longest side), pick an operation, and save the result.

Because `app.py` exports the Flask `app` directly, serves static files from `public/`, and converts the output matrix into an in-memory PNG using `BytesIO` (with no disk writes), the exact same codebase runs locally on a laptop or deploys directly to Vercel as an online backup.

## Built With

- Python
- NumPy
- Pillow
- Flask
