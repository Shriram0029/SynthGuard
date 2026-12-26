<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/banners/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/banners/hero-light.svg" />
    <img alt="SynthGuard — Cyber Intelligence Command Center" src="./assets/readme/banners/hero-light.svg" width="100%" />
  </picture>
</p>

---

## Table of Contents

1. [Overview & Problem Statement](#overview--problem-statement)
2. [System Architecture](#system-architecture)
3. [End-to-End Verification Workflow](#end-to-end-verification-workflow)
4. [Central Orchestrator](#central-orchestrator)
5. [Layer 1 — Document Forensics](#layer-1--document-forensics)
6. [Layer 2 & 3 — OSINT & Graph Identity Depth](#layer-2--3--osint--graph-identity-depth)
7. [Layer 4 — Behavioral Biometrics](#layer-4--behavioral-biometrics)
8. [Layer 5 — Consortium Blockchain Ledger](#layer-5--consortium-blockchain-ledger)
9. [Risk Scoring & Decision Intelligence](#risk-scoring--decision-intelligence)
10. [Frontend Application](#frontend-application)
11. [API Reference & Repository Structure](#api-reference--repository-structure)
12. [Installation, Security & Limitations](#installation-security--limitations)

---

## Overview & Problem Statement

**SynthGuard** is a multi-layer AI and cybersecurity prototype designed to detect **synthetic identity fraud** by evaluating identity depth, document authenticity, behavioral biometrics, and cross-platform consortium trust rather than relying solely on static document checks.

- **Higher Score = Higher Trust:** Each layer outputs a `0–100` trust score.
- **Weighted Fusion:** The Central Orchestrator aggregates layer scores into a final verdict: **Verified** (`90–100`), **Manual Review** (`50–89`), or **Reject** (`0–49`).

---

## System Architecture

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/architecture/system-architecture-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/architecture/system-architecture-light.svg" />
    <img alt="SynthGuard 5-Layer System Architecture" src="./assets/readme/architecture/system-architecture-light.svg" width="100%" />
  </picture>
</p>

---

## End-to-End Verification Workflow

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/workflows/verification-workflow-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/workflows/verification-workflow-light.svg" />
    <img alt="SynthGuard End-to-End Verification Workflow" src="./assets/readme/workflows/verification-workflow-light.svg" width="100%" />
  </picture>
</p>

1. **Submission:** The React frontend submits identity attributes, an uploaded ID document, and behavioral interaction events to `POST /verify` on the Orchestrator (`port 9000`).
2. **Parallel Dispatch:** `OrchestratorClient` dispatches async HTTP requests (default `30s` timeout) to enabled layers (`layer1` on `5000`, `layer2and3` on `8000`, `layer4` on `6000`) and queries `layer5` (Consortium Ledger).
3. **Weighted Fusion & Auto-Reject:** `ScoringEngine` checks critical auto-reject rules, computes the weighted average, collects red flags and trust indicators, and assigns a final verdict.

---

## Central Orchestrator

* **Source:** [`orchestrator/app.py`](orchestrator/app.py), [`orchestrator/layer_clients.py`](orchestrator/layer_clients.py), [`orchestrator/scoring_engine.py`](orchestrator/scoring_engine.py), [`orchestrator/models.py`](orchestrator/models.py)
* **Framework:** FastAPI with async `lifespan` startup health checks and CORS middleware.
* **Resilience:** Individual layer enable/disable flags (`LAYER1_ENABLED`, `LAYER2_3_ENABLED`, `LAYER4_ENABLED`, `LAYER5_ENABLED`) and configurable `REQUEST_TIMEOUT`.

---

## Layer 1 — Document Forensics

* **Source:** [`layer1/app.py`](layer1/app.py) (`IndianDocumentForensics`)
* **Pipeline:** Decodes uploaded image bytes via OpenCV (`cv2.imdecode`), detects Indian identity documents (Aadhaar / PAN) via `pytesseract` OCR and keyword/regex matching, and runs:
  * **Metadata Analysis:** EXIF tag inspection (`PIL.ExifTags`).
  * **AI Generation & Manipulation Detection:** Pixel-level inconsistency, texture (`skimage.feature`), compression, and edge analysis (`scipy.ndimage`).
  * **Scoring:** Computes `overall_score` (`0–100`) with a `-30` penalty if the document is not recognized as an Indian ID.

---

## Layer 2 & 3 — OSINT & Graph Identity Depth

* **Source:** [`layer2and3/backend/app.py`](layer2and3/backend/app.py), [`osint_engine.py`](layer2and3/backend/osint_engine.py), [`graph_engine.py`](layer2and3/backend/graph_engine.py), [`claude_analyzer.py`](layer2and3/backend/claude_analyzer.py), [`red_flags.py`](layer2and3/backend/red_flags.py)
* **Responsibility:** Layer 2 queries external OSINT/search APIs (Tavily, Numverify, Abstract API) to assess digital footprint age, while Layer 3 models relationships between email, phone, and identity attributes in Neo4j to evaluate graph density and flag anomalies.

---

## Layer 4 — Behavioral Biometrics

* **Source:** [`layer4/run.py`](layer4/run.py), [`layer4/smart_auth.py`](layer4/smart_auth.py), [`layer4/behavioral_data_collector.py`](layer4/behavioral_data_collector.py), [`layer4/auth_system/`](layer4/auth_system/README.md)
* **Responsibility:** Captures mouse, keystroke, and timing events from the frontend (`useBehavioralTracking.js`) and evaluates human vs. automated bot patterns using `baseline_model.py`, `adaptive_model.py`, `anomaly_detector.py`, and `continuous_trainer.py`.

---

## Layer 5 — Consortium Blockchain Ledger

* **Source:** [`layer5/contracts/SynthGuardConsortium.sol`](layer5/contracts/SynthGuardConsortium.sol), [`layer5/backend/blockchain_service.py`](layer5/backend/blockchain_service.py)
* **On-Chain Storage:** Stores `IdentityRecord` structs keyed by `bytes32 identityHash` (SHA-256 hash of PII — **no raw PII is stored on-chain**), containing `trustScore` (`0–100`), `timestamp`, `verifier`, `isFlagged`, `flagReason`, and `verificationCount`.
* **Access Control:** Protected by OpenZeppelin `Ownable` and `onlyAuthorized` modifier (`storeIdentity`, `flagIdentity`).

---

## Risk Scoring & Decision Intelligence

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/scoring/risk-scoring-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/scoring/risk-scoring-light.svg" />
    <img alt="SynthGuard Weighted Scoring and Verdict Thresholds" src="./assets/readme/scoring/risk-scoring-light.svg" width="100%" />
  </picture>
</p>

```math
S_{\text{final}} = 0.25 \cdot S_{\text{L1}} + 0.50 \cdot S_{\text{L2/3}} + 0.15 \cdot S_{\text{L4}} + 0.10 \cdot S_{\text{L5}}
```

*(Weights are normalized automatically by `ScoringEngine` if custom environment weights do not sum to `1.0`.)*

---

## Frontend Application

* **Source:** [`frontend/`](frontend/README.md) (React + Vite)
* **Key Components:** [`IdentityForm.jsx`](frontend/src/components/IdentityForm.jsx), [`DocumentUpload.jsx`](frontend/src/components/DocumentUpload.jsx), [`GraphVisualizer.jsx`](frontend/src/components/GraphVisualizer.jsx), [`LayerBreakdown.jsx`](frontend/src/components/LayerBreakdown.jsx), [`RedFlagsPanel.jsx`](frontend/src/components/RedFlagsPanel.jsx), [`ScoreDisplay.jsx`](frontend/src/components/ScoreDisplay.jsx), [`VerdictDisplay.jsx`](frontend/src/components/VerdictDisplay.jsx).

---

## API Reference & Repository Structure

| Service | Method & Route | Purpose |
| :--- | :--- | :--- |
| Orchestrator (`9000`) | `POST /verify` | Trigger multi-layer identity verification |
| Orchestrator (`9000`) | `POST /behavior/capture` | Capture behavioral biometric events |
| Orchestrator (`9000`) | `GET /score/{session_id}` | Retrieve layer-wise scores |
| Orchestrator (`9000`) | `GET /verdict/{session_id}` | Retrieve final weighted verdict |

```text
SynthGuard/
├── frontend/               # React + Vite web dashboard (port 5173)
├── orchestrator/           # FastAPI central orchestrator (port 9000)
├── layer1/                 # Flask document forensics service (port 5000)
├── layer2and3/             # OSINT & Neo4j graph identity depth (port 8000)
├── layer4/                 # Behavioral biometrics & anomaly detection (port 6000)
├── layer5/                 # Solidity consortium contract & Web3 service
├── assets/readme/          # Theme-aware Cyber Intelligence SVGs
├── scripts/                # Documentation SVG generator
└── docs/                   # Maintainer documentation
```

---

## Installation, Security & Limitations

```powershell
# 1. Start Central Orchestrator
cd orchestrator
pip install -r requirements.txt
python app.py

# 2. Start React Frontend (separate terminal)
cd frontend
npm install
npm run dev
```

- **Human-in-the-Loop:** Automated risk scores are decision-support indicators requiring human review; they do not establish fraud with certainty.
- **Prototype Scope:** No regulatory compliance (GDPR, SOC 2, ISO 27001) is claimed.
