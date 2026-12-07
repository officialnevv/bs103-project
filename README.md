<p align="center">
  <img src="docs/assets/hue_logo.png" alt="Horus University - Egypt" height="70" />
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <img src="docs/assets/hue_ai_logo.png" alt="Faculty of Artificial Intelligence" height="75" />
</p>

<h2 align="center">HORUS UNIVERSITY - EGYPT (HUE)</h2>
<h3 align="center">Faculty of Artificial Intelligence &middot; Course: BS103 - Linear Algebra</h3>

<h1 align="center">Image Processing Using Matrices</h1>
<p align="center">
  <em>Practical Application of Matrix Operations in Python and NumPy</em>
</p>

<p align="center">
  <a href="docs/BS103_Linear_Algebra_Report.pdf">PDF Report</a> &middot;
  <a href="docs/Image%20Matrix%20Engine%20Deep%20Dive.pdf">Presentation Slides (PDF)</a> &middot;
  <a href="docs/Image%20Matrix%20Engine%20Deep%20Dive.pptx">Presentation Deck (PPTX)</a> &middot;
  <a href="docs/Presentation_Script.md">Presentation Script (AR)</a>
</p>

<div align="center">

| Group Number | Supervising Professor | Academic Year |
| :---: | :---: | :---: |
| **Group 30** | **Dr. Eman El-Hadidy** | **2026 / 2027** |

</div>

<h3 align="center">Team Members (Group 30)</h3>

<div align="center">

| # | Student Name | Student ID | Assigned Module & Role |
| :---: | :--- | :---: | :--- |
| 1 | Mohamed Islam Eltranesy | `8261771` | Team Leader - Architecture, I/O & Horizontal Flip |
| 2 | Kamal Khaled Kamal Eldin Mohamed Zaghloul | `8261704` | Horizontal Flip (Exchange Matrix $J$) |
| 3 | Somia Ekramy Ibrahim Abdalaty | `82611069` | Grayscale Conversion |
| 4 | Asel Haitham Abd Elaziz Saleh | `8261944` | Brightness Adjustment |
| 5 | Hossam Mohamed Elsaied Zaghloul | `8261409` | Monochrome (Black & White) Binarization |
| 6 | Ahmed Gamal Hafez Elhusseiny | `8261113` | Monochrome Thresholding, Output & Demo |

</div>

<p align="center"><em>Submitted in partial fulfillment of the practical coursework requirements for <strong>BS103 (Linear Algebra)</strong>.</em></p>

---

## 1. Introduction & Project Idea

Digital images are represented mathematically inside a computer as matrices of numbers. A grayscale image of height $H$ and width $W$ is a single two-dimensional matrix $A$ of size $H \times W$, where each entry $A(i, j)$ stores the pixel brightness as an unsigned 8-bit integer (`uint8`) from `0` (black) to `255` (white). A standard color image is a three-dimensional array of shape `(H, W, 3)`, consisting of three $H \times W$ matrices stacked together: one for **Red ($R$)**, one for **Green ($G$)**, and one for **Blue ($B$)**.

Because every image is a numerical matrix, image processing operations map directly to linear algebra operations: weighted dot products, scalar matrix shifts, permutation-matrix multiplication, and element-wise thresholding. This project implements a web-based program that lets the user choose a real image from their computer, apply four matrix operations using Python and NumPy without nested pixel loops, view the original and processed images side by side, and save the resulting PNG file.

### Project Objectives

- Apply matrix theory studied in BS103 (matrix addition, scalar operations, dot products, and permutation matrices) to a real application.
- Read real images from disk into NumPy matrices and implement Grayscale, Brightness Adjustment, Horizontal Flip, and Monochrome (Black & White).
- Display the original and processed images side by side and allow the user to download the final PNG result.
- Demonstrate clean, vectorized NumPy matrix computations that every team member can explain mathematically and programmatically.

---

## 2. System Architecture & Pipeline

The application separates the mathematical core from the web wrapper into two concise Python modules, keeping the matrix algebra easy to study and verify independently:

```text
+------------------------+      +------------------------+      +------------------------+
|     1. Load Image      | ---> |     2. Matrix Math     | ---> |     3. Output PNG      |
| Pillow .convert('RGB') |      | matrix_operations.py   |      | BytesIO in-memory PNG  |
| Resize <= 1200px       |      | Pure NumPy vectors     |      | Flask image/png reply  |
| NumPy (H, W, 3) uint8  |      | Gray / Bright / Flip / |      | Display & browser save |
|                        |      | Black & White          |      |                        |
+------------------------+      +------------------------+      +------------------------+
```

| File | Responsibility |
| :--- | :--- |
| [`matrix_operations.py`](matrix_operations.py) | Mathematical core (25 lines): `to_grayscale`, `adjust_brightness`, `flip_horizontal`, and `to_black_white` using NumPy. |
| [`app.py`](app.py) | Flask web server (56 lines): loads uploaded image as RGB matrix, caps longest side at `1200 px`, calls `matrix_operations.py`, and returns PNG bytes via `BytesIO`. |
| [`public/index.html`](public/index.html) & [`style.css`](public/style.css) | Browser interface: 4-step workflow to upload an image, choose an operation/slider, view before/after images, and save the PNG. |
| [`requirements.txt`](requirements.txt) | Python dependencies: Flask, numpy, and Pillow. |
| [`docs/`](docs) | Submitted [PDF Report](docs/BS103_Linear_Algebra_Report.pdf), [Presentation Slides (PDF)](docs/Image%20Matrix%20Engine%20Deep%20Dive.pdf), [Presentation Deck (PPTX)](docs/Image%20Matrix%20Engine%20Deep%20Dive.pptx), [Presentation Script (AR)](docs/Presentation_Script.md), and report image assets. |

---

## 3. Mathematical Background, Equations & Core Code

### 3.1 Grayscale Conversion (`to_grayscale`) &mdash; Somia Ekramy

Each RGB pixel vector $[R, G, B]$ is projected onto a single luminance value using the ITU-R BT.601 dot product. Green receives the highest weight (58.7%) because the human eye is most sensitive to green light, while blue receives the lowest (11.4%). Because the weights are positive and sum to $0.299 + 0.587 + 0.114 = 1.0$, the output is mathematically guaranteed to stay within $[0, 255]$, so `np.round()` is used to avoid truncation bias before converting back to `uint8` (no clipping is needed).

```math
\text{Gray}(i, j) = 0.299 \cdot R(i, j) + 0.587 \cdot G(i, j) + 0.114 \cdot B(i, j) = [R, G, B] \cdot \mathbf{w}
```

```python
def to_grayscale(rgb):
    weights = np.array([0.299, 0.587, 0.114])
    gray = rgb @ weights
    return np.round(gray).astype(np.uint8)
```

| Pixel `(y, x)` | Input `[R, G, B]` | Dot Product (`rgb @ weights`) | Rounded `uint8` |
| :--- | :--- | :--- | :---: |
| `(0, 0)` Pure Red | `[255, 0, 0]` | `255 x 0.299 = 76.245` | `76` |
| `(0, 1)` Pure Green | `[0, 255, 0]` | `255 x 0.587 = 149.685` | `150` |
| `(1, 0)` Pure Blue | `[0, 0, 255]` | `255 x 0.114 = 29.070` | `29` |
| `(1, 1)` Mixed | `[100, 150, 200]` | `29.9 + 88.05 + 22.8 = 140.75` | `141` |

---

### 3.2 Brightness Adjustment (`adjust_brightness`) &mdash; Asel Haitham

Brightness is adjusted by adding a scalar constant $\beta$ (from `-100` to `+100`) to every entry of the image matrix ($I' = I + \beta E$, where $E$ is the all-ones matrix). Crucially, the matrix is cast from `uint8` to signed 32-bit integers (`int32`) before addition; otherwise, `uint8` arithmetic wraps values modulo 256 (for example, `uint8(210) + 50` would wrap around to `4` instead of saturating at `255`). Casting to `int32` and applying `np.clip(result, 0, 255)` clamps out-of-range pixels cleanly.

```math
I'(i, j, c) = \text{clip}\left(I(i, j, c) + \beta,\, 0,\, 255\right)
```

```python
def adjust_brightness(rgb, beta):
    result = rgb.astype(np.int32) + beta
    return np.clip(result, 0, 255).astype(np.uint8)
```

| 1. Input Matrix (`uint8`) | 2. Cast to `int32 + 50` | 3. Clipped Output (`uint8`) |
| :---: | :---: | :---: |
| `[ 180   220 ]`<br>`[  10    90 ]` | `[ 230   270 ]`<br>`[  60   140 ]` | `[ 230   255 ]`<br>`[  60   140 ]` |

---

### 3.3 Horizontal Flip (`flip_horizontal`) &mdash; Mohamed Islam &amp; Kamal Khaled

Instead of slicing columns directly, horizontal reflection is performed with pure matrix multiplication using the $W \times W$ anti-diagonal **exchange matrix $J$** (constructed by reversing the rows of the identity matrix: `np.eye(width)[::-1]`). Right-multiplying each $H \times W$ color channel matrix $A$ by $J$ (`A @ J`) swaps column $j$ with column $W - 1 - j$. (By contrast, left-multiplying by an $H \times H$ exchange matrix `J @ A` would reverse rows and produce a vertical flip.) Finally, `np.stack(channels, axis=2)` reassembles the three mirrored matrices into an `(H, W, 3)` RGB array.

```math
A_{\text{flipped}} = A J, \quad \text{where } J(i, j) = \begin{cases} 1 & \text{if } i + j = W - 1, \\ 0 & \text{otherwise} \end{cases}
```

```python
def flip_horizontal(rgb):
    width = rgb.shape[1]
    J = np.eye(width)[::-1]
    channels = [rgb[:, :, c] @ J for c in range(3)]
    return np.stack(channels, axis=2).astype(np.uint8)
```

| Channel Slice $A$ ($2 \times 3$) | Exchange Matrix $J$ ($3 \times 3$) | Mirrored Result `A @ J` |
| :---: | :---: | :---: |
| `[ 10   20   30 ]`<br>`[ 40   50   60 ]` | `[ 0   0   1 ]`<br>`[ 0   1   0 ]`<br>`[ 1   0   0 ]` | `[ 30   20   10 ]`<br>`[ 60   50   40 ]` |

---

### 3.4 Monochrome / Black & White (`to_black_white`) &mdash; Hossam Mohamed &amp; Ahmed Gamal

Image binarization reduces a 256-shade grayscale matrix into a **binary matrix** containing only two values: `0` (black) and `255` (white). The function first reuses `to_grayscale(rgb)` to obtain a single intensity matrix, then applies an element-wise step threshold $T$ chosen by the user (`0` to `255`) via `np.where()`.

```math
\text{Binary}(i, j) = \begin{cases} 255 & \text{if } \text{Gray}(i, j) \ge T, \\ 0 & \text{otherwise} \end{cases}
```

```python
def to_black_white(rgb, threshold):
    gray = to_grayscale(rgb)
    binary = np.where(gray >= threshold, 255, 0)
    return binary.astype(np.uint8)
```

| Grayscale Input ($T = 128$) | Condition (`gray >= 128`) | Binary Output (`uint8`) |
| :---: | :---: | :---: |
| `[ 76   150 ]`<br>`[ 29   128 ]` | `[ False   True ]`<br>`[ False   True ]` | `[   0   255 ]`<br>`[   0   255 ]` |

---

## 4. Web Application Integration (`app.py`)

The Flask backend acts as a lightweight wrapper around `matrix_operations.py`. It opens the uploaded image in 3-channel RGB mode (`.convert('RGB')` strips transparency from PNGs), caps huge images proportionally at a maximum of `1200 x 1200` pixels via `.thumbnail()` so the $W \times W$ flip matrix stays fast in memory, runs the chosen operation, and writes the output array into an in-memory `io.BytesIO()` PNG buffer returned directly as an `image/png` HTTP response.

```python
import io
from pathlib import Path

import numpy as np
from flask import Flask, Response, request, send_from_directory
from PIL import Image

from matrix_operations import (
    adjust_brightness,
    flip_horizontal,
    to_black_white,
    to_grayscale,
)

PUBLIC_DIR = Path(__file__).parent / "public"
app = Flask(__name__, static_folder=str(PUBLIC_DIR), static_url_path="")


def load_image_as_matrix(file):
    image = Image.open(file).convert("RGB")
    image.thumbnail((1200, 1200))
    return np.array(image)


def send_matrix_as_png(matrix):
    output = io.BytesIO()
    Image.fromarray(matrix).save(output, format="PNG")
    return Response(output.getvalue(), mimetype="image/png")


@app.route("/")
def home():
    return send_from_directory(PUBLIC_DIR, "index.html")


@app.route("/api/process", methods=["POST"])
def process_image():
    rgb = load_image_as_matrix(request.files["image"])

    operation = request.form["op"]
    if operation == "grayscale":
        result = to_grayscale(rgb)
    elif operation == "brightness":
        brightness = int(request.form["brightness"])
        result = adjust_brightness(rgb, brightness)
    elif operation == "flip":
        result = flip_horizontal(rgb)
    elif operation == "bw":
        threshold = int(request.form["threshold"])
        result = to_black_white(rgb, threshold)

    return send_matrix_as_png(result)


if __name__ == "__main__":
    app.run(debug=True)
```

---

## 5. Experimental Results (Windows XP "Bliss" Test Image)

To verify every matrix transformation end-to-end, the standard Windows XP "Bliss" photograph was loaded through `load_image_as_matrix()` (shape `965 x 1200 x 3`, dtype `uint8`) and processed with each function in `matrix_operations.py`.

<table>
  <tr>
    <th align="center">Original RGB Image (965 x 1200 x 3)</th>
    <th align="center">Grayscale Output (965 x 1200)</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/assets/bliss_original.jpg" alt="Original Bliss RGB" width="380" /></td>
    <td align="center"><img src="docs/assets/bliss_grayscale.jpg" alt="Grayscale Output" width="380" /></td>
  </tr>
</table>
<p align="center"><strong>Figure 1:</strong> Grayscale conversion via dot product <code>rgb @ [0.299, 0.587, 0.114]</code> (<code>to_grayscale</code>).</p>

<table>
  <tr>
    <th align="center">Brightness Decreased (&beta; = -60)</th>
    <th align="center">Brightness Increased (&beta; = +60)</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/assets/bliss_bright_minus.jpg" alt="Brightness -60" width="380" /></td>
    <td align="center"><img src="docs/assets/bliss_bright_plus.jpg" alt="Brightness +60" width="380" /></td>
  </tr>
</table>
<p align="center"><strong>Figure 2:</strong> Brightness adjustment with <code>int32</code> shift and <code>np.clip(..., 0, 255)</code> (<code>adjust_brightness</code>).</p>

<table>
  <tr>
    <th align="center">Original RGB Image</th>
    <th align="center">Horizontally Flipped Image (A @ J)</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/assets/bliss_original.jpg" alt="Original Bliss RGB" width="380" /></td>
    <td align="center"><img src="docs/assets/bliss_flip.jpg" alt="Horizontally Flipped" width="380" /></td>
  </tr>
</table>
<p align="center"><strong>Figure 3:</strong> Horizontal reflection by right-multiplying each channel matrix by exchange matrix <code>J</code> (<code>flip_horizontal</code>).</p>

<table>
  <tr>
    <th align="center">Original RGB Image</th>
    <th align="center">Monochrome / Binary Output (T = 128)</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/assets/bliss_original.jpg" alt="Original Bliss RGB" width="380" /></td>
    <td align="center"><img src="docs/assets/bliss_bw.png" alt="Monochrome Binary T=128" width="380" /></td>
  </tr>
</table>
<p align="center"><strong>Figure 4:</strong> Black &amp; White binarization using <code>to_grayscale()</code> followed by threshold <code>T = 128</code> (<code>to_black_white</code>).</p>

### Observations

- **Grayscale:** Collapsing the 3 RGB channels preserves fine cloud and grass shading because green grass luminance receives 58.7% weight.
- **Brightness:** Shifting by $\beta = +60$ brightens the hillside while clipping bright cloud highlights cleanly at `255` (no wrap-around artifacts); $\beta = -60$ darkens the scene uniformly while clamping deep shadows at `0`.
- **Horizontal Flip:** Right-multiplying by $J$ reverses all `1200` columns symmetrically, moving the hillside slope from left to right without altering pixel intensities.
- **Monochrome:** At $T = 128$, bright clouds and sky above the threshold map to pure white (`255`), while darker foreground hills map to pure black (`0`).

---

## 6. Conclusion

Representing images as matrices makes fundamental image processing operations both mathematically transparent and computationally fast. By expressing grayscale conversion, brightness shifting, horizontal mirroring, and binary thresholding directly as NumPy matrix and vector operations, our BS103 project connects linear algebra theory directly to practical computer vision and artificial intelligence workflows.

---

## Running Locally

Make sure Python 3.10+ is installed, then open a terminal in the project folder:

```powershell
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py app.py
```

Open `http://127.0.0.1:5000` in your browser, upload an image (large photos are resized to max `1200px` on the longest side), pick an operation, and save the PNG result.
