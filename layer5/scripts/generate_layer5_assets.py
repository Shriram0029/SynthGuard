#!/usr/bin/env python3
"""
Deterministic SVG asset generator for SynthGuard Layer 05: Blockchain Consortium Intelligence.
Generates dark and light theme-aware SVGs under layer5/assets/readme/.
"""

from pathlib import Path
import xml.etree.ElementTree as ET

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "readme"

THEMES = {
    "dark": {
        "bg": "#0B111E",
        "bg2": "#111A2E",
        "card": "#131F38",
        "card_alt": "#162442",
        "border": "#233554",
        "text": "#E6EDF3",
        "muted": "#8B9BB4",
        "cyan": "#38BDF8",
        "violet": "#A78BFA",
        "emerald": "#34D399",
        "amber": "#FBBF24",
        "rose": "#FB7185",
        "grid": "#182640",
    },
    "light": {
        "bg": "#F8FAFC",
        "bg2": "#EFF6FF",
        "card": "#FFFFFF",
        "card_alt": "#F1F5F9",
        "border": "#CBD5E1",
        "text": "#0F172A",
        "muted": "#475569",
        "cyan": "#0284C7",
        "violet": "#7C3AED",
        "emerald": "#059669",
        "amber": "#D97706",
        "rose": "#E11D48",
        "grid": "#E2E8F0",
    },
}


def svg_header(width: int, height: int, t: dict, title: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{title}">
  <title>{title}</title>
  <defs>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t['grid']}" stroke-width="0.8"/>
    </pattern>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['violet']}"/>
    </linearGradient>
    <marker id="arrowCyan" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['cyan']}"/>
    </marker>
    <marker id="arrowViolet" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['violet']}"/>
    </marker>
    <marker id="arrowEmerald" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['emerald']}"/>
    </marker>
  </defs>
  <rect width="{width}" height="{height}" rx="14" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.5"/>
  <rect width="{width}" height="{height}" rx="14" fill="url(#grid)" opacity="0.65"/>
'''


def build_hero(t: dict) -> str:
    s = svg_header(1200, 320, t, "SynthGuard Layer 05 — Blockchain Consortium Intelligence")
    s += f'''
  <!-- Left Content -->
  <rect x="44" y="42" width="230" height="28" rx="14" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="1"/>
  <circle cx="62" cy="56" r="4.5" fill="{t['emerald']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="76" y="60" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" font-weight="700" fill="{t['cyan']}">LAYER 05 · POLYGON AMOY</text>

  <text x="44" y="114" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="38" font-weight="800" fill="{t['text']}">Blockchain Consortium</text>
  <text x="44" y="158" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="38" font-weight="800" fill="url(#accentGrad)">Intelligence</text>

  <text x="44" y="198" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="15.5" fill="{t['muted']}">Decentralized, privacy-preserving identity ledger for cross-platform</text>
  <text x="44" y="220" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="15.5" fill="{t['muted']}">synthetic fraud prevention, trust scoring, and immutable auditability.</text>

  <!-- Bottom Pills -->
  <rect x="44" y="248" width="168" height="32" rx="8" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="58" y="268" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">Solidity ^0.8.20</text>

  <rect x="224" y="248" width="142" height="32" rx="8" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="238" y="268" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">SHA-256 bytes32</text>

  <rect x="378" y="248" width="146" height="32" rx="8" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="392" y="268" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">Chain ID: 80002</text>

  <!-- Right Consortium Mesh -->
  <g transform="translate(720, 32)">
    <rect x="0" y="0" width="436" height="256" rx="12" fill="{t['bg2']}" stroke="{t['border']}" stroke-width="1.2"/>
    <text x="20" y="28" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['muted']}">CONSORTIUM LEDGER TOPOLOGY</text>

    <!-- Edges -->
    <line x1="95" y1="95" x2="218" y2="132" stroke="{t['cyan']}" stroke-width="1.8" opacity="0.6"/>
    <line x1="340" y1="95" x2="218" y2="132" stroke="{t['violet']}" stroke-width="1.8" opacity="0.6"/>
    <line x1="95" y1="190" x2="218" y2="132" stroke="{t['emerald']}" stroke-width="1.8" opacity="0.6"/>
    <line x1="340" y1="190" x2="218" y2="132" stroke="{t['cyan']}" stroke-width="1.8" opacity="0.6"/>
    <line x1="95" y1="95" x2="340" y2="95" stroke="{t['border']}" stroke-width="1.2" stroke-dasharray="4 4"/>
    <line x1="95" y1="190" x2="340" y2="190" stroke="{t['border']}" stroke-width="1.2" stroke-dasharray="4 4"/>

    <!-- Animated Signal Packet -->
    <circle r="4" fill="{t['cyan']}">
      <animateMotion dur="3.2s" repeatCount="indefinite" path="M 95 95 L 218 132 L 340 190"/>
    </circle>
    <circle r="4" fill="{t['violet']}">
      <animateMotion dur="3.6s" repeatCount="indefinite" path="M 340 95 L 218 132 L 95 190"/>
    </circle>

    <!-- Center Contract Node -->
    <circle cx="218" cy="132" r="34" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="2"/>
    <text x="218" y="128" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['text']}">Consortium</text>
    <text x="218" y="144" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10" fill="{t['cyan']}">Contract</text>

    <!-- Verifier Nodes -->
    <rect x="40" y="72" width="110" height="42" rx="8" fill="{t['card']}" stroke="{t['border']}"/>
    <text x="95" y="90" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['text']}">Verifier A</text>
    <text x="95" y="105" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10" fill="{t['emerald']}">Authorized</text>

    <rect x="285" y="72" width="110" height="42" rx="8" fill="{t['card']}" stroke="{t['border']}"/>
    <text x="340" y="90" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['text']}">Verifier B</text>
    <text x="340" y="105" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10" fill="{t['emerald']}">Authorized</text>

    <rect x="40" y="168" width="110" height="42" rx="8" fill="{t['card']}" stroke="{t['border']}"/>
    <text x="95" y="186" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['text']}">Layers 1–4</text>
    <text x="95" y="201" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10" fill="{t['cyan']}">Trust Score</text>

    <rect x="285" y="168" width="110" height="42" rx="8" fill="{t['card']}" stroke="{t['border']}"/>
    <text x="340" y="186" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['text']}">Amoy RPC</text>
    <text x="340" y="201" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10" fill="{t['violet']}">0xC8b2...db81</text>
  </g>
</svg>'''
    return s


def build_architecture(t: dict) -> str:
    s = svg_header(1200, 340, t, "Layer 5 Consortium System Architecture")
    s += f'''
  <text x="40" y="42" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['cyan']}">01 // END-TO-END CONSORTIUM ARCHITECTURE</text>
  <text x="40" y="66" font-family="system-ui, sans-serif" font-size="14" fill="{t['muted']}">Off-chain PII normalization &amp; SHA-256 hashing → Web3 JSON-RPC → On-chain SynthGuardConsortium.sol</text>

  <!-- Stage 1 -->
  <rect x="40" y="96" width="230" height="196" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.5"/>
  <text x="60" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['cyan']}">INPUT LAYER</text>
  <text x="60" y="152" font-family="system-ui, sans-serif" font-size="17" font-weight="700" fill="{t['text']}">Identity Payload</text>
  <text x="60" y="182" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• SSN / Aadhaar</text>
  <text x="60" y="204" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• Full Name</text>
  <text x="60" y="226" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• Date of Birth</text>
  <text x="60" y="256" font-family="ui-monospace, monospace" font-size="11.5" fill="{t['emerald']}">+ Layers 1–4 Trust Score</text>

  <line x1="270" y1="194" x2="324" y2="194" stroke="{t['cyan']}" stroke-width="2" marker-end="url(#arrowCyan)"/>

  <!-- Stage 2 -->
  <rect x="330" y="96" width="260" height="196" rx="12" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="1.5"/>
  <text x="350" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['cyan']}">PYTHON WEB3 SERVICE</text>
  <text x="350" y="152" font-family="system-ui, sans-serif" font-size="17" font-weight="700" fill="{t['text']}">blockchain_service.py</text>
  <text x="350" y="182" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• hash_identity() → SHA-256</text>
  <text x="350" y="204" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• check_identity() [0 gas]</text>
  <text x="350" y="226" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• store_verified_identity()</text>
  <text x="350" y="248" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• flag_fraudulent_identity()</text>
  <text x="350" y="274" font-family="ui-monospace, monospace" font-size="11" fill="{t['amber']}">BASELINE_TRUST_SCORE = 76</text>

  <line x1="590" y1="194" x2="644" y2="194" stroke="{t['violet']}" stroke-width="2" marker-end="url(#arrowViolet)"/>

  <!-- Stage 3 -->
  <rect x="650" y="96" width="210" height="196" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.5"/>
  <text x="670" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['violet']}">RPC TRANSPORT</text>
  <text x="670" y="152" font-family="system-ui, sans-serif" font-size="17" font-weight="700" fill="{t['text']}">Polygon Amoy</text>
  <text x="670" y="182" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• Alchemy HTTP RPC</text>
  <text x="670" y="204" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• Chain ID: 80002</text>
  <text x="670" y="226" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• Gas Limit: 200,000</text>
  <text x="670" y="256" font-family="ui-monospace, monospace" font-size="11" fill="{t['violet']}">Signed via PRIVATE_KEY</text>

  <line x1="860" y1="194" x2="914" y2="194" stroke="{t['emerald']}" stroke-width="2" marker-end="url(#arrowEmerald)"/>

  <!-- Stage 4 -->
  <rect x="920" y="96" width="240" height="196" rx="12" fill="{t['card']}" stroke="{t['emerald']}" stroke-width="1.5"/>
  <text x="940" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['emerald']}">SMART CONTRACT</text>
  <text x="940" y="152" font-family="system-ui, sans-serif" font-size="17" font-weight="700" fill="{t['text']}">SynthGuardConsortium</text>
  <text x="940" y="182" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• identities[bytes32]</text>
  <text x="940" y="204" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• trustScore (uint8)</text>
  <text x="940" y="226" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• isFlagged + flagReason</text>
  <text x="940" y="248" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">• verificationCount</text>
  <text x="940" y="274" font-family="ui-monospace, monospace" font-size="11" fill="{t['emerald']}">Immutable Event Logs</text>
</svg>'''
    return s


def build_fingerprint(t: dict) -> str:
    s = svg_header(1200, 270, t, "Cryptographic Identity Fingerprinting Pipeline")
    s += f'''
  <text x="40" y="42" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['cyan']}">02 // PRIVACY-PRESERVING CRYPTOGRAPHIC FINGERPRINTING</text>
  <text x="40" y="66" font-family="system-ui, sans-serif" font-size="14" fill="{t['muted']}">Raw PII never leaves the Python backend. Only a deterministic 32-byte SHA-256 digest is stored on-chain.</text>

  <rect x="40" y="96" width="250" height="130" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="58" y="124" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['amber']}">1. RAW PII (OFF-CHAIN)</text>
  <text x="58" y="150" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">ssn: "111-22-3333"</text>
  <text x="58" y="172" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">name: " Alice Johnson "</text>
  <text x="58" y="194" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">dob: "1985-05-15"</text>

  <line x1="290" y1="161" x2="340" y2="161" stroke="{t['cyan']}" stroke-width="2" marker-end="url(#arrowCyan)"/>

  <rect x="346" y="96" width="260" height="130" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="364" y="124" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['cyan']}">2. NORMALIZATION</text>
  <text x="364" y="150" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">re.sub(r'[^0-9]', '', ssn)</text>
  <text x="364" y="172" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">name.lower().strip()</text>
  <text x="364" y="194" font-family="ui-monospace, monospace" font-size="12" fill="{t['muted']}">dob.strip()</text>

  <line x1="606" y1="161" x2="656" y2="161" stroke="{t['violet']}" stroke-width="2" marker-end="url(#arrowViolet)"/>

  <rect x="662" y="96" width="220" height="130" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="680" y="124" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['violet']}">3. SHA-256 DIGEST</text>
  <text x="680" y="152" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">hashlib.sha256(</text>
  <text x="680" y="172" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">  identity_string</text>
  <text x="680" y="192" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">).digest()</text>

  <line x1="882" y1="161" x2="932" y2="161" stroke="{t['emerald']}" stroke-width="2" marker-end="url(#arrowEmerald)"/>

  <rect x="938" y="96" width="222" height="130" rx="10" fill="{t['card']}" stroke="{t['emerald']}" stroke-width="1.5"/>
  <text x="956" y="124" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['emerald']}">4. ON-CHAIN BYTES32</text>
  <text x="956" y="152" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">0x7f83b1657ff1fc53</text>
  <text x="956" y="172" font-family="ui-monospace, monospace" font-size="12" fill="{t['text']}">b92dc18148a1d65d...</text>
  <text x="956" y="202" font-family="ui-monospace, monospace" font-size="11" fill="{t['emerald']}">Zero PII stored on-chain</text>
</svg>'''
    return s


def build_governance(t: dict) -> str:
    s = svg_header(1200, 300, t, "Smart Contract State and Governance")
    s += f'''
  <text x="40" y="42" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['violet']}">03 // SMART CONTRACT STATE &amp; PERMISSIONED GOVERNANCE</text>
  <text x="40" y="66" font-family="system-ui, sans-serif" font-size="14" fill="{t['muted']}">OpenZeppelin Ownable consortium governance with role-gated writes and public read-only verification.</text>

  <!-- Owner -->
  <rect x="40" y="96" width="330" height="164" rx="12" fill="{t['card']}" stroke="{t['violet']}" stroke-width="1.5"/>
  <text x="60" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['violet']}">CONSORTIUM OWNER (onlyOwner)</text>
  <text x="60" y="154" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">• constructor() → authorizes msg.sender</text>
  <text x="60" y="180" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">• authorizeVerifier(address)</text>
  <text x="60" y="206" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">• revokeVerifier(address)</text>
  <text x="60" y="236" font-family="ui-monospace, monospace" font-size="11" fill="{t['muted']}">Emits VerifierAuthorized / Revoked</text>

  <!-- Authorized Verifier -->
  <rect x="415" y="96" width="370" height="164" rx="12" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="1.5"/>
  <text x="435" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['cyan']}">AUTHORIZED VERIFIER (onlyAuthorized)</text>
  <text x="435" y="154" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">• storeIdentity(bytes32, uint8 score)</text>
  <text x="435" y="176" font-family="ui-monospace, monospace" font-size="11.5" fill="{t['muted']}">  Requires score &lt;= 100; increments count</text>
  <text x="435" y="204" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">• flagIdentity(bytes32, string reason)</text>
  <text x="435" y="226" font-family="ui-monospace, monospace" font-size="11.5" fill="{t['rose']}">  Sets isFlagged = true, trustScore = 0</text>

  <!-- Public View -->
  <rect x="830" y="96" width="330" height="164" rx="12" fill="{t['card']}" stroke="{t['emerald']}" stroke-width="1.5"/>
  <text x="850" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['emerald']}">PUBLIC READ-ONLY (view · 0 GAS)</text>
  <text x="850" y="154" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">• checkIdentity(bytes32)</text>
  <text x="850" y="176" font-family="ui-monospace, monospace" font-size="11.5" fill="{t['muted']}">  Returns (score, flagged, reason, count, ts)</text>
  <text x="850" y="204" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">• getIdentityAge(bytes32)</text>
  <text x="850" y="226" font-family="ui-monospace, monospace" font-size="11.5" fill="{t['muted']}">  Returns block.timestamp - timestamp</text>
</svg>'''
    return s


def build_lifecycle(t: dict) -> str:
    s = svg_header(1200, 270, t, "Transaction and Baseline Fallback Lifecycle")
    s += f'''
  <text x="40" y="42" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="{t['emerald']}">04 // TRANSACTION &amp; BASELINE FALLBACK LIFECYCLE</text>
  <text x="40" y="66" font-family="system-ui, sans-serif" font-size="14" fill="{t['muted']}">Graceful handling of first-time identities, existing consortium records, and RPC errors.</text>

  <rect x="40" y="96" width="340" height="132" rx="10" fill="{t['card']}" stroke="{t['emerald']}" stroke-width="1.5"/>
  <text x="60" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['emerald']}">CASE A · EXISTS ON-CHAIN (count &gt; 0)</text>
  <text x="60" y="154" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">exists: True</text>
  <text x="60" y="176" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">trust_score: actual (0–100)</text>
  <text x="60" y="198" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['muted']}">age_days: computed from lastVerified</text>

  <rect x="430" y="96" width="340" height="132" rx="10" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="1.5"/>
  <text x="450" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['cyan']}">CASE B · FIRST-TIME USER (count == 0)</text>
  <text x="450" y="154" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">exists: False</text>
  <text x="450" y="176" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['amber']}">trust_score: 76 (BASELINE_TRUST_SCORE)</text>
  <text x="450" y="198" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['muted']}">is_flagged: False · 0 gas consumed</text>

  <rect x="820" y="96" width="340" height="132" rx="10" fill="{t['card']}" stroke="{t['rose']}" stroke-width="1.5"/>
  <text x="840" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="{t['rose']}">CASE C · FRAUD FLAGGED / RPC ERROR</text>
  <text x="840" y="154" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">flagIdentity() → trustScore = 0</text>
  <text x="840" y="176" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['text']}">isFlagged = True + flagReason</text>
  <text x="840" y="198" font-family="ui-monospace, monospace" font-size="12.5" fill="{t['muted']}">RPC exception → safe baseline fallback</text>
</svg>'''
    return s


BUILDERS = {
    "hero": build_hero,
    "consortium-architecture": build_architecture,
    "fingerprint-pipeline": build_fingerprint,
    "contract-governance": build_governance,
    "transaction-lifecycle": build_lifecycle,
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    generated = []
    for name, builder in BUILDERS.items():
        for theme_name, theme_palette in THEMES.items():
            svg_text = builder(theme_palette)
            ET.fromstring(svg_text)
            out_path = OUT_DIR / f"{name}-{theme_name}.svg"
            out_path.write_text(svg_text, encoding="utf-8")
            generated.append(out_path.name)
    print(f"Generated and validated {len(generated)} SVGs: {', '.join(generated)}")


if __name__ == "__main__":
    main()
