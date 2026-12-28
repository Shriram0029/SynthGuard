"""
SynthGuard Layer 4 / auth_system — Behavioral Authentication Control Center SVG Generator.

Generates deterministic, theme-aware (dark & light) SVGs under layer4/auth_system/assets/readme/.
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
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-labelledby="au-t au-d">
  <title id="au-t">SynthGuard — Continuous Behavioral Authentication Engine</title>
  <desc id="au-d">Dual-model behavioral authentication control center with Isolation Forest baseline and rolling adaptive statistics.</desc>
  <defs><style>
    .tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12.5px; font-weight: 700; letter-spacing: 2px; }}
    .h1 {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 38px; font-weight: 800; letter-spacing: -0.6px; }}
    .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 18px; font-weight: 500; }}
    .p {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 14px; }}
    .hud {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10px; font-weight: 700; }}
  </style></defs>
  <rect width="1200" height="320" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="319" rx="11.5" fill="none" stroke="{t['border']}" />
  <rect x="0" y="28" width="5" height="264" rx="2.5" fill="{t['violet']}" />

  <g transform="translate(56, 0)">
    <text x="0" y="62" class="tag" fill="{t['cyan']}">SYNTHGUARD · AUTHENTICATION INTELLIGENCE</text>
    <text x="0" y="116" class="h1" fill="{t['text']}">Continuous Authentication Engine</text>
    <text x="0" y="154" class="sub" fill="{t['violet']}">Baseline Isolation Forest + Rolling Adaptive Statistics</text>
    <text x="0" y="192" class="p" fill="{t['muted']}">60s Monitoring Loop · Multi-Signal Confidence Fusion · Rate-Limited Desktop Alerts</text>
    <text x="0" y="258" class="tag" fill="{t['teal']}">SCIKIT-LEARN · STANDARDSCALER · PLYER · SQLITE</text>
  </g>

  <!-- Radial Authentication Decision Core -->
  <g transform="translate(1010, 160)">
    <circle r="108" fill="{t['surface']}" stroke="{t['border']}" />
    <circle r="86" fill="none" stroke="{t['teal']}" stroke-opacity="0.55" stroke-width="2" stroke-dasharray="10 6">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="30s" repeatCount="indefinite" />
    </circle>
    <circle r="62" fill="none" stroke="{t['violet']}" stroke-opacity="0.7" stroke-width="2" stroke-dasharray="6 4">
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="20s" repeatCount="indefinite" />
    </circle>
    <circle r="34" fill="{t['panel']}" stroke="{t['cyan']}" stroke-width="2" />
    <text x="0" y="-4" text-anchor="middle" class="hud" fill="{t['cyan']}">AUTH</text>
    <text x="0" y="12" text-anchor="middle" class="hud" fill="{t['text']}">CORE</text>
  </g>
</svg>
"""


def render_pipeline(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 180" width="1200" height="180" role="img" aria-labelledby="ap-t ap-d">
  <title id="ap-t">Continuous Authentication Pipeline</title>
  <desc id="ap-d">master_features -> Baseline + Adaptive + Stat + Rule -> Fusion -> Severity -> AlertManager.</desc>
  <defs><style>
    .wt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; }}
    .wh {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 15px; font-weight: 700; }}
    .ws {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 12.5px; }}
  </style></defs>
  <rect width="1200" height="180" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
  <g transform="translate(24, 28)">
    <rect width="248" height="124" rx="8" fill="{t['bg']}" stroke="{t['border']}" />
    <text x="16" y="30" class="wt" fill="{t['cyan']}">1. FEATURE INTAKE</text>
    <text x="16" y="62" class="wh" fill="{t['text']}">master_features</text>
    <text x="16" y="90" class="ws" fill="{t['muted']}">Latest SQLite row (60s)</text>
  </g>
  <line x1="272" y1="90" x2="316" y2="90" stroke="{t['cyan']}" stroke-width="2" />
  <g transform="translate(316, 28)">
    <rect width="260" height="124" rx="8" fill="{t['bg']}" stroke="{t['teal']}" stroke-opacity="0.6" />
    <text x="16" y="30" class="wt" fill="{t['teal']}">2. 4-SIGNAL SCORING</text>
    <text x="16" y="62" class="wh" fill="{t['text']}">Base · Adapt · Stat · Rule</text>
    <text x="16" y="90" class="ws" fill="{t['muted']}">AnomalyDetector.detect()</text>
  </g>
  <line x1="576" y1="90" x2="620" y2="90" stroke="{t['teal']}" stroke-width="2" />
  <g transform="translate(620, 28)">
    <rect width="260" height="124" rx="8" fill="{t['bg']}" stroke="{t['violet']}" stroke-opacity="0.6" />
    <text x="16" y="30" class="wt" fill="{t['violet']}">3. CONFIDENCE FUSION</text>
    <text x="16" y="62" class="wh" fill="{t['text']}">_fuse_scores()</text>
    <text x="16" y="90" class="ws" fill="{t['muted']}">Severity: none..critical</text>
  </g>
  <line x1="880" y1="90" x2="924" y2="90" stroke="{t['violet']}" stroke-width="2" />
  <g transform="translate(924, 28)">
    <rect width="252" height="124" rx="8" fill="{t['bg']}" stroke="{t['amber']}" />
    <text x="16" y="30" class="wt" fill="{t['amber']}">4. ALERT MANAGER</text>
    <text x="16" y="62" class="wh" fill="{t['text']}">plyer + alerts.log</text>
    <text x="16" y="90" class="ws" fill="{t['muted']}">Rate-limited notifications</text>
  </g>
</svg>
"""


def render_severity(t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 180" width="1200" height="180" role="img" aria-labelledby="sv-t sv-d">
  <title id="sv-t">Alert Severity Escalation &amp; Rate Limits</title>
  <desc id="sv-d">Confidence thresholds and notification rate limits from anomaly_detector.py and alert_manager.py.</desc>
  <defs><style>
    .st {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; font-weight: 700; }}
    .sh {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 14px; font-weight: 700; }}
  </style></defs>
  <rect width="1200" height="180" rx="10" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="179" rx="9.5" fill="none" stroke="{t['border']}" />
  <text x="28" y="34" class="st" fill="{t['muted']}">SEVERITY THRESHOLDS &amp; NOTIFICATION RATE LIMITS</text>
  <rect x="28" y="54" width="224" height="40" rx="4" fill="{t['red']}" fill-opacity="0.88" />
  <text x="140" y="79" text-anchor="middle" class="sh" fill="#FFFFFF">CRITICAL &lt;0.2 (60s)</text>
  <rect x="256" y="54" width="224" height="40" rx="4" fill="{t['amber']}" />
  <text x="368" y="79" text-anchor="middle" class="sh" fill="#FFFFFF">HIGH &lt;0.3 (120s)</text>
  <rect x="484" y="54" width="224" height="40" rx="4" fill="{t['violet']}" />
  <text x="596" y="79" text-anchor="middle" class="sh" fill="#FFFFFF">MEDIUM &lt;0.5 (300s)</text>
  <rect x="712" y="54" width="224" height="40" rx="4" fill="{t['cyan']}" />
  <text x="824" y="79" text-anchor="middle" class="sh" fill="#FFFFFF">LOW &lt;0.7 (600s)</text>
  <rect x="940" y="54" width="232" height="40" rx="4" fill="{t['teal']}" />
  <text x="1056" y="79" text-anchor="middle" class="sh" fill="#FFFFFF">NORMAL ≥0.7 (None)</text>
  <text x="28" y="132" class="st" fill="{t['muted']}">All alerts are logged to logs/alerts.log; desktop notifications require plyer.</text>
</svg>
"""


def main() -> None:
    for sub in ("banners", "architecture", "scoring"):
        (OUT_DIR / sub).mkdir(parents=True, exist_ok=True)
    for theme_name, t in THEMES.items():
        (OUT_DIR / "banners" / f"hero-{theme_name}.svg").write_text(render_hero(t), encoding="utf-8")
        (OUT_DIR / "architecture" / f"auth-pipeline-{theme_name}.svg").write_text(render_pipeline(t), encoding="utf-8")
        (OUT_DIR / "scoring" / f"severity-escalation-{theme_name}.svg").write_text(render_severity(t), encoding="utf-8")
    print("Generated 6 Layer 4 auth_system SVGs.")


if __name__ == "__main__":
    main()
