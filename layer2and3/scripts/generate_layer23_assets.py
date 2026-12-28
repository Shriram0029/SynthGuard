"""
SynthGuard Layer 2 & 3 — Identity Intelligence & Graph Forensics SVG Generator (Stdlib Only).

Generates deterministic, theme-aware (dark & light) SVGs under layer2and3/assets/readme/.
"""

from __future__ import annotations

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
        "violet": "#A78BFA",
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
        "violet": "#7C3AED",
        "emerald": "#059669",
        "amber": "#D97706",
        "red": "#DC2626",
        "border": "#CBD5E1",
    },
}


def render_hero(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-labelledby="l23-t l23-d">
  <title id="l23-t">SynthGuard Layer 2 &amp; 3 — Identity Intelligence &amp; Graph Forensics</title>
  <desc id="l23-d">OSINT discovery, multi-source API enrichment, NetworkX identity graph mapping, and weighted scoring.</desc>
  <defs><style>
    .tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12.5px; font-weight: 700; letter-spacing: 2px; }}
    .h1 {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 40px; font-weight: 800; letter-spacing: -0.6px; }}
    .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 18px; font-weight: 500; }}
    .p {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 14px; }}
    .hud {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10px; font-weight: 700; }}
  </style></defs>
  <rect width="1200" height="320" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="319" rx="11.5" fill="none" stroke="{t['border']}" />
  <rect x="0" y="28" width="5" height="264" rx="2.5" fill="{t['cyan']}" />

  <g transform="translate(56, 0)">
    <text x="0" y="62" class="tag" fill="{t['cyan']}">SYNTHGUARD · LAYER 02 &amp; 03</text>
    <text x="0" y="116" class="h1" fill="{t['text']}">Identity Intelligence &amp; Graph Forensics</text>
    <text x="0" y="154" class="sub" fill="{t['emerald']}">OSINT Discovery · API Enrichment · NetworkX Relationship Depth</text>
    <text x="0" y="192" class="p" fill="{t['muted']}">50+ Google Dork Patterns · 12 Weighted Signals · Red-Flag Rules · AI Verdict</text>
    <text x="0" y="258" class="tag" fill="{t['violet']}">FASTAPI (PORT 8000) · NETWORKX · REACT + VIS-NETWORK</text>
  </g>

  <!-- Identity Graph Motif -->
  <g transform="translate(860, 32)">
    <rect width="300" height="256" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="16" y="24" class="hud" fill="{t['cyan']}">IDENTITY GRAPH TOPOLOGY</text>
    <line x1="150" y1="132" x2="72" y2="76" stroke="{t['cyan']}" stroke-opacity="0.6" stroke-width="1.6" />
    <line x1="150" y1="132" x2="232" y2="76" stroke="{t['emerald']}" stroke-opacity="0.6" stroke-width="1.6" />
    <line x1="150" y1="132" x2="72" y2="196" stroke="{t['violet']}" stroke-opacity="0.6" stroke-width="1.6" />
    <line x1="150" y1="132" x2="232" y2="196" stroke="{t['amber']}" stroke-opacity="0.6" stroke-width="1.6" />

    <circle cx="72" cy="76" r="16" fill="{t['panel']}" stroke="{t['cyan']}" stroke-width="1.6" />
    <text x="72" y="80" text-anchor="middle" class="hud" fill="{t['text']}">EMAIL</text>
    <circle cx="232" cy="76" r="16" fill="{t['panel']}" stroke="{t['emerald']}" stroke-width="1.6" />
    <text x="232" y="80" text-anchor="middle" class="hud" fill="{t['text']}">PHONE</text>
    <circle cx="72" cy="196" r="16" fill="{t['panel']}" stroke="{t['violet']}" stroke-width="1.6" />
    <text x="72" y="200" text-anchor="middle" class="hud" fill="{t['text']}">OSINT</text>
    <circle cx="232" cy="196" r="16" fill="{t['panel']}" stroke="{t['amber']}" stroke-width="1.6" />
    <text x="232" y="200" text-anchor="middle" class="hud" fill="{t['text']}">ID</text>

    <circle cx="150" cy="132" r="24" fill="{t['panel']}" stroke="{t['emerald']}" stroke-width="2">
      <animate attributeName="r" values="22;25;22" dur="3.2s" repeatCount="indefinite" />
    </circle>
    <text x="150" y="136" text-anchor="middle" class="hud" fill="{t['emerald']}">PERSON</text>
  </g>
</svg>
"""


def render_architecture(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 360" width="1200" height="360" role="img" aria-labelledby="l23a-t l23a-d">
  <title id="l23a-t">Layer 2 &amp; 3 Unified Architecture</title>
  <desc id="l23a-d">React + vis-network frontend communicating with FastAPI backend engines.</desc>
  <defs><style>
    .ah {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 16px; font-weight: 700; }}
    .at {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; }}
    .as {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 12.5px; }}
  </style></defs>
  <rect width="1200" height="360" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="359" rx="11.5" fill="none" stroke="{t['border']}" />

  <rect x="28" y="28" width="1144" height="72" rx="8" fill="{t['surface']}" stroke="{t['border']}" />
  <text x="50" y="56" class="at" fill="{t['cyan']}">FRONTEND (React 18 + vis-network 9.1.9 + axios)</text>
  <text x="50" y="80" class="as" fill="{t['text']}">IdentityForm.jsx  ·  ScoreDisplay.jsx  ·  GraphVisualizer.jsx  ·  RedFlagsPanel.jsx</text>

  <line x1="600" y1="100" x2="600" y2="132" stroke="{t['cyan']}" stroke-width="2" />

  <rect x="28" y="132" width="1144" height="200" rx="8" fill="{t['panel']}" stroke="{t['cyan']}" stroke-opacity="0.55" />
  <text x="50" y="160" class="at" fill="{t['cyan']}">FASTAPI BACKEND — layer2and3/backend/app.py (PORT 8000)</text>

  <g transform="translate(48, 178)">
    <rect width="210" height="130" rx="6" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="14" y="28" class="ah" fill="{t['text']}">osint_engine.py</text>
    <text x="14" y="54" class="as" fill="{t['muted']}">GoogleDorkGenerator</text>
    <text x="14" y="76" class="as" fill="{t['muted']}">OSINTResultAnalyzer</text>
  </g>
  <g transform="translate(274, 178)">
    <rect width="210" height="130" rx="6" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="14" y="28" class="ah" fill="{t['text']}">api_integrations.py</text>
    <text x="14" y="54" class="as" fill="{t['muted']}">Tavily / SerpAPI</text>
    <text x="14" y="76" class="as" fill="{t['muted']}">HIBP · Numverify · IndiaPost</text>
  </g>
  <g transform="translate(500, 178)">
    <rect width="210" height="130" rx="6" fill="{t['surface']}" stroke="{t['emerald']}" stroke-opacity="0.6" />
    <text x="14" y="28" class="ah" fill="{t['emerald']}">graph_engine.py</text>
    <text x="14" y="54" class="as" fill="{t['muted']}">IdentityGraphBuilder</text>
    <text x="14" y="76" class="as" fill="{t['muted']}">NetworkX Graph &amp; Age</text>
  </g>
  <g transform="translate(726, 178)">
    <rect width="210" height="130" rx="6" fill="{t['surface']}" stroke="{t['amber']}" stroke-opacity="0.6" />
    <text x="14" y="28" class="ah" fill="{t['amber']}">red_flags.py</text>
    <text x="14" y="54" class="as" fill="{t['muted']}">Disposable Email Check</text>
    <text x="14" y="76" class="as" fill="{t['muted']}">Severity Classification</text>
  </g>
  <g transform="translate(952, 178)">
    <rect width="200" height="130" rx="6" fill="{t['surface']}" stroke="{t['violet']}" stroke-opacity="0.6" />
    <text x="14" y="28" class="ah" fill="{t['violet']}">scoring_engine.py</text>
    <text x="14" y="54" class="as" fill="{t['muted']}">12 Weighted Signals</text>
    <text x="14" y="76" class="as" fill="{t['muted']}">+ claude_analyzer.py</text>
  </g>
</svg>
"""


def render_scoring(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 180" width="1200" height="180" role="img" aria-labelledby="l23s-t l23s-d">
  <title id="l23s-t">Unified Scoring Weights (ScoringWeights)</title>
  <desc id="l23s-d">60% OSINT signals, 20% Graph signals, and 20% AI Verdict adjustment.</desc>
  <defs><style>
    .st {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; font-weight: 700; }}
    .sh {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 15px; font-weight: 700; }}
  </style></defs>
  <rect width="1200" height="180" rx="10" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="179" rx="9.5" fill="none" stroke="{t['border']}" />
  <text x="28" y="34" class="st" fill="{t['muted']}">UNIFIED SCORING ENGINE WEIGHTS (scoring_engine.py)</text>
  <rect x="28" y="52" width="684" height="32" rx="4" fill="{t['cyan']}" />
  <text x="370" y="73" text-anchor="middle" class="sh" fill="#FFFFFF">OSINT Signals (60%)</text>
  <rect x="716" y="52" width="228" height="32" rx="4" fill="{t['emerald']}" />
  <text x="830" y="73" text-anchor="middle" class="sh" fill="#FFFFFF">Graph (20%)</text>
  <rect x="948" y="52" width="224" height="32" rx="4" fill="{t['violet']}" />
  <text x="1060" y="73" text-anchor="middle" class="sh" fill="#FFFFFF">AI Verdict (20%)</text>
  <text x="28" y="122" class="st" fill="{t['text']}">OSINT (60%): Format 12% · Temporal 12% · Cross-Ref 8% · Presence 8% · Domain 6% · Behavioral 6% · Breach 4% · Geo 4%</text>
  <text x="28" y="148" class="st" fill="{t['emerald']}">GRAPH (20%): Connection Count 8% · Temporal Depth 8% · Diversity 4%</text>
</svg>
"""


def main() -> None:
    for sub in ("banners", "architecture", "scoring"):
        (OUT_DIR / sub).mkdir(parents=True, exist_ok=True)
    for theme_name, t in THEMES.items():
        (OUT_DIR / "banners" / f"hero-{theme_name}.svg").write_text(render_hero(t), encoding="utf-8")
        (OUT_DIR / "architecture" / f"layer23-architecture-{theme_name}.svg").write_text(render_architecture(t), encoding="utf-8")
        (OUT_DIR / "scoring" / f"unified-scoring-{theme_name}.svg").write_text(render_scoring(t), encoding="utf-8")
    print("Generated 6 Layer 2 & 3 SVGs.")


if __name__ == "__main__":
    main()
