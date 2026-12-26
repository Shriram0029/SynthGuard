"""
SynthGuard Layer 1 — Digital Document Forensics Engine SVG Generator (Stdlib Only).

Generates deterministic, theme-aware (dark & light) SVGs under layer1/assets/readme/.
"""

from __future__ import annotations

import html
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "readme"

THEMES = {
    "dark": {
        "bg": "#080F19",
        "surface": "#101F2E",
        "panel": "#102638",
        "text": "#F1F5F9",
        "muted": "#94A3B8",
        "cyan": "#22D3EE",
        "blue": "#38BDF8",
        "indigo": "#818CF8",
        "emerald": "#34D399",
        "amber": "#F59E0B",
        "red": "#F87171",
        "border": "#24384A",
    },
    "light": {
        "bg": "#FFFFFF",
        "surface": "#F8FAFC",
        "panel": "#F1F5F9",
        "text": "#0F172A",
        "muted": "#475569",
        "cyan": "#0284C7",
        "blue": "#0369A1",
        "indigo": "#4F46E5",
        "emerald": "#059669",
        "amber": "#D97706",
        "red": "#DC2626",
        "border": "#CBD5E1",
    },
}


def render_hero(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-labelledby="l1-t l1-d">
  <title id="l1-t">SynthGuard Layer 1 — Document Forensics Engine</title>
  <desc id="l1-d">Heuristic digital document forensics, OCR validation, and tampering indicator analysis.</desc>
  <defs><style>
    .tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 13px; font-weight: 700; letter-spacing: 2px; }}
    .h1 {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 44px; font-weight: 800; letter-spacing: -0.7px; }}
    .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 19px; font-weight: 500; }}
    .p {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 14.5px; }}
    .scan {{ animation: scanY 3.5s ease-in-out infinite; }}
    @keyframes scanY {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(120px); }} }}
    @media (prefers-reduced-motion: reduce) {{ .scan {{ animation: none; }} }}
  </style></defs>
  <rect width="1200" height="320" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="319" rx="11.5" fill="none" stroke="{t['border']}" />
  <rect x="0" y="28" width="5" height="264" rx="2.5" fill="{t['cyan']}" />
  <g transform="translate(56, 0)">
    <text x="0" y="64" class="tag" fill="{t['cyan']}">SYNTHGUARD · LAYER 01</text>
    <text x="0" y="122" class="h1" fill="{t['text']}">Document Forensics Engine</text>
    <text x="0" y="160" class="sub" fill="{t['blue']}">7-Module Heuristic Image Forensics &amp; OCR Validation</text>
    <text x="0" y="198" class="p" fill="{t['muted']}">Metadata · AI Heuristics · ELA/ORB Manipulation · Gabor Texture · JPEG · OCR · Canny Edges</text>
    <text x="0" y="260" class="tag" fill="{t['indigo']}">FLASK API (PORT 5000) · OPENCV · TESSERACT OCR</text>
  </g>
  <!-- Fictional Document Scanner Motif -->
  <g transform="translate(920, 48)">
    <rect width="220" height="224" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
    <rect x="24" y="34" width="52" height="62" rx="4" fill="{t['panel']}" stroke="{t['cyan']}" stroke-opacity="0.6" />
    <rect x="90" y="38" width="104" height="12" rx="2" fill="{t['panel']}" />
    <rect x="90" y="60" width="84" height="10" rx="2" fill="{t['panel']}" />
    <rect x="90" y="80" width="96" height="10" rx="2" fill="{t['panel']}" />
    <rect x="24" y="118" width="172" height="12" rx="2" fill="{t['panel']}" />
    <rect x="24" y="142" width="140" height="12" rx="2" fill="{t['panel']}" />
    <line x1="14" y1="42" x2="206" y2="42" stroke="{t['cyan']}" stroke-width="2.5" class="scan" />
    <text x="110" y="198" text-anchor="middle" class="tag" fill="{t['cyan']}">FORENSIC SCAN</text>
  </g>
</svg>
"""


def render_architecture(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 360" width="1200" height="360" role="img" aria-labelledby="l1a-t l1a-d">
  <title id="l1a-t">Layer 1 Architecture</title>
  <desc id="l1a-d">Sequential Flask API pipeline inside layer1/app.py.</desc>
  <defs><style>
    .ah {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 16px; font-weight: 700; }}
    .at {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; font-weight: 700; }}
    .as {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 13px; }}
  </style></defs>
  <rect width="1200" height="360" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="359" rx="11.5" fill="none" stroke="{t['border']}" />
  <g transform="translate(28, 40)">
    <rect width="240" height="120" rx="8" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="18" y="34" class="at" fill="{t['cyan']}">1. CLIENT / ORCHESTRATOR</text>
    <text x="18" y="64" class="ah" fill="{t['text']}">POST /api/analyze</text>
    <text x="18" y="90" class="as" fill="{t['muted']}">multipart/form-data (document)</text>
  </g>
  <line x1="268" y1="100" x2="318" y2="100" stroke="{t['cyan']}" stroke-width="2" />
  <g transform="translate(318, 40)">
    <rect width="260" height="120" rx="8" fill="{t['surface']}" stroke="{t['cyan']}" stroke-opacity="0.6" />
    <text x="18" y="34" class="at" fill="{t['cyan']}">2. DOC CLASSIFICATION</text>
    <text x="18" y="64" class="ah" fill="{t['text']}">detect_indian_document()</text>
    <text x="18" y="90" class="as" fill="{t['muted']}">OCR + Aadhaar/PAN regex</text>
  </g>
  <line x1="578" y1="100" x2="628" y2="100" stroke="{t['blue']}" stroke-width="2" />
  <g transform="translate(628, 40)">
    <rect width="260" height="120" rx="8" fill="{t['surface']}" stroke="{t['blue']}" stroke-opacity="0.6" />
    <text x="18" y="34" class="at" fill="{t['blue']}">3. 7-MODULE FORENSICS</text>
    <text x="18" y="64" class="ah" fill="{t['text']}">Sequential Analysis</text>
    <text x="18" y="90" class="as" fill="{t['muted']}">EXIF · AI · ELA · Gabor · JPEG · OCR · Edge</text>
  </g>
  <line x1="888" y1="100" x2="938" y2="100" stroke="{t['indigo']}" stroke-width="2" />
  <g transform="translate(938, 40)">
    <rect width="234" height="120" rx="8" fill="{t['surface']}" stroke="{t['indigo']}" stroke-opacity="0.6" />
    <text x="18" y="34" class="at" fill="{t['indigo']}">4. SCORING &amp; VERDICT</text>
    <text x="18" y="64" class="ah" fill="{t['text']}">overall_score (0–100)</text>
    <text x="18" y="90" class="as" fill="{t['muted']}">Verdict + Risk Level JSON</text>
  </g>
  <rect x="28" y="200" width="1144" height="120" rx="8" fill="{t['panel']}" stroke="{t['border']}" />
  <text x="48" y="238" class="at" fill="{t['cyan']}">LAYER 1 BOUNDARY (layer1/app.py · PORT 5000)</text>
  <text x="48" y="268" class="as" fill="{t['text']}">All 7 forensic modules execute sequentially inside IndianDocumentForensics.analyze_document(image_bytes).</text>
  <text x="48" y="294" class="as" fill="{t['muted']}">If is_indian_document is False, calculate_overall_score() returns 0 (hard rejection).</text>
</svg>
"""


def render_workflow(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 180" width="1200" height="180" role="img" aria-labelledby="l1w-t l1w-d">
  <title id="l1w-t">Layer 1 Document Processing Workflow</title>
  <desc id="l1w-d">Upload, validation, Indian document check, 7-module forensics, and JSON response.</desc>
  <defs><style>
    .wt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; font-weight: 700; }}
    .wh {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 16px; font-weight: 700; }}
    .ws {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 13px; }}
  </style></defs>
  <rect width="1200" height="180" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
  <g transform="translate(24, 28)">
    <rect width="248" height="124" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="16" y="30" class="wt" fill="{t['cyan']}">1. UPLOAD &amp; DECODE</text>
    <text x="16" y="64" class="wh" fill="{t['text']}">cv2.imdecode</text>
    <text x="16" y="92" class="ws" fill="{t['muted']}">400 if empty / missing</text>
  </g>
  <line x1="272" y1="90" x2="316" y2="90" stroke="{t['cyan']}" stroke-width="2" />
  <g transform="translate(316, 28)">
    <rect width="260" height="124" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="16" y="30" class="wt" fill="{t['blue']}">2. DOC CHECK</text>
    <text x="16" y="64" class="wh" fill="{t['text']}">Confidence ≥ 50?</text>
    <text x="16" y="92" class="ws" fill="{t['muted']}">Non-Indian → score 0</text>
  </g>
  <line x1="576" y1="90" x2="620" y2="90" stroke="{t['blue']}" stroke-width="2" />
  <g transform="translate(620, 28)">
    <rect width="260" height="124" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="16" y="30" class="wt" fill="{t['indigo']}">3. 7-MODULE RUN</text>
    <text x="16" y="64" class="wh" fill="{t['text']}">Weighted Fusion</text>
    <text x="16" y="92" class="ws" fill="{t['muted']}">min(100, score × 1.15)</text>
  </g>
  <line x1="880" y1="90" x2="924" y2="90" stroke="{t['indigo']}" stroke-width="2" />
  <g transform="translate(924, 28)">
    <rect width="252" height="124" rx="8" fill="{t['bg']}" stroke="{t['emerald']}" />
    <text x="16" y="30" class="wt" fill="{t['emerald']}">4. RESPONSE</text>
    <text x="16" y="64" class="wh" fill="{t['text']}">Verdict + Risk</text>
    <text x="16" y="92" class="ws" fill="{t['muted']}">Low / Med / High / Crit</text>
  </g>
</svg>
"""


MODULES = [
    ("01 · Metadata Analysis", "0.15", "EXIF tags & software signatures"),
    ("02 · AI Generation", "0.25", "Smoothness, DCT & edge heuristics"),
    ("03 · Manipulation", "0.20", "ELA & ORB feature matching"),
    ("04 · Texture Analysis", "0.15", "Gabor filter & sharpness checks"),
    ("05 · Compression", "0.10", "JPEG block variance & noise"),
    ("06 · OCR Validation", "0.10", "Aadhaar/PAN regex & Verhoeff"),
    ("07 · Edge Analysis", "0.05", "Canny density & Hough lines"),
]


def render_modules(t: dict[str, str]) -> str:
    cards = []
    for i, (name, wt, desc) in enumerate(MODULES):
        row = 0 if i < 4 else 1
        col = i if i < 4 else i - 4
        x = 24 + col * 292
        y = 24 + row * 144
        cards.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect width="276" height="124" rx="8" fill="{t["surface"]}" stroke="{t["border"]}" />'
            f'<text x="16" y="30" class="mt" fill="{t["cyan"]}">WEIGHT: {wt}</text>'
            f'<text x="16" y="58" class="mh" fill="{t["text"]}">{html.escape(name)}</text>'
            f'<text x="16" y="86" class="ms" fill="{t["muted"]}">{html.escape(desc)}</text>'
            f'</g>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 316" width="1200" height="316" role="img" aria-labelledby="l1m-t l1m-d">
  <title id="l1m-t">Seven Forensic Analysis Modules</title>
  <desc id="l1m-d">The seven internal forensic modules of Layer 1 with their verified weights.</desc>
  <defs><style>
    .mt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; }}
    .mh {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 15.5px; font-weight: 700; }}
    .ms {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 12.5px; }}
  </style></defs>
  <rect width="1200" height="316" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="315" rx="11.5" fill="none" stroke="{t['border']}" />
  {chr(10).join(cards)}
</svg>
"""


def render_scoring(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 220" width="1200" height="220" role="img" aria-labelledby="l1s-t l1s-d">
  <title id="l1s-t">Layer 1 Forensic Scoring &amp; Verdict Thresholds</title>
  <desc id="l1s-d">Verified weights and verdict/risk thresholds from layer1/app.py.</desc>
  <defs><style>
    .st {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; font-weight: 700; }}
    .sh {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 15px; font-weight: 700; }}
  </style></defs>
  <rect width="1200" height="220" rx="10" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="219" rx="9.5" fill="none" stroke="{t['border']}" />
  <text x="28" y="34" class="st" fill="{t['muted']}">VERDICT &amp; RISK THRESHOLDS (get_verdict / get_risk_level)</text>
  <rect x="28" y="54" width="450" height="36" rx="4" fill="{t['red']}" fill-opacity="0.85" />
  <text x="253" y="77" text-anchor="middle" class="sh" fill="#FFFFFF">0–39: REJECTED (Critical)</text>
  <rect x="482" y="54" width="225" height="36" rx="4" fill="{t['amber']}" fill-opacity="0.9" />
  <text x="594" y="77" text-anchor="middle" class="sh" fill="#FFFFFF">40–59: High</text>
  <rect x="711" y="54" width="225" height="36" rx="4" fill="{t['cyan']}" />
  <text x="823" y="77" text-anchor="middle" class="sh" fill="#FFFFFF">60–79: Medium</text>
  <rect x="940" y="54" width="232" height="36" rx="4" fill="{t['emerald']}" />
  <text x="1056" y="77" text-anchor="middle" class="sh" fill="#FFFFFF">80–100: Low</text>
  <text x="28" y="132" class="st" fill="{t['muted']}">WEIGHTS: AI Gen (25%) · Manipulation (20%) · Metadata (15%) · Texture (15%) · Compression (10%) · OCR (10%) · Edge (5%)</text>
  <text x="28" y="164" class="st" fill="{t['cyan']}">BOOST: min(100, weighted_score × 1.15) when is_indian_document == True</text>
</svg>
"""


def main() -> None:
    for sub in ("banners", "architecture", "workflows", "forensics", "scoring"):
        (OUT_DIR / sub).mkdir(parents=True, exist_ok=True)
    for theme_name, t in THEMES.items():
        (OUT_DIR / "banners" / f"hero-{theme_name}.svg").write_text(render_hero(t), encoding="utf-8")
        (OUT_DIR / "architecture" / f"layer1-architecture-{theme_name}.svg").write_text(render_architecture(t), encoding="utf-8")
        (OUT_DIR / "workflows" / f"document-workflow-{theme_name}.svg").write_text(render_workflow(t), encoding="utf-8")
        (OUT_DIR / "forensics" / f"seven-modules-{theme_name}.svg").write_text(render_modules(t), encoding="utf-8")
        (OUT_DIR / "scoring" / f"forensic-scoring-{theme_name}.svg").write_text(render_scoring(t), encoding="utf-8")
    print("Generated 10 Layer 1 Document Forensics SVGs.")


if __name__ == "__main__":
    main()
