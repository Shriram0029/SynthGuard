"""
SynthGuard — Cyber Intelligence & AI Security SVG Asset Generator (Stdlib Only).

Generates deterministic, theme-aware (dark & light) SVG assets under assets/readme/:
- banners/hero-{dark,light}.svg (1200x280)
- architecture/system-architecture-{dark,light}.svg (1200x440)
- workflows/verification-workflow-{dark,light}.svg (1200x170)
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
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 280" width="1200" height="280" role="img" aria-labelledby="sg-t sg-d">
  <title id="sg-t">SynthGuard — Cyber Intelligence &amp; AI Security</title>
  <desc id="sg-d">Multi-layer AI-powered synthetic identity fraud detection and threat orchestration system.</desc>
  <defs>
    <style>
      .sg-tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 2px; }}
      .sg-h1 {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 46px; font-weight: 800; letter-spacing: -0.8px; }}
      .sg-sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 17px; font-weight: 500; }}
      .sg-p {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 14px; }}
      .pulse {{ animation: sgPulse 3.6s ease-in-out infinite; }}
      @keyframes sgPulse {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none; opacity: 0.85; }} }}
    </style>
  </defs>
  <rect width="1200" height="280" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="279" rx="11.5" fill="none" stroke="{t['border']}" />
  <rect x="0" y="28" width="4" height="224" rx="2" fill="{t['cyan']}" />

  <g transform="translate(56, 0)">
    <text x="0" y="58" class="sg-tag" fill="{t['cyan']}">CYBER INTELLIGENCE · SYNTHETIC IDENTITY DEFENSE</text>
    <text x="0" y="114" class="sg-h1" fill="{t['text']}">SynthGuard</text>
    <text x="0" y="150" class="sg-sub" fill="{t['emerald']}">AI can fake identities. SynthGuard proves real human history.</text>
    <text x="0" y="186" class="sg-p" fill="{t['muted']}">5-layer parallel verification: Document Forensics · OSINT · Graph Depth · Behavioral Biometrics · Consortium Ledger</text>
    <text x="0" y="232" class="sg-tag" fill="{t['muted']}">ORCHESTRATED MULTI-LAYER RISK ENGINE</text>
  </g>

  <!-- Identity Signal Verification Motif -->
  <g transform="translate(920, 44)" fill="none">
    <rect width="236" height="192" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="20" y="28" class="sg-tag" fill="{t['cyan']}">SIGNAL LAYERS</text>
    <line x1="20" y1="54" x2="216" y2="54" stroke="{t['cyan']}" stroke-opacity="0.4" stroke-width="2" />
    <circle cx="44" cy="54" r="5" fill="{t['cyan']}" class="pulse" />
    <text x="60" y="58" class="sg-p" fill="{t['text']}">L1 Forensics (0.25)</text>

    <line x1="20" y1="88" x2="216" y2="88" stroke="{t['emerald']}" stroke-opacity="0.4" stroke-width="2" />
    <circle cx="44" cy="88" r="5" fill="{t['emerald']}" class="pulse" />
    <text x="60" y="92" class="sg-p" fill="{t['text']}">L2/3 OSINT+Graph (0.50)</text>

    <line x1="20" y1="122" x2="216" y2="122" stroke="{t['amber']}" stroke-opacity="0.4" stroke-width="2" />
    <circle cx="44" cy="122" r="5" fill="{t['amber']}" class="pulse" />
    <text x="60" y="126" class="sg-p" fill="{t['text']}">L4 Behavioral (0.15)</text>

    <line x1="20" y1="156" x2="216" y2="156" stroke="{t['cyan']}" stroke-opacity="0.4" stroke-width="2" />
    <circle cx="44" cy="156" r="5" fill="{t['cyan']}" class="pulse" />
    <text x="60" y="160" class="sg-p" fill="{t['text']}">L5 Consortium (0.10)</text>
  </g>
</svg>
"""


def render_architecture(t: dict[str, str]) -> str:
    layers = [
        ("L1 · DOCUMENT FORENSICS", "layer1/", "OpenCV · scikit-image · ExifTool", "0.25", t["cyan"]),
        ("L2 &amp; L3 · OSINT &amp; GRAPH", "layer2and3/", "Tavily · Neo4j · Claude Analyzer", "0.50", t["emerald"]),
        ("L4 · BEHAVIORAL BIOMETRICS", "layer4/", "Scikit-learn · Adaptive Anomaly", "0.15", t["amber"]),
        ("L5 · CONSORTIUM LEDGER", "layer5/", "Solidity · Hardhat · Web3.py", "0.10", t["cyan"]),
    ]
    l_svg = []
    for i, (title, path, tech, wt, acc) in enumerate(layers):
        x = 24 + i * 292
        l_svg.append(
            f'<g transform="translate({x}, 184)">'
            f'<rect width="276" height="120" rx="8" fill="{t["surface"]}" stroke="{acc}" stroke-opacity="0.6" />'
            f'<text x="16" y="26" class="ar-t" fill="{acc}">{title}</text>'
            f'<text x="16" y="50" class="ar-h" fill="{t["text"]}">{path}</text>'
            f'<text x="16" y="72" class="ar-s" fill="{t["muted"]}">{tech}</text>'
            f'<text x="16" y="102" class="ar-t" fill="{acc}">WEIGHT: {wt}</text>'
            f'</g>'
            f'<line x1="600" y1="136" x2="{x+138}" y2="184" stroke="{acc}" stroke-opacity="0.65" stroke-width="1.6" />'
            f'<line x1="{x+138}" y1="304" x2="600" y2="348" stroke="{acc}" stroke-opacity="0.65" stroke-width="1.6" />'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 440" width="1200" height="440" role="img" aria-labelledby="sa-t sa-d">
  <title id="sa-t">SynthGuard System Architecture</title>
  <desc id="sa-d">Frontend React UI connected to Orchestrator, dispatching 4 parallel verification layers into Weighted Fusion.</desc>
  <defs><style>
    .ar-t {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; font-weight: 700; letter-spacing: 1px; }}
    .ar-h {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 14px; font-weight: 700; }}
    .ar-s {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 12px; }}
  </style></defs>
  <rect width="1200" height="440" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="439" rx="11.5" fill="none" stroke="{t['border']}" />

  <!-- Top: Frontend & Orchestrator -->
  <rect x="120" y="24" width="320" height="58" rx="8" fill="{t['surface']}" stroke="{t['border']}" />
  <text x="280" y="48" text-anchor="middle" class="ar-h" fill="{t['text']}">React + Vite Frontend (frontend/)</text>
  <text x="280" y="68" text-anchor="middle" class="ar-s" fill="{t['muted']}">IdentityForm · DocumentUpload · GraphVisualizer</text>

  <line x1="440" y1="53" x2="500" y2="53" stroke="{t['cyan']}" stroke-width="2" />

  <rect x="500" y="20" width="360" height="116" rx="8" fill="{t['panel']}" stroke="{t['cyan']}" stroke-opacity="0.7" />
  <text x="680" y="46" text-anchor="middle" class="ar-t" fill="{t['cyan']}">CENTRAL ORCHESTRATOR (orchestrator/)</text>
  <text x="680" y="72" text-anchor="middle" class="ar-h" fill="{t['text']}">app.py · layer_clients.py · scoring_engine.py</text>
  <text x="680" y="96" text-anchor="middle" class="ar-s" fill="{t['muted']}">Parallel layer dispatch &amp; weighted score aggregation</text>

  {chr(10).join(l_svg)}

  <!-- Bottom: Weighted Fusion & Verdict -->
  <rect x="300" y="348" width="600" height="68" rx="8" fill="{t['surface']}" stroke="{t['emerald']}" />
  <text x="600" y="376" text-anchor="middle" class="ar-h" fill="{t['emerald']}">Weighted Fusion &amp; Risk Verdict Engine</text>
  <text x="600" y="398" text-anchor="middle" class="ar-s" fill="{t['text']}">Verified (90–100)  ·  Manual Review (50–89)  ·  Reject (0–49)</text>
</svg>
"""


def render_workflow(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 160" width="1200" height="160" role="img" aria-labelledby="wf-t wf-d">
  <title id="wf-t">SynthGuard Verification Workflow</title>
  <desc id="wf-d">End-to-end verification flow from submission to risk verdict.</desc>
  <defs><style>
    .wf-t {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; font-weight: 700; letter-spacing: 1px; }}
    .wf-h {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 13.5px; font-weight: 700; }}
    .wf-s {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 11.5px; }}
  </style></defs>
  <rect width="1200" height="160" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
  <g transform="translate(24, 28)">
    <rect width="240" height="104" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="16" y="28" class="wf-t" fill="{t['cyan']}">1. SUBMISSION</text>
    <text x="16" y="54" class="wf-h" fill="{t['text']}">POST /verify</text>
    <text x="16" y="76" class="wf-s" fill="{t['muted']}">ID image + profile + events</text>
  </g>
  <line x1="264" y1="80" x2="316" y2="80" stroke="{t['cyan']}" stroke-width="2" />
  <g transform="translate(316, 28)">
    <rect width="260" height="104" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="16" y="28" class="wf-t" fill="{t['emerald']}">2. PARALLEL LAYERS</text>
    <text x="16" y="54" class="wf-h" fill="{t['text']}">L1 · L2/3 · L4 · L5</text>
    <text x="16" y="76" class="wf-s" fill="{t['muted']}">Independent 0–100 scores</text>
  </g>
  <line x1="576" y1="80" x2="628" y2="80" stroke="{t['emerald']}" stroke-width="2" />
  <g transform="translate(628, 28)">
    <rect width="240" height="104" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="16" y="28" class="wf-t" fill="{t['amber']}">3. WEIGHTED FUSION</text>
    <text x="16" y="54" class="wf-h" fill="{t['text']}">0.25 + 0.50 + 0.15 + 0.10</text>
    <text x="16" y="76" class="wf-s" fill="{t['muted']}">Aggregated trust score</text>
  </g>
  <line x1="868" y1="80" x2="920" y2="80" stroke="{t['amber']}" stroke-width="2" />
  <g transform="translate(920, 28)">
    <rect width="256" height="104" rx="8" fill="{t['bg']}" stroke="{t['emerald']}" />
    <text x="16" y="28" class="wf-t" fill="{t['emerald']}">4. RISK VERDICT</text>
    <text x="16" y="54" class="wf-h" fill="{t['text']}">Verified / Review / Reject</text>
    <text x="16" y="76" class="wf-s" fill="{t['muted']}">90–100  |  50–89  |  0–49</text>
  </g>
</svg>
"""


def main() -> None:
    for sub in ("banners", "architecture", "workflows"):
        (OUT_DIR / sub).mkdir(parents=True, exist_ok=True)
    for theme_name, t in THEMES.items():
        (OUT_DIR / "banners" / f"hero-{theme_name}.svg").write_text(render_hero(t), encoding="utf-8")
        (OUT_DIR / "architecture" / f"system-architecture-{theme_name}.svg").write_text(render_architecture(t), encoding="utf-8")
        (OUT_DIR / "workflows" / f"verification-workflow-{theme_name}.svg").write_text(render_workflow(t), encoding="utf-8")
    print("Generated 6 SynthGuard Cyber Intelligence SVGs.")


if __name__ == "__main__":
    main()
