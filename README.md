<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/banners/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/banners/hero-light.svg" />
    <img alt="SynthGuard — Cyber Intelligence and AI Security" src="./assets/readme/banners/hero-light.svg" width="100%" />
  </picture>
</p>

---

## Overview & Problem Statement

**SynthGuard** is a multi-layer AI and cybersecurity system designed to detect **synthetic identity fraud** by evaluating identity depth, behavioral authenticity, and cross-platform trust rather than relying solely on static document checks.

Modern synthetic identities combine fabricated or AI-generated documents with plausible personal attributes. SynthGuard addresses this by orchestrating five verification layers in parallel and fusing their outputs into a single weighted risk verdict:

- **Verified (`90–100`):** Strong multi-layer consistency across document, OSINT, graph, behavioral, and ledger signals.
- **Manual Review (`50–89`):** Mixed or inconclusive signals requiring human analyst inspection.
- **Reject (`0–49`):** High-risk indicators of synthetic or tampered identity attributes.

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

---

## Module-by-Module Technical Deep Dive

| Layer / Service | Directory | Responsibility & Key Implementation | Weight |
| :--- | :--- | :--- | :---: |
| **Central Orchestrator** | [`orchestrator/`](orchestrator/README.md) | Dispatches layer requests via [`layer_clients.py`](orchestrator/layer_clients.py) and computes weighted fusion in [`scoring_engine.py`](orchestrator/scoring_engine.py). | — |
| **Layer 1 — Document Forensics** | [`layer1/`](layer1/README.md) | Analyzes uploaded identity images for EXIF metadata, pixel-level inconsistencies, and tampering in [`layer1/app.py`](layer1/app.py). | `0.25` |
| **Layer 2 & 3 — OSINT & Graph Depth** | [`layer2and3/`](layer2and3/README.md) | Discovers digital footprint via [`osint_engine.py`](layer2and3/backend/osint_engine.py), builds identity relationship graphs in [`graph_engine.py`](layer2and3/backend/graph_engine.py), and flags anomalies in [`red_flags.py`](layer2and3/backend/red_flags.py). | `0.50` |
| **Layer 4 — Behavioral Biometrics** | [`layer4/`](layer4/README.md) | Captures interaction timing/events via [`behavioral_data_collector.py`](layer4/behavioral_data_collector.py) and evaluates bot/human patterns in [`auth_system/`](layer4/auth_system/README.md). | `0.15` |
| **Layer 5 — Consortium Ledger** | [`layer5/`](layer5/README.md) | Records and queries hashed identity fingerprints via [`SynthGuardConsortium.sol`](layer5/contracts/SynthGuardConsortium.sol) and [`blockchain_service.py`](layer5/backend/blockchain_service.py). | `0.10` |
| **Frontend Dashboard** | [`frontend/`](frontend/README.md) | React + Vite interface with [`IdentityForm.jsx`](frontend/src/components/IdentityForm.jsx), [`DocumentUpload.jsx`](frontend/src/components/DocumentUpload.jsx), [`GraphVisualizer.jsx`](frontend/src/components/GraphVisualizer.jsx), and [`VerdictDisplay.jsx`](frontend/src/components/VerdictDisplay.jsx). | — |

---

## Technology Ecosystem

- **AI / ML & Forensics:** Python, OpenCV, scikit-image, Scikit-learn, ExifTool, Claude Analyzer
- **OSINT & Graph Intelligence:** Tavily API, Neo4j
- **Backend & Orchestration:** Python, FastAPI / Flask (`app.py`)
- **Frontend:** React, Vite, JavaScript (`useBehavioralTracking.js`)
- **Blockchain & Smart Contracts:** Solidity (`SynthGuardConsortium.sol`), Hardhat, Web3.py

---

## Repository Structure

```text
SynthGuard/
├── frontend/               # React + Vite web dashboard
├── orchestrator/           # Central scoring & parallel layer dispatch
├── layer1/                 # Document forensics service
├── layer2and3/             # OSINT intelligence & Neo4j graph identity depth
├── layer4/                 # Behavioral biometrics & adaptive anomaly detection
├── layer5/                 # Solidity consortium contract & Web3 service
├── assets/readme/          # Theme-aware documentation SVGs
├── scripts/                # Documentation SVG generator
└── docs/                   # Maintainer documentation
```

---

## Installation & Execution

> **Note:** Configure local `.env` files from `.env.example` templates before running services. Never commit real API keys or credentials.

```powershell
# 1. Start the Central Orchestrator
cd orchestrator
pip install -r requirements.txt
python app.py

# 2. Start the React Frontend (in a separate terminal)
cd frontend
npm install
npm run dev
```

Refer to each layer's `README.md` ([`layer1/`](layer1/README.md), [`layer2and3/`](layer2and3/README.md), [`layer4/`](layer4/README.md), [`layer5/`](layer5/README.md)) for service-specific startup instructions.

### Orchestrator API Endpoints

| Method | Route | Purpose |
| :--- | :--- | :--- |
| `POST` | `/verify` | Submit identity payload and trigger multi-layer verification |
| `POST` | `/behavior/capture` | Capture behavioral biometric interaction events |
| `GET` | `/score/{session_id}` | Retrieve layer-wise scores for an active session |
| `GET` | `/verdict/{session_id}` | Retrieve final weighted verdict (`Verified` / `Manual Review` / `Reject`) |

---

## Security, Privacy & Responsible Usage

- **Human-in-the-Loop:** Automated risk scores and verdicts are decision-support indicators and require human review before taking account or legal action.
- **Data Minimization:** Layer 5 stores hashed identity fingerprints rather than raw PII on the consortium ledger.
- **Scope & Limitations:** This repository is a research/engineering prototype; no regulatory compliance (e.g., GDPR, SOC 2, ISO 27001) is claimed.
