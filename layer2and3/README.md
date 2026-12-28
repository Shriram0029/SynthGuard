<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/banners/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/banners/hero-light.svg" />
    <img alt="SynthGuard Layer 2 and 3 — Identity Intelligence and Graph Forensics" src="./assets/readme/banners/hero-light.svg" width="100%" />
  </picture>
</p>

[← Back to SynthGuard Root](../README.md)

---

## Overview

**Layer 2 & Layer 3** (`port 8000`) form SynthGuard's unified **Identity Intelligence & Graph Forensics** service. Rather than relying solely on document images, this service evaluates an identity's digital footprint, cross-source consistency, and relationship graph depth:

- **Layer 2 — OSINT & Enrichment:** Generates targeted search queries (`GoogleDorkGenerator`), queries external search/validation APIs (`Tavily` / `SerpAPI`, `HaveIBeenPwned`, `Numverify`, `India Post`), and analyzes domain/email trust.
- **Layer 3 — Graph Identity Depth:** Models identity attributes and discovered evidence as a **NetworkX** graph (`IdentityGraphBuilder`), evaluating connection density and temporal age.

---

## System Architecture

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/architecture/layer23-architecture-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/architecture/layer23-architecture-light.svg" />
    <img alt="Layer 2 and 3 Unified Architecture" src="./assets/readme/architecture/layer23-architecture-light.svg" width="100%" />
  </picture>
</p>

---

## Graph Intelligence & Temporal Modeling

Implemented in [`backend/graph_engine.py`](backend/graph_engine.py) using **NetworkX**:

- **Supported Node Types:** `PERSON`, `EMAIL`, `PHONE`, `AADHAAR`, `PAN`, `ADDRESS`, `SOCIAL_PROFILE`, `DOMAIN`, `BREACH`.
- **Relationship Types:** `HAS_EMAIL`, `HAS_PHONE`, `HAS_AADHAAR`, `HAS_PAN`, `LIVED_AT`, `HAS_PROFILE`, `APPEARED_ON`, `MENTIONED_IN`, `LINKED_TO`, `USED_WITH`, `BREACHED_IN`, `VERIFIED_TOGETHER`, `REGISTERED_WITH`, `ASSOCIATED_WITH`.
- **Temporal Age Color Mapping (`get_age_color`):** `>= 10 years` (`#00C853`), `5–10 years` (`#4CAF50`), `3–5 years` (`#CDDC39`), `1–3 years` (`#FFC107`), `< 1 year` (`#FF5722`).

---

## Unified Scoring & Red-Flag Detection

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/scoring/unified-scoring-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/scoring/unified-scoring-light.svg" />
    <img alt="Unified Scoring Engine Weights" src="./assets/readme/scoring/unified-scoring-light.svg" width="100%" />
  </picture>
</p>

- **Scoring (`backend/scoring_engine.py`):** Combines **60% OSINT Signals** (Format `12%`, Temporal `12%`, Cross-Ref `8%`, Presence `8%`, Domain Trust `6%`, Behavioral `6%`, Breach History `4%`, Geographic `4%`), **20% Graph Signals** (Connection Count `8%`, Temporal Depth `8%`, Diversity `4%`), and **20% AI Verdict Adjustment** (`claude_analyzer.py`).
- **Red-Flag Detection (`backend/red_flags.py`):** Flags disposable email domains (`DISPOSABLE_EMAIL_DOMAINS`), suspicious random local-parts (`is_legitimate_email_pattern`), and Aadhaar/PAN inconsistencies while whitelisting educational domains (`.edu`, `.ac.in`, etc.) and student ID patterns.

---

## Installation & Execution

```powershell
# 1. Configure environment from template
cd layer2and3
Copy-Item env_example backend/.env

# 2. Start FastAPI Backend (port 8000)
cd backend
pip install -r requirements.txt
python -m uvicorn app:app --reload --port 8000

# 3. Start React + vis-network Frontend (separate terminal)
cd ..\frontend
npm install
npm run dev
```

*(External integrations such as Tavily/SerpAPI, Numverify, Abstract API, and Anthropic/Groq require valid API keys in `backend/.env`.)*

---

## API Reference

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Health check with `APIConfig.get_status()` |
| `GET` | `/health` | Orchestrator health check (`Layer 2&3 - OSINT + Graph Analysis`) |
| `GET` | `/docs` | Interactive Swagger UI |

---

## Security, Privacy & Limitations

- **Inconclusive Footprints:** Absence of a public OSINT footprint does **not** prove an identity is fraudulent; it is treated as an inconclusive signal requiring human review.
- **External Dependencies:** Live OSINT and AI verdict features depend on third-party API availability and valid keys.
