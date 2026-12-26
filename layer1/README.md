<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/banners/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/banners/hero-light.svg" />
    <img alt="SynthGuard Layer 1 — Document Forensics Engine" src="./assets/readme/banners/hero-light.svg" width="100%" />
  </picture>
</p>

[← Back to SynthGuard Root](../README.md)

---

## 01 — Overview

**Layer 1 — Document Forensics** is a Flask-based microservice (`port 5000`) within **SynthGuard** that evaluates uploaded identity document images for heuristic tampering indicators, synthetic generation patterns, and Indian document format consistency (Aadhaar / PAN).

- **Scope & Limitations:** Heuristic image-forensic signals indicate *possible* manipulation or synthetic generation; they do **not** constitute definitive proof of fraud, model attribution (e.g., specific generative models), or government-backed KYC verification.

---

## 02 — System Architecture

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/architecture/layer1-architecture-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/architecture/layer1-architecture-light.svg" />
    <img alt="Layer 1 Sequential Flask Architecture" src="./assets/readme/architecture/layer1-architecture-light.svg" width="100%" />
  </picture>
</p>

All 7 forensic modules execute **sequentially** inside `IndianDocumentForensics.analyze_document(image_bytes)` in [`app.py`](app.py).

---

## 03 — Document Processing Workflow

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/workflows/document-workflow-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/workflows/document-workflow-light.svg" />
    <img alt="Layer 1 Document Processing Workflow" src="./assets/readme/workflows/document-workflow-light.svg" width="100%" />
  </picture>
</p>

---

## 04 — Forensic Intelligence Engine (7 Internal Modules)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/forensics/seven-modules-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/forensics/seven-modules-light.svg" />
    <img alt="Seven Forensic Analysis Modules" src="./assets/readme/forensics/seven-modules-light.svg" width="100%" />
  </picture>
</p>

1. **Metadata Analysis (`0.15`):** Inspects EXIF tags (`PIL.ExifTags`) for editing software signatures and timestamp anomalies.
2. **AI Generation Detection (`0.25`):** Evaluates spatial smoothness, DCT coefficients, and edge patterns as heuristic indicators of synthetic generation.
3. **Manipulation Detection (`0.20`):** Performs Error Level Analysis (ELA) and ORB keypoint matching to flag potential copy-move/cloning regions.
4. **Texture Analysis (`0.15`):** Applies Gabor filter responses to detect over-smoothing or artificial sharpness.
5. **Compression Analysis (`0.10`):** Evaluates JPEG block variance and noise-level consistency.
6. **OCR Validation (`0.10`):** Extracts text via `pytesseract`, checks Aadhaar (`12` digits + Verhoeff checksum) and PAN (`ABCDE1234F`) format patterns.
7. **Edge Analysis (`0.05`):** Computes Canny edge density (`< 0.02` penalized) and Hough straight-line counts (`> 50` penalized).

---

## 05 — Scoring, Verdicts & Risk Assessment

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/scoring/forensic-scoring-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/scoring/forensic-scoring-light.svg" />
    <img alt="Layer 1 Forensic Scoring and Verdict Thresholds" src="./assets/readme/scoring/forensic-scoring-light.svg" width="100%" />
  </picture>
</p>

```math
S_{\text{L1}} = \min\!\left(100,\; 1.15 \times \frac{\sum_{i=1}^{7} w_i \, s_i}{\sum_{i=1}^{7} w_i}\right)
```

*(If `is_indian_document` is `False`, `calculate_overall_score` returns `0`.)*

---

## 06 — Technology Ecosystem

Verified from [`requirements.txt`](requirements.txt) and [`app.py`](app.py):
- **Backend:** Python, Flask `3.0.0`, Flask-CORS `4.0.0`
- **Computer Vision & Image Processing:** OpenCV (`4.8.1.78`), Pillow (`10.1.0`), scikit-image (`0.22.0`), SciPy (`1.11.4`), NumPy (`1.24.3`)
- **OCR:** `pytesseract` (`0.3.10`) + Tesseract OCR binary
- **Frontend:** HTML/JS template in [`templates/index.html`](templates/index.html)

---

## 07 — Installation & Local Execution

```powershell
# Windows PowerShell
cd layer1
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000` in your browser. *(Requires Tesseract OCR installed; `app.py` currently sets `pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"` on Windows.)*

---

## 08 — API Reference

| Method | Endpoint | Content-Type | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | `text/html` | Renders the Layer 1 web UI (`templates/index.html`) |
| `POST` | `/api/analyze` | `multipart/form-data` | Analyzes uploaded `document` file; returns `400` if missing/empty |
| `GET` | `/api/health` | `application/json` | Service health status |
| `GET` | `/health` | `application/json` | Orchestrator health check (`version: 1.0.0`) |

---

## 09 — Security, Privacy & Attribution

- **Sensitive Data:** Uploaded document bytes are processed in memory without persistent disk storage in `app.py`; production deployments should add HTTPS, authentication, rate limiting, and OCR log redaction.
- **Project Context:** Part of **SynthGuard** (PEC Hacks 3.0 FinTech Track).
