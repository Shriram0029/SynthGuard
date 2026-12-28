"""
SynthGuard Layer 4 — Behavioral Intelligence & Continuous Authentication SVG Generator.

Generates deterministic, theme-aware (dark & light) SVGs under layer4/assets/readme/.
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
        "teal": "#14B8A6",
        "violet": "#A78BFA",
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
        "teal": "#0D9488",
        "violet": "#7C3AED",
        "amber": "#D97706",
        "red": "#DC2626",
        "border": "#CBD5E1",
    },
}


def render_hero(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-labelledby="l4-t l4-d">
  <title id="l4-t">SynthGuard Layer 04 — Behavioral Intelligence &amp; Continuous Authentication</title>
  <desc id="l4-d">80-feature behavioral biometrics, keystroke/mouse dynamics, and dual-model continuous authentication.</desc>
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
    <text x="0" y="62" class="tag" fill="{t['cyan']}">SYNTHGUARD · LAYER 04</text>
    <text x="0" y="116" class="h1" fill="{t['text']}">Behavioral Intelligence</text>
    <text x="0" y="154" class="sub" fill="{t['teal']}">80-Feature Biometrics &amp; Continuous Authentication</text>
    <text x="0" y="192" class="p" fill="{t['muted']}">Keystroke Dynamics (22) · Mouse (20) · Session (15) · System (13) · Composite (10)</text>
    <text x="0" y="258" class="tag" fill="{t['violet']}">BASELINE + ADAPTIVE ML · FERNET ENCRYPTED SQLITE</text>
  </g>

  <!-- Keystroke Waveform & Mouse Trajectory Telemetry -->
  <g transform="translate(848, 32)">
    <rect width="312" height="256" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="16" y="24" class="hud" fill="{t['cyan']}">BEHAVIORAL TELEMETRY</text>
    <polyline points="20,92 48,92 60,58 72,112 84,92 116,92 128,64 140,108 152,92 196,92 208,70 220,104 232,92 290,92"
              fill="none" stroke="{t['cyan']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
    <circle cx="60" cy="58" r="3.5" fill="{t['teal']}">
      <animate attributeName="opacity" values="0.3;1;0.3" dur="2.5s" repeatCount="indefinite" />
    </circle>
    <path d="M 28 196 Q 96 142 156 184 T 284 156" fill="none" stroke="{t['violet']}" stroke-width="2" stroke-dasharray="5 4" />
    <circle cx="156" cy="184" r="4" fill="{t['violet']}" />
    <text x="16" y="238" class="hud" fill="{t['muted']}">INTERVAL: 60s · WINDOW: 30m</text>
  </g>
</svg>
"""


def render_feature_ecosystem(t: dict[str, str]) -> str:
    groups = [
        ("KEYSTROKE", "22", "Hold, flight, WPM, rhythm", t["cyan"]),
        ("MOUSE", "20", "Speed, jerk, curvature, clicks", t["teal"]),
        ("SESSION", "15", "Temporal, focus, breaks", t["violet"]),
        ("SYSTEM", "13", "CPU, RAM, processes, I/O", t["cyan"]),
        ("COMPOSITE", "10", "Coordination, entropy, drift", t["amber"]),
    ]
    cards = []
    for i, (name, cnt, desc, acc) in enumerate(groups):
        x = 20 + i * 234
        cards.append(
            f'<g transform="translate({x}, 24)">'
            f'<rect width="220" height="152" rx="8" fill="{t["surface"]}" stroke="{t["border"]}" />'
            f'<rect x="0" y="16" width="3.5" height="120" rx="1.75" fill="{acc}" />'
            f'<text x="16" y="34" class="ft" fill="{acc}">{name}</text>'
            f'<text x="16" y="74" class="fv" fill="{t["text"]}">{cnt}</text>'
            f'<text x="16" y="96" class="fs" fill="{t["muted"]}">features</text>'
            f'<text x="16" y="128" class="fs" fill="{t["text"]}">{desc}</text>'
            f'</g>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 200" width="1200" height="200" role="img" aria-labelledby="l4f-t l4f-d">
  <title id="l4f-t">80 Behavioral Features Across 5 Domains</title>
  <desc id="l4f-d">Keystroke (22), Mouse (20), Session (15), System (13), and Composite (10) features.</desc>
  <defs><style>
    .ft {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 1px; }}
    .fv {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 32px; font-weight: 800; }}
    .fs {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 12px; }}
  </style></defs>
  <rect width="1200" height="200" rx="10" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="199" rx="9.5" fill="none" stroke="{t['border']}" />
  {chr(10).join(cards)}
</svg>
"""


def render_dual_model(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 220" width="1200" height="220" role="img" aria-labelledby="l4m-t l4m-d">
  <title id="l4m-t">Dual-Model Continuous Authentication &amp; Fusion Weights</title>
  <desc id="l4m-d">Baseline (50%), Adaptive (25%), Statistical (15%), and Rule-Based (10%) fusion weights.</desc>
  <defs><style>
    .mt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11.5px; font-weight: 700; }}
    .mh {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 15px; font-weight: 700; }}
  </style></defs>
  <rect width="1200" height="220" rx="10" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="219" rx="9.5" fill="none" stroke="{t['border']}" />
  <text x="28" y="34" class="mt" fill="{t['muted']}">FUSION WEIGHTS (config/settings.json)</text>
  <rect x="28" y="52" width="570" height="32" rx="4" fill="{t['cyan']}" />
  <text x="313" y="73" text-anchor="middle" class="mh" fill="#FFFFFF">Baseline Model (50%)</text>
  <rect x="602" y="52" width="285" height="32" rx="4" fill="{t['teal']}" />
  <text x="744" y="73" text-anchor="middle" class="mh" fill="#FFFFFF">Adaptive (25%)</text>
  <rect x="891" y="52" width="171" height="32" rx="4" fill="{t['violet']}" />
  <text x="976" y="73" text-anchor="middle" class="mh" fill="#FFFFFF">Stat (15%)</text>
  <rect x="1066" y="52" width="106" height="32" rx="4" fill="{t['amber']}" />
  <text x="1119" y="73" text-anchor="middle" class="mh" fill="#FFFFFF">10%</text>
  <text x="28" y="124" class="mt" fill="{t['text']}">ALERT THRESHOLDS: Critical &lt; 0.2 (60s) · High &lt; 0.3 (120s) · Medium &lt; 0.5 (300s) · Low &lt; 0.7 (600s)</text>
  <text x="28" y="156" class="mt" fill="{t['teal']}">BASELINE RETRAIN: 7 days (min 100 samples) · ADAPTIVE WINDOW: 30 min (min 10 samples)</text>
</svg>
"""


def main() -> None:
    for sub in ("banners", "features", "architecture"):
        (OUT_DIR / sub).mkdir(parents=True, exist_ok=True)
    for theme_name, t in THEMES.items():
        (OUT_DIR / "banners" / f"hero-{theme_name}.svg").write_text(render_hero(t), encoding="utf-8")
        (OUT_DIR / "features" / f"feature-ecosystem-{theme_name}.svg").write_text(render_feature_ecosystem(t), encoding="utf-8")
        (OUT_DIR / "architecture" / f"dual-model-{theme_name}.svg").write_text(render_dual_model(t), encoding="utf-8")
    print("Generated 6 Layer 4 Behavioral Intelligence SVGs.")


if __name__ == "__main__":
    main()
