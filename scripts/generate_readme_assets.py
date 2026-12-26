"""
SynthGuard — Cyber Intelligence Command Center SVG Asset Generator (Stdlib Only).

Generates deterministic, theme-aware (dark & light) SVG assets under assets/readme/:
- banners/hero-{dark,light}.svg (1200x320)
- architecture/system-architecture-{dark,light}.svg (1200x520)
- workflows/verification-workflow-{dark,light}.svg (1200x220)
- scoring/risk-scoring-{dark,light}.svg (1200x260)
"""

from __future__ import annotations

from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "readme"

THEMES = {
    "dark": {
        "bg": "#080E19",
        "surface": "#162334",
        "panel": "#0F1A2A",
        "text": "#E6EDF3",
        "muted": "#94A3B8",
        "cyan": "#22D3EE",
        "emerald": "#34D399",
        "amber": "#F59E0B",
        "red": "#F87171",
        "border": "rgba(230,237,243,0.14)",
    },
    "light": {
        "bg": "#FFFFFF",
        "surface": "#F8FAFC",
        "panel": "#F1F5F9",
        "text": "#0F172A",
        "muted": "#475569",
        "cyan": "#0284C7",
        "emerald": "#059669",
        "amber": "#D97706",
        "red": "#DC2626",
        "border": "rgba(15,23,42,0.14)",
    },
}


def render_hero(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-labelledby="sg-t sg-d">
  <title id="sg-t">SynthGuard — Cyber Intelligence Command Center</title>
  <desc id="sg-d">Multi-layer AI-powered synthetic identity fraud detection and threat orchestration system.</desc>
  <defs>
    <style>
      .sg-tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 13px; font-weight: 700; letter-spacing: 2px; }}
      .sg-h1 {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 48px; font-weight: 800; letter-spacing: -0.8px; }}
      .sg-sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 20px; font-weight: 600; }}
      .sg-p {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 15px; }}
      .pulse {{ animation: sgPulse 3.6s ease-in-out infinite; }}
      @keyframes sgPulse {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none; opacity: 0.85; }} }}
    </style>
  </defs>
  <rect width="1200" height="320" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="319" rx="11.5" fill="none" stroke="{t['border']}" />
  <rect x="0" y="28" width="5" height="264" rx="2.5" fill="{t['cyan']}" />

  <g transform="translate(56, 0)">
    <text x="0" y="64" class="sg-tag" fill="{t['cyan']}">CYBER INTELLIGENCE COMMAND CENTER</text>
    <text x="0" y="124" class="sg-h1" fill="{t['text']}">SynthGuard</text>
    <text x="0" y="164" class="sg-sub" fill="{t['emerald']}">Multi-Layer Synthetic Identity Fraud Detection &amp; Orchestration</text>
    <text x="0" y="204" class="sg-p" fill="{t['muted']}">Document Forensics · OSINT &amp; Neo4j Graph Depth · Behavioral Biometrics · Consortium Ledger</text>
    <text x="0" y="264" class="sg-tag" fill="{t['muted']}">FASTAPI ORCHESTRATOR · FLASK · REACT · SOLIDITY</text>
  </g>

  <g transform="translate(880, 44)" fill="none">
    <rect width="276" height="232" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="22" y="34" class="sg-tag" fill="{t['cyan']}">VERIFICATION LAYERS</text>
    <circle cx="36" cy="70" r="6" fill="{t['cyan']}" class="pulse" />
    <text x="54" y="75" class="sg-p" fill="{t['text']}">L1 Document Forensics (0.25)</text>
    <circle cx="36" cy="112" r="6" fill="{t['emerald']}" class="pulse" />
    <text x="54" y="117" class="sg-p" fill="{t['text']}">L2/3 OSINT &amp; Graph (0.50)</text>
    <circle cx="36" cy="154" r="6" fill="{t['amber']}" class="pulse" />
    <text x="54" y="159" class="sg-p" fill="{t['text']}">L4 Behavioral (0.15)</text>
    <circle cx="36" cy="196" r="6" fill="{t['cyan']}" class="pulse" />
    <text x="54" y="201" class="sg-p" fill="{t['text']}">L5 Consortium (0.10)</text>
  </g>
</svg>
"""


def render_architecture(t: dict[str, str]) -> str:
    layers = [
        ("L1 · FORENSICS", "layer1/app.py (5000)", "OpenCV · Tesseract · Exif", "0.25", t["cyan"]),
        ("L2/3 · OSINT+GRAPH", "layer2and3/ (8000)", "Tavily · Neo4j · Groq/Claude", "0.50", t["emerald"]),
        ("L4 · BEHAVIORAL", "layer4/ (6000)", "Scikit-learn · Anomaly", "0.15", t["amber"]),
        ("L5 · CONSORTIUM", "layer5/ (Solidity)", "Hardhat · Web3.py", "0.10", t["cyan"]),
    ]
    l_svg = []
    for i, (title, path, tech, wt, acc) in enumerate(layers):
        x = 24 + i * 292
        l_svg.append(
            f'<g transform="translate({x}, 200)">'
            f'<rect width="276" height="148" rx="8" fill="{t["surface"]}" stroke="{acc}" stroke-opacity="0.7" />'
            f'<text x="16" y="30" class="ar-t" fill="{acc}">{title}</text>'
            f'<text x="16" y="60" class="ar-h" fill="{t["text"]}">{path}</text>'
            f'<text x="16" y="88" class="ar-s" fill="{t["muted"]}">{tech}</text>'
            f'<text x="16" y="124" class="ar-t" fill="{acc}">WEIGHT: {wt}</text>'
            f'</g>'
            f'<line x1="600" y1="150" x2="{x+138}" y2="200" stroke="{acc}" stroke-opacity="0.65" stroke-width="2" />'
            f'<line x1="{x+138}" y1="348" x2="600" y2="396" stroke="{acc}" stroke-opacity="0.65" stroke-width="2" />'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" width="1200" height="520" role="img" aria-labelledby="sa-t sa-d">
  <title id="sa-t">SynthGuard System Architecture</title>
  <desc id="sa-d">React Frontend, FastAPI Orchestrator (port 9000), 4 parallel verification service boundaries, and Weighted Fusion.</desc>
  <defs><style>
    .ar-t {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12px; font-weight: 700; letter-spacing: 0.8px; }}
    .ar-h {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 18px; font-weight: 700; }}
    .ar-s {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 14px; }}
  </style></defs>
  <rect width="1200" height="520" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="519" rx="11.5" fill="none" stroke="{t['border']}" />

  <rect x="60" y="28" width="380" height="110" rx="8" fill="{t['surface']}" stroke="{t['border']}" />
  <text x="250" y="62" text-anchor="middle" class="ar-h" fill="{t['text']}">React + Vite Frontend (5173)</text>
  <text x="250" y="92" text-anchor="middle" class="ar-s" fill="{t['muted']}">IdentityForm · DocumentUpload · GraphVisualizer</text>

  <line x1="440" y1="83" x2="500" y2="83" stroke="{t['cyan']}" stroke-width="2.2" />

  <rect x="500" y="24" width="640" height="126" rx="8" fill="{t['panel']}" stroke="{t['cyan']}" stroke-opacity="0.75" />
  <text x="820" y="56" text-anchor="middle" class="ar-t" fill="{t['cyan']}">CENTRAL ORCHESTRATOR — orchestrator/app.py (PORT 9000)</text>
  <text x="820" y="90" text-anchor="middle" class="ar-h" fill="{t['text']}">OrchestratorClient · ScoringEngine</text>
  <text x="820" y="120" text-anchor="middle" class="ar-s" fill="{t['muted']}">Async HTTP dispatch (30s timeout) &amp; weighted score aggregation</text>

  {chr(10).join(l_svg)}

  <rect x="200" y="396" width="800" height="92" rx="8" fill="{t['surface']}" stroke="{t['emerald']}" />
  <text x="600" y="434" text-anchor="middle" class="ar-h" fill="{t['emerald']}">Weighted Fusion &amp; Risk Verdict Engine</text>
  <text x="600" y="466" text-anchor="middle" class="ar-s" fill="{t['text']}">Verified (≥ 90)  ·  Suspicious / Manual Review (50–89)  ·  Reject (&lt; 50)</text>
</svg>
"""


def render_workflow(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 220" width="1200" height="220" role="img" aria-labelledby="wf-t wf-d">
  <title id="wf-t">SynthGuard Verification Workflow</title>
  <desc id="wf-d">End-to-end verification flow from submission to risk verdict.</desc>
  <defs><style>
    .wf-t {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12px; font-weight: 700; letter-spacing: 1px; }}
    .wf-h {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 18px; font-weight: 700; }}
    .wf-s {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 14px; }}
  </style></defs>
  <rect width="1200" height="220" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
  <g transform="translate(24, 34)">
    <rect width="250" height="152" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="18" y="36" class="wf-t" fill="{t['cyan']}">1. SUBMISSION</text>
    <text x="18" y="76" class="wf-h" fill="{t['text']}">POST /verify</text>
    <text x="18" y="108" class="wf-s" fill="{t['muted']}">ID image + profile + events</text>
  </g>
  <line x1="274" y1="110" x2="316" y2="110" stroke="{t['cyan']}" stroke-width="2.2" />
  <g transform="translate(316, 34)">
    <rect width="260" height="152" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="18" y="36" class="wf-t" fill="{t['emerald']}">2. PARALLEL LAYERS</text>
    <text x="18" y="76" class="wf-h" fill="{t['text']}">L1 · L2/3 · L4 · L5</text>
    <text x="18" y="108" class="wf-s" fill="{t['muted']}">Independent 0–100 scores</text>
  </g>
  <line x1="576" y1="110" x2="618" y2="110" stroke="{t['emerald']}" stroke-width="2.2" />
  <g transform="translate(618, 34)">
    <rect width="260" height="152" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="18" y="36" class="wf-t" fill="{t['amber']}">3. WEIGHTED FUSION</text>
    <text x="18" y="76" class="wf-h" fill="{t['text']}">0.25+0.50+0.15+0.10</text>
    <text x="18" y="108" class="wf-s" fill="{t['muted']}">Auto-reject &amp; red flags</text>
  </g>
  <line x1="878" y1="110" x2="920" y2="110" stroke="{t['amber']}" stroke-width="2.2" />
  <g transform="translate(920, 34)">
    <rect width="256" height="152" rx="8" fill="{t['bg']}" stroke="{t['emerald']}" />
    <text x="18" y="36" class="wf-t" fill="{t['emerald']}">4. RISK VERDICT</text>
    <text x="18" y="76" class="wf-h" fill="{t['text']}">Verified / Review / Reject</text>
    <text x="18" y="108" class="wf-s" fill="{t['muted']}">90–100 | 50–89 | 0–49</text>
  </g>
</svg>
"""


def render_scoring(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 240" width="1200" height="240" role="img" aria-labelledby="sc-t sc-d">
  <title id="sc-t">SynthGuard Weighted Scoring &amp; Verdict Thresholds</title>
  <desc id="sc-d">Visual breakdown of layer weights (0.25, 0.50, 0.15, 0.10) and verdict bands.</desc>
  <defs><style>
    .sc-t {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12px; font-weight: 700; letter-spacing: 1px; }}
    .sc-h {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 18px; font-weight: 700; }}
    .sc-s {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 14px; }}
  </style></defs>
  <rect width="1200" height="240" rx="10" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="239" rx="9.5" fill="none" stroke="{t['border']}" />

  <text x="32" y="38" class="sc-t" fill="{t['muted']}">LAYER WEIGHT DISTRIBUTION (DEFAULT ORCHESTRATOR CONFIG)</text>
  <rect x="32" y="54" width="284" height="24" rx="4" fill="{t['cyan']}" />
  <rect x="320" y="54" width="568" height="24" rx="4" fill="{t['emerald']}" />
  <rect x="892" y="54" width="170" height="24" rx="4" fill="{t['amber']}" />
  <rect x="1066" y="54" width="102" height="24" rx="4" fill="{t['muted']}" />
  <text x="32" y="102" class="sc-s" fill="{t['text']}">L1 Forensics: 25%   ·   L2/3 OSINT+Graph: 50%   ·   L4 Behavioral: 15%   ·   L5 Consortium: 10%</text>

  <text x="32" y="148" class="sc-t" fill="{t['muted']}">VERDICT DECISION BANDS (HIGHER SCORE = HIGHER TRUST)</text>
  <rect x="32" y="164" width="568" height="32" rx="4" fill="{t['red']}" fill-opacity="0.85" />
  <text x="316" y="185" text-anchor="middle" class="sc-h" fill="#FFFFFF">REJECT (0 – 49)</text>
  <rect x="604" y="164" width="446" height="32" rx="4" fill="{t['amber']}" fill-opacity="0.9" />
  <text x="827" y="185" text-anchor="middle" class="sc-h" fill="#FFFFFF">MANUAL REVIEW (50 – 89)</text>
  <rect x="1054" y="164" width="114" height="32" rx="4" fill="{t['emerald']}" />
  <text x="1111" y="185" text-anchor="middle" class="sc-h" fill="#FFFFFF">90–100</text>
</svg>
"""


def main() -> None:
    for sub in ("banners", "architecture", "workflows", "scoring"):
        (OUT_DIR / sub).mkdir(parents=True, exist_ok=True)
    for theme_name, t in THEMES.items():
        (OUT_DIR / "banners" / f"hero-{theme_name}.svg").write_text(render_hero(t), encoding="utf-8")
        (OUT_DIR / "architecture" / f"system-architecture-{theme_name}.svg").write_text(render_architecture(t), encoding="utf-8")
        (OUT_DIR / "workflows" / f"verification-workflow-{theme_name}.svg").write_text(render_workflow(t), encoding="utf-8")
        (OUT_DIR / "scoring" / f"risk-scoring-{theme_name}.svg").write_text(render_scoring(t), encoding="utf-8")
    print("Generated 8 SynthGuard Cyber Intelligence SVGs.")


if __name__ == "__main__":
    main()
