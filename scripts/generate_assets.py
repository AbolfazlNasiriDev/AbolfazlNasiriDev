#!/usr/bin/env python3
"""Generate always-light Liquid Glass animated SVGs for AbolfazlNasiriDev's GitHub profile README.

Stdlib only — no third-party dependencies.
Run: python3 scripts/generate_assets.py
"""

from __future__ import annotations

from html import escape as xml_escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# Palette — Luminous Pearl / Emerald / Aqua / Soft Iris Liquid Glass
C = {
    "heading": "#0B1324",
    "body": "#334155",
    "muted": "#475569",
    "teal_text": "#0F766E",
    "emerald": "#059669",
    "emerald_bright": "#10B981",
    "teal": "#0D9488",
    "sky": "#0284C7",
    "sky_orb": "#38BDF8",
    "emerald_orb": "#34D399",
    "mint_orb": "#5EEAD4",
    "iris_orb": "#C4B5FD",
    "border_outer": "#D8EAE6",
    "hairline": "#CBD5E1",
    # Light-mode syntax highlighting for profile.ts
    "syn_kw": "#7C3AED",
    "syn_fn": "#059669",
    "syn_key": "#0284C7",
    "syn_str": "#047857",
    "syn_punc": "#64748B",
}


def esc(text: str) -> str:
    return xml_escape(text, quote=True)


def est_text_width(text: str, font_size: float) -> float:
    """Estimate proportional sans-serif text width so pills have balanced padding."""
    units = 0.0
    for ch in text:
        if ch in "ilI1.,:;|!":
            units += 0.30
        elif ch in "ftjr ":
            units += 0.36
        elif ch in "mwMW":
            units += 0.86
        elif ch == "&":
            units += 0.68
        elif ch.isupper():
            units += 0.66
        else:
            units += 0.54
    return units * font_size


def write_svg(filename: str, content: str) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    (ASSETS_DIR / filename).write_text(content.strip() + "\n", encoding="utf-8")


def common_glass_defs(uid: str) -> str:
    """Shared gradients & filters for authentic frosted Liquid Glass panes."""
    return f'''
    <linearGradient id="{uid}-backdrop" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F6FAFD"/>
      <stop offset="50%" stop-color="#EDF8F5"/>
      <stop offset="100%" stop-color="#F4F3FF"/>
    </linearGradient>
    <linearGradient id="{uid}-accent-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{C["emerald"]}"/>
      <stop offset="50%" stop-color="{C["teal"]}"/>
      <stop offset="100%" stop-color="{C["sky"]}"/>
    </linearGradient>
    <linearGradient id="{uid}-glass-fill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.86"/>
      <stop offset="55%" stop-color="#FFFFFF" stop-opacity="0.64"/>
      <stop offset="100%" stop-color="#F8FAFC" stop-opacity="0.54"/>
    </linearGradient>
    <linearGradient id="{uid}-glass-sheen" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{uid}-glass-rim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.98"/>
      <stop offset="45%" stop-color="#A7F3D0" stop-opacity="0.72"/>
      <stop offset="75%" stop-color="#BAE6FD" stop-opacity="0.68"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.92"/>
    </linearGradient>
    <linearGradient id="{uid}-chip-fill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#F1F5F9" stop-opacity="0.68"/>
    </linearGradient>
    <linearGradient id="{uid}-sweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.52"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="{uid}-shadow" x="-12%" y="-16%" width="124%" height="140%">
      <feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#0F172A" flood-opacity="0.075"/>
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0D9488" flood-opacity="0.06"/>
    </filter>
    <filter id="{uid}-orb-blur" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="56"/>
    </filter>
    <filter id="{uid}-orb-blur-lg" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="66"/>
    </filter>'''


# ---------------------------------------------------------------------------
# 1. Hero — Liquid Glass (1200 x 380)
# ---------------------------------------------------------------------------
def build_hero() -> str:
    uid = "hero-glass"
    pills = [
        ("Python · FastAPI", "#10B981"),
        ("Next.js · TypeScript", "#0284C7"),
        ("AI & Systems", "#7C3AED"),
    ]
    pill_parts = []
    px = 54
    for label, dot in pills:
        w = int(round(est_text_width(label, 12.6) + 42))
        pill_parts.append(
            f'<g transform="translate({px}, 290)">'
            f'<rect width="{w}" height="34" rx="17" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.3"/>'
            f'<circle cx="15" cy="17" r="4.2" fill="{dot}"/>'
            f'<text x="27" y="21.5" font-family="{SANS}" font-size="12.6" font-weight="600" fill="{C["heading"]}">{esc(label)}</text>'
            f"</g>"
        )
        px += w + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="380" viewBox="0 0 1200 380" fill="none" role="img" aria-label="Abolfazl Nasiri — Software Architect, Full-Stack Developer &amp; AI Systems">
  <defs>
    {common_glass_defs(uid)}
    <clipPath id="{uid}-outer">
      <rect x="0.75" y="0.75" width="1198.5" height="378.5" rx="26"/>
    </clipPath>
    <clipPath id="{uid}-stage">
      <rect x="26" y="24" width="1148" height="332" rx="22"/>
    </clipPath>
    <clipPath id="{uid}-term">
      <rect x="0" y="0" width="436" height="288" rx="20"/>
    </clipPath>
    <style>
      @keyframes floatA {{
        0%, 100% {{ transform: translate(0px, 0px); }}
        50% {{ transform: translate(26px, -16px); }}
      }}
      @keyframes floatB {{
        0%, 100% {{ transform: translate(0px, 0px); }}
        50% {{ transform: translate(-24px, 18px); }}
      }}
      @keyframes floatC {{
        0%, 100% {{ transform: translate(0px, 0px); }}
        50% {{ transform: translate(16px, 20px); }}
      }}
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.45; transform: scale(0.86); }}
      }}
      @keyframes pulseRing {{
        0% {{ opacity: 0.6; transform: scale(0.85); }}
        100% {{ opacity: 0; transform: scale(2.2); }}
      }}
      @keyframes blink {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes glassSheen {{
        0% {{ transform: translateX(-260px) skewX(-22deg); opacity: 0; }}
        18% {{ opacity: 1; }}
        82% {{ opacity: 1; }}
        100% {{ transform: translateX(620px) skewX(-22deg); opacity: 0; }}
      }}
      .orb-a {{ animation: floatA 12s ease-in-out infinite; }}
      .orb-b {{ animation: floatB 15s ease-in-out infinite; }}
      .orb-c {{ animation: floatC 13s ease-in-out infinite; }}
      .dot-live {{ transform-origin: 72px 70px; animation: pulseDot 2.2s ease-in-out infinite; }}
      .dot-ring {{ transform-origin: 72px 70px; animation: pulseRing 2.2s ease-out infinite; }}
      .cursor {{ animation: blink 1.1s steps(1, end) infinite; }}
      .sheen {{ animation: glassSheen 6.5s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#{uid}-outer)">
    <!-- Luminous Pearl Backdrop -->
    <rect width="1200" height="380" fill="url(#{uid}-backdrop)"/>

    <!-- Chromatic Blurred Liquid Mesh Orbs -->
    <g filter="url(#{uid}-orb-blur-lg)">
      <ellipse class="orb-a" cx="210" cy="70" rx="260" ry="180" fill="{C["emerald_orb"]}" opacity="0.46"/>
      <ellipse class="orb-b" cx="1010" cy="310" rx="280" ry="190" fill="{C["sky_orb"]}" opacity="0.42"/>
      <ellipse class="orb-c" cx="760" cy="50" rx="210" ry="145" fill="{C["iris_orb"]}" opacity="0.40"/>
      <ellipse class="orb-a" cx="470" cy="340" rx="220" ry="130" fill="{C["mint_orb"]}" opacity="0.34"/>
    </g>

    <!-- Main Frosted Liquid Glass Stage -->
    <g filter="url(#{uid}-shadow)">
      <rect x="26" y="24" width="1148" height="332" rx="22" fill="url(#{uid}-glass-fill)" stroke="url(#{uid}-glass-rim)" stroke-width="1.5"/>
    </g>
    <g clip-path="url(#{uid}-stage)">
      <!-- Specular top reflection -->
      <rect x="26" y="24" width="1148" height="86" fill="url(#{uid}-glass-sheen)" opacity="0.58"/>
      <line x1="56" y1="25" x2="1144" y2="25" stroke="#FFFFFF" stroke-width="1.5" opacity="0.95"/>
    </g>

    <!-- Status Liquid Glass Pill -->
    <g>
      <rect x="54" y="52" width="320" height="36" rx="18" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.3"/>
      <circle class="dot-ring" cx="72" cy="70" r="4.8" fill="{C["emerald_bright"]}"/>
      <circle class="dot-live" cx="72" cy="70" r="4.2" fill="{C["emerald_bright"]}"/>
      <text x="88" y="74.5" font-family="{MONO}" font-size="10.8" font-weight="600" letter-spacing="0.65" fill="{C["teal_text"]}">AVAILABLE · FULL-STACK &amp; AI</text>
    </g>

    <!-- Display Heading -->
    <text x="54" y="148" font-family="{SANS}" font-size="54" font-weight="800" letter-spacing="-1.6" fill="{C["heading"]}">Abolfazl <tspan fill="url(#{uid}-accent-grad)">Nasiri</tspan></text>
    <rect class="cursor" x="444" y="105" width="4.2" height="48" rx="2.1" fill="{C["emerald"]}"/>

    <!-- Role Line -->
    <text x="54" y="190" font-family="{SANS}" font-size="17" font-weight="650" fill="{C["emerald"]}">Software Architect<tspan fill="#94A3B8" font-weight="400">   ·   </tspan><tspan fill="{C["heading"]}">Full-Stack Developer</tspan><tspan fill="#94A3B8" font-weight="400">   ·   </tspan><tspan fill="{C["sky"]}">AI Systems</tspan></text>

    <!-- Tagline -->
    <text x="54" y="232" font-family="{SANS}" font-size="14.6" font-weight="450" fill="{C["body"]}">Turning ambitious ideas into fast, clean, and reliable software —</text>
    <text x="54" y="256" font-family="{SANS}" font-size="14.6" font-weight="450" fill="{C["body"]}">from backend architecture and APIs to polished web &amp; AI products.</text>

    <!-- Highlight Pills -->
    {''.join(pill_parts)}

    <!-- Right Elevated Liquid Glass Code Card (profile.ts) -->
    <g transform="translate(714, 46)">
      <g filter="url(#{uid}-shadow)">
        <rect x="0" y="0" width="436" height="288" rx="20" fill="url(#{uid}-glass-fill)" stroke="url(#{uid}-glass-rim)" stroke-width="1.5"/>
      </g>
      <g clip-path="url(#{uid}-term)">
        <!-- Glossy top highlight -->
        <rect x="0" y="0" width="436" height="44" fill="#FFFFFF" opacity="0.62"/>
        <line x1="0" y1="44" x2="436" y2="44" stroke="#FFFFFF" stroke-width="1.2" opacity="0.85"/>
        <line x1="0" y1="45" x2="436" y2="45" stroke="#0F172A" stroke-width="0.6" opacity="0.06"/>

        <!-- Diagonal animated light sweep -->
        <rect class="sheen" x="0" y="-20" width="130" height="340" fill="url(#{uid}-sweep)"/>

        <!-- macOS glass dots -->
        <circle cx="22" cy="22" r="5.2" fill="#FF5F57" opacity="0.9"/>
        <circle cx="40" cy="22" r="5.2" fill="#FEBC2E" opacity="0.9"/>
        <circle cx="58" cy="22" r="5.2" fill="#28C840" opacity="0.9"/>
        <text x="218" y="26.5" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{C["muted"]}">profile.ts</text>

        <!-- Syntax-highlighted code -->
        <g font-family="{MONO}" font-size="12.5">
          <text x="24" y="79"><tspan fill="{C["syn_kw"]}" font-weight="600">export const</tspan> <tspan fill="{C["syn_fn"]}" font-weight="700">abolfazl</tspan> <tspan fill="{C["syn_punc"]}">=</tspan> <tspan fill="{C["syn_punc"]}">&#123;</tspan></text>
          <text x="24" y="105">  <tspan fill="{C["syn_key"]}">handle</tspan><tspan fill="{C["syn_punc"]}">:</tspan> <tspan fill="{C["syn_str"]}">"@AbolfazlNasiriDev"</tspan><tspan fill="{C["syn_punc"]}">,</tspan></text>
          <text x="24" y="131">  <tspan fill="{C["syn_key"]}">role</tspan><tspan fill="{C["syn_punc"]}">:</tspan>   <tspan fill="{C["syn_str"]}">"Full-Stack &amp; AI Dev"</tspan><tspan fill="{C["syn_punc"]}">,</tspan></text>
          <text x="24" y="157">  <tspan fill="{C["syn_key"]}">core</tspan><tspan fill="{C["syn_punc"]}">:</tspan>   <tspan fill="{C["syn_punc"]}">[</tspan><tspan fill="{C["syn_str"]}">"Python"</tspan><tspan fill="{C["syn_punc"]}">,</tspan> <tspan fill="{C["syn_str"]}">"FastAPI"</tspan><tspan fill="{C["syn_punc"]}">,</tspan> <tspan fill="{C["syn_str"]}">"Next.js"</tspan><tspan fill="{C["syn_punc"]}">],</tspan></text>
          <text x="24" y="183">  <tspan fill="{C["syn_key"]}">db</tspan><tspan fill="{C["syn_punc"]}">:</tspan>     <tspan fill="{C["syn_punc"]}">[</tspan><tspan fill="{C["syn_str"]}">"Postgres"</tspan><tspan fill="{C["syn_punc"]}">,</tspan> <tspan fill="{C["syn_str"]}">"MySQL"</tspan><tspan fill="{C["syn_punc"]}">,</tspan> <tspan fill="{C["syn_str"]}">"Prisma"</tspan><tspan fill="{C["syn_punc"]}">],</tspan></text>
          <text x="24" y="209">  <tspan fill="{C["syn_key"]}">motto</tspan><tspan fill="{C["syn_punc"]}">:</tspan>  <tspan fill="{C["syn_str"]}">"Learn. Build. Evolve."</tspan><tspan fill="{C["syn_punc"]}">,</tspan></text>
          <text x="24" y="235">  <tspan fill="{C["syn_key"]}">status</tspan><tspan fill="{C["syn_punc"]}">:</tspan> <tspan fill="{C["syn_str"]}">"shipping"</tspan></text>
          <text x="24" y="261"><tspan fill="{C["syn_punc"]}">&#125;</tspan> <tspan fill="{C["syn_kw"]}" font-weight="600">as const</tspan><tspan fill="{C["syn_punc"]}">;</tspan></text>
        </g>
      </g>
    </g>
  </g>

  <rect x="0.75" y="0.75" width="1198.5" height="378.5" rx="26" stroke="{C["border_outer"]}" stroke-width="1.25"/>
</svg>'''


# ---------------------------------------------------------------------------
# 2. CTA Liquid Glass Pill Buttons (224 x 46)
# ---------------------------------------------------------------------------
def build_cta(kind: str) -> str:
    uid = f"cta-{kind}-glass"
    if kind == "site":
        label = "abolfazlnasiri.com"
        fg = "#FFFFFF"
        fill_def = f'''
        <linearGradient id="{uid}-fill" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#10B981"/>
          <stop offset="55%" stop-color="#0D9488"/>
          <stop offset="100%" stop-color="#0284C7"/>
        </linearGradient>'''
        rim = "#FFFFFF"
        rim_op = "0.55"
        icon = (
            f'<circle cx="12" cy="12" r="7.5" stroke="{fg}" stroke-width="1.7"/>'
            f'<path d="M4.8 12H19.2M12 4.5C14.1 6.7 15.2 9.2 15.2 12C15.2 14.8 14.1 17.3 12 19.5C9.9 17.3 8.8 14.8 8.8 12C8.8 9.2 9.9 6.7 12 4.5Z" stroke="{fg}" stroke-width="1.5"/>'
        )
        sheen_op = "0.30"
    else:
        label = "Explore Repositories"
        fg = C["heading"]
        fill_def = f'''
        <linearGradient id="{uid}-fill" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.96"/>
          <stop offset="100%" stop-color="#EDF5F8" stop-opacity="0.82"/>
        </linearGradient>'''
        rim = "#CBD5E1"
        rim_op = "0.85"
        icon = (
            f'<path d="M6.5 4.5H17.5C18.3 4.5 19 5.2 19 6V18C19 18.8 18.3 19.5 17.5 19.5H6.5C5.7 19.5 5 18.8 5 18V6C5 5.2 5.7 4.5 6.5 4.5Z" stroke="{fg}" stroke-width="1.7"/>'
            f'<path d="M8.5 9.5H15.5M8.5 13H13.5" stroke="{fg}" stroke-width="1.7" stroke-linecap="round"/>'
        )
        sheen_op = "0.65"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="224" height="46" viewBox="0 0 224 46" fill="none" role="img" aria-label="{esc(label)}">
  <defs>
    {fill_def}
    <linearGradient id="{uid}-sheen" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="{sheen_op}"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="{uid}-clip">
      <rect x="1" y="1" width="222" height="44" rx="22"/>
    </clipPath>
  </defs>
  <g clip-path="url(#{uid}-clip)">
    <rect x="1" y="1" width="222" height="44" rx="22" fill="url(#{uid}-fill)"/>
    <rect x="1" y="1" width="222" height="22" fill="url(#{uid}-sheen)"/>
  </g>
  <rect x="1" y="1" width="222" height="44" rx="22" stroke="{rim}" stroke-opacity="{rim_op}" stroke-width="1.3"/>
  <g transform="translate(22, 11)">{icon}</g>
  <text x="53" y="27.5" font-family="{SANS}" font-size="13.2" font-weight="650" fill="{fg}">{esc(label)}</text>
</svg>'''


# ---------------------------------------------------------------------------
# 3. Section Header (1200 x 38)
# ---------------------------------------------------------------------------
def build_section_header(filename: str, num: str, title: str, right: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="38" viewBox="0 0 1200 38" fill="none" role="img" aria-label="{esc(num)} / {esc(title)}">
  <circle cx="10" cy="20" r="4" fill="{C["emerald_bright"]}"/>
  <circle cx="10" cy="20" r="7.5" fill="{C["emerald_bright"]}" opacity="0.16"/>
  <text x="24" y="24" font-family="{MONO}" font-size="11.8" font-weight="700" letter-spacing="1.2" fill="{C["heading"]}">{esc(num)} / {esc(title)}</text>
  <text x="1194" y="24" text-anchor="end" font-family="{MONO}" font-size="10.6" font-weight="600" letter-spacing="1" fill="{C["muted"]}">{esc(right)}</text>
</svg>'''


# ---------------------------------------------------------------------------
# 4. Engineering Focus — Liquid Glass Bento (1200 x 260)
# ---------------------------------------------------------------------------
def build_craft() -> str:
    uid = "craft-glass"
    cards = [
        {
            "title": "Backend & APIs",
            "line1": "High-throughput REST APIs, auth flows,",
            "line2": "and clean relational schemas built to scale.",
            "tags": "Python · FastAPI · Prisma · SQL",
            "accent": C["emerald"],
            "icon": (
                f'<path d="M12 5L4 9.5L12 14L20 9.5L12 5Z" stroke="{C["emerald"]}" stroke-width="1.8" stroke-linejoin="round"/>'
                f'<path d="M4 14L12 18.5L20 14" stroke="{C["emerald"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            ),
        },
        {
            "title": "Modern Web Systems",
            "line1": "Fast, responsive, accessible interfaces",
            "line2": "with thoughtful typography and motion.",
            "tags": "Next.js · React · TypeScript · Tailwind",
            "accent": C["sky"],
            "icon": (
                f'<rect x="3.5" y="5" width="17" height="14" rx="2.5" stroke="{C["sky"]}" stroke-width="1.8"/>'
                f'<line x1="3.5" y1="9.5" x2="20.5" y2="9.5" stroke="{C["sky"]}" stroke-width="1.8"/>'
                f'<circle cx="7" cy="7.25" r="0.95" fill="{C["sky"]}"/>'
                f'<circle cx="9.8" cy="7.25" r="0.95" fill="{C["sky"]}"/>'
            ),
        },
        {
            "title": "AI & Systems",
            "line1": "Practical AI workflows, automation tools,",
            "line2": "and reliable software built for daily use.",
            "tags": "AI Workflows · Automation · Rust",
            "accent": C["teal"],
            "icon": (
                f'<path d="M12 3.5L14.2 9.2L20 11.5L14.2 13.8L12 19.5L9.8 13.8L4 11.5L9.8 9.2L12 3.5Z" stroke="{C["teal"]}" stroke-width="1.8" stroke-linejoin="round"/>'
            ),
        },
    ]

    card_svgs = []
    for i, c in enumerate(cards):
        x = 24 + i * (368 + 24)
        card_svgs.append(
            f'''  <g transform="translate({x}, 24)">
    <g filter="url(#{uid}-shadow)">
      <rect width="368" height="174" rx="18" fill="url(#{uid}-glass-fill)" stroke="url(#{uid}-glass-rim)" stroke-width="1.4"/>
    </g>
    <rect x="0" y="0" width="368" height="48" rx="18" fill="url(#{uid}-glass-sheen)" opacity="0.52"/>
    <rect x="24" y="22" width="42" height="42" rx="13" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.3"/>
    <g transform="translate(33, 31)">{c["icon"]}</g>
    <text x="80" y="40" font-family="{SANS}" font-size="16.5" font-weight="750" fill="{C["heading"]}">{esc(c["title"])}</text>
    <text x="80" y="57" font-family="{MONO}" font-size="10.2" font-weight="600" fill="{C["muted"]}">0{i + 1} · PILLAR</text>
    <text x="24" y="92" font-family="{SANS}" font-size="13.4" fill="{C["body"]}">{esc(c["line1"])}</text>
    <text x="24" y="112" font-family="{SANS}" font-size="13.4" fill="{C["body"]}">{esc(c["line2"])}</text>
    <line x1="24" y1="133" x2="344" y2="133" stroke="#FFFFFF" stroke-width="1.1" opacity="0.9"/>
    <line x1="24" y1="134" x2="344" y2="134" stroke="#0F172A" stroke-width="0.6" opacity="0.07"/>
    <text x="24" y="155" font-family="{MONO}" font-size="11.1" font-weight="600" fill="{c["accent"]}">{esc(c["tags"])}</text>
  </g>'''
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="260" viewBox="0 0 1200 260" fill="none" role="img" aria-label="Engineering Focus">
  <defs>
    {common_glass_defs(uid)}
    <clipPath id="{uid}-outer">
      <rect x="0.75" y="38.75" width="1198.5" height="220.5" rx="24"/>
    </clipPath>
  </defs>

  <!-- Section Header -->
  <circle cx="10" cy="18" r="4" fill="{C["emerald_bright"]}"/>
  <circle cx="10" cy="18" r="7.5" fill="{C["emerald_bright"]}" opacity="0.16"/>
  <text x="24" y="22" font-family="{MONO}" font-size="11.8" font-weight="700" letter-spacing="1.2" fill="{C["heading"]}">01 / ENGINEERING FOCUS</text>
  <text x="1194" y="22" text-anchor="end" font-family="{MONO}" font-size="10.6" font-weight="600" letter-spacing="1" fill="{C["muted"]}">ARCHITECTURE · PRODUCT · PERFORMANCE</text>

  <!-- Luminous Glass Canvas -->
  <g clip-path="url(#{uid}-outer)">
    <rect x="0" y="38" width="1200" height="222" fill="url(#{uid}-backdrop)"/>
    <g filter="url(#{uid}-orb-blur)">
      <ellipse cx="180" cy="80" rx="220" ry="130" fill="{C["emerald_orb"]}" opacity="0.38"/>
      <ellipse cx="620" cy="240" rx="260" ry="130" fill="{C["sky_orb"]}" opacity="0.34"/>
      <ellipse cx="1060" cy="70" rx="210" ry="120" fill="{C["iris_orb"]}" opacity="0.36"/>
    </g>
    <g transform="translate(0, 38)">
{chr(10).join(card_svgs)}
    </g>
  </g>
  <rect x="0.75" y="38.75" width="1198.5" height="220.5" rx="24" stroke="{C["border_outer"]}" stroke-width="1.25"/>
</svg>'''


# ---------------------------------------------------------------------------
# 5. Selected Work — Flagship Personal Studio Card (1200 x 204)
# ---------------------------------------------------------------------------
def build_project_studio() -> str:
    uid = "studio-glass"
    pills = [
        ("Next.js 16", "#10B981"),
        ("TypeScript", "#3178C6"),
        ("Tailwind v4", "#06B6D4"),
        ("Prisma", "#5A67D8"),
        ("MySQL", "#4479A1"),
    ]
    pill_parts = []
    px = 50
    for label, dot in pills:
        w = int(round(est_text_width(label, 12.0) + 38))
        pill_parts.append(
            f'<g transform="translate({px}, 144)">'
            f'<rect width="{w}" height="30" rx="15" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.25"/>'
            f'<circle cx="14" cy="15" r="4" fill="{dot}"/>'
            f'<text x="25" y="19.2" font-family="{SANS}" font-size="12" font-weight="600" fill="{C["heading"]}">{esc(label)}</text>'
            f"</g>"
        )
        px += w + 8

    highlights = [
        ("RTL Persian First", "#10B981"),
        ("Interactive Estimator", "#0284C7"),
        ("Client Workspace", "#7C3AED"),
    ]
    hl_parts = []
    for i, (label, dot) in enumerate(highlights):
        hy = 52 + i * 31
        hl_parts.append(
            f'<circle cx="24" cy="{hy}" r="3.8" fill="{dot}"/>'
            f'<text x="36" y="{hy + 4.2}" font-family="{SANS}" font-size="12.6" font-weight="600" fill="{C["heading"]}">{esc(label)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="204" viewBox="0 0 1200 204" fill="none" role="img" aria-label="Personal Studio — abolfazlnasiri.com">
  <defs>
    {common_glass_defs(uid)}
    <clipPath id="{uid}-outer">
      <rect x="0.75" y="0.75" width="1198.5" height="202.5" rx="24"/>
    </clipPath>
    <clipPath id="{uid}-card">
      <rect x="20" y="18" width="1160" height="168" rx="19"/>
    </clipPath>
    <style>
      @keyframes studioSheen {{
        0% {{ transform: translateX(-300px) skewX(-22deg); opacity: 0; }}
        18% {{ opacity: 1; }}
        82% {{ opacity: 1; }}
        100% {{ transform: translateX(1320px) skewX(-22deg); opacity: 0; }}
      }}
      .s-sheen {{ animation: studioSheen 7.5s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#{uid}-outer)">
    <rect width="1200" height="204" fill="url(#{uid}-backdrop)"/>
    <g filter="url(#{uid}-orb-blur)">
      <ellipse cx="160" cy="40" rx="240" ry="130" fill="{C["emerald_orb"]}" opacity="0.46"/>
      <ellipse cx="640" cy="190" rx="260" ry="120" fill="{C["mint_orb"]}" opacity="0.38"/>
      <ellipse cx="1050" cy="45" rx="250" ry="140" fill="{C["sky_orb"]}" opacity="0.42"/>
      <ellipse cx="920" cy="180" rx="180" ry="100" fill="{C["iris_orb"]}" opacity="0.34"/>
    </g>

    <!-- Main Glass Card -->
    <g filter="url(#{uid}-shadow)">
      <rect x="20" y="18" width="1160" height="168" rx="19" fill="url(#{uid}-glass-fill)" stroke="url(#{uid}-glass-rim)" stroke-width="1.5"/>
    </g>
    <g clip-path="url(#{uid}-card)">
      <rect x="20" y="18" width="1160" height="54" fill="url(#{uid}-glass-sheen)" opacity="0.56"/>
      <rect class="s-sheen" x="0" y="0" width="160" height="210" fill="url(#{uid}-sweep)"/>
    </g>

    <!-- Badge -->
    <rect x="50" y="34" width="194" height="26" rx="13" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.2"/>
    <circle cx="64" cy="47" r="3.8" fill="{C["emerald_bright"]}"/>
    <text x="75" y="51" font-family="{MONO}" font-size="10.2" font-weight="700" letter-spacing="0.6" fill="{C["teal_text"]}">FLAGSHIP · LIVE STUDIO</text>

    <!-- Title & Description -->
    <text x="50" y="88" font-family="{SANS}" font-size="25" font-weight="800" letter-spacing="-0.5" fill="{C["heading"]}">Personal Studio <tspan fill="url(#{uid}-accent-grad)" font-weight="700">— abolfazlnasiri.com</tspan></text>
    <text x="50" y="114" font-family="{SANS}" font-size="14" fill="{C["body"]}">Persian-first personal studio website featuring an interactive project estimator,</text>
    <text x="50" y="133" font-family="{SANS}" font-size="14" fill="{C["body"]}">detailed case studies, and an authenticated client workspace.</text>

    <!-- Tech Pills -->
    {''.join(pill_parts)}

    <!-- Right Mini Glass Highlight Panel -->
    <g transform="translate(838, 34)">
      <rect width="268" height="136" rx="15" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.3"/>
      <text x="20" y="27" font-family="{MONO}" font-size="10.2" font-weight="700" letter-spacing="0.9" fill="{C["muted"]}">HIGHLIGHTS</text>
      <line x1="20" y1="36" x2="248" y2="36" stroke="#0F172A" stroke-width="0.6" opacity="0.08"/>
      {''.join(hl_parts)}
    </g>

    <!-- Top-right glass arrow button -->
    <g transform="translate(1122, 34)">
      <rect width="34" height="34" rx="11" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.3"/>
      <path d="M12.5 21.5L21.5 12.5M21.5 12.5H14.5M21.5 12.5V19.5" stroke="{C["heading"]}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
  </g>
  <rect x="0.75" y="0.75" width="1198.5" height="202.5" rx="24" stroke="{C["border_outer"]}" stroke-width="1.25"/>
</svg>'''


# ---------------------------------------------------------------------------
# 6. Selected Work — Side-by-Side Liquid Glass Cards (588 x 208)
# ---------------------------------------------------------------------------
SIDE_PROJECTS = [
    {
        "slug": "nexora",
        "title": "Nexora",
        "badge": "PUBLIC · PLATFORM",
        "desc1": "Modern web platform architecture and core",
        "desc2": "source code for the Nexora ecosystem.",
        "pills": [("JavaScript", "#EAB308"), ("HTML5", "#EA580C"), ("CSS3", "#7C3AED")],
        "orb1": C["emerald_orb"],
        "orb2": C["mint_orb"],
    },
    {
        "slug": "jaber",
        "title": "Jaber School",
        "badge": "PRODUCTION · SYSTEM",
        "desc1": "Complete school management portal built",
        "desc2": "for Honarestan Jaber ibn Hayyan, Sari.",
        "pills": [("Next.js", "#10B981"), ("TypeScript", "#3178C6"), ("Prisma", "#5A67D8"), ("PostgreSQL", "#4169E1")],
        "orb1": C["sky_orb"],
        "orb2": C["iris_orb"],
    },
]


def build_side_project(p: dict) -> str:
    uid = f'proj-{p["slug"]}-glass'
    badge_w = int(round(est_text_width(p["badge"], 10.2) + 46))
    pill_parts = []
    px = 42
    for label, dot in p["pills"]:
        w = int(round(est_text_width(label, 11.8) + 34))
        pill_parts.append(
            f'<g transform="translate({px}, 148)">'
            f'<rect width="{w}" height="28" rx="14" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.2"/>'
            f'<circle cx="13" cy="14" r="3.9" fill="{dot}"/>'
            f'<text x="23" y="18" font-family="{SANS}" font-size="11.8" font-weight="600" fill="{C["heading"]}">{esc(label)}</text>'
            f"</g>"
        )
        px += w + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="588" height="208" viewBox="0 0 588 208" fill="none" role="img" aria-label="{esc(p["title"])}">
  <defs>
    {common_glass_defs(uid)}
    <clipPath id="{uid}-outer">
      <rect x="0.75" y="0.75" width="586.5" height="206.5" rx="22"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{uid}-outer)">
    <rect width="588" height="208" fill="url(#{uid}-backdrop)"/>
    <g filter="url(#{uid}-orb-blur)">
      <ellipse cx="100" cy="40" rx="180" ry="120" fill="{p["orb1"]}" opacity="0.44"/>
      <ellipse cx="510" cy="180" rx="190" ry="120" fill="{p["orb2"]}" opacity="0.42"/>
    </g>

    <!-- Frosted Glass Card -->
    <g filter="url(#{uid}-shadow)">
      <rect x="18" y="16" width="552" height="176" rx="18" fill="url(#{uid}-glass-fill)" stroke="url(#{uid}-glass-rim)" stroke-width="1.4"/>
    </g>
    <rect x="18" y="16" width="552" height="50" rx="18" fill="url(#{uid}-glass-sheen)" opacity="0.54"/>

    <!-- Badge -->
    <rect x="42" y="34" width="{badge_w}" height="25" rx="12.5" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.2"/>
    <circle cx="55" cy="46.5" r="3.6" fill="{C["emerald_bright"]}"/>
    <text x="66" y="50.2" font-family="{MONO}" font-size="10.0" font-weight="700" letter-spacing="0.55" fill="{C["teal_text"]}">{esc(p["badge"])}</text>

    <!-- Arrow button -->
    <g transform="translate(514, 32)">
      <rect width="32" height="32" rx="10" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.25"/>
      <path d="M11.5 20.5L20.5 11.5M20.5 11.5H13.8M20.5 11.5V18.2" stroke="{C["heading"]}" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <!-- Title & Desc -->
    <text x="42" y="88" font-family="{SANS}" font-size="22.5" font-weight="800" letter-spacing="-0.45" fill="{C["heading"]}">{esc(p["title"])}</text>
    <text x="42" y="114" font-family="{SANS}" font-size="13.6" fill="{C["body"]}">{esc(p["desc1"])}</text>
    <text x="42" y="133" font-family="{SANS}" font-size="13.6" fill="{C["body"]}">{esc(p["desc2"])}</text>

    <!-- Tech Pills -->
    {''.join(pill_parts)}
  </g>
  <rect x="0.75" y="0.75" width="586.5" height="206.5" rx="22" stroke="{C["border_outer"]}" stroke-width="1.25"/>
</svg>'''


# ---------------------------------------------------------------------------
# 7. Tech Stack Matrix — Liquid Glass (1200 x 290)
# ---------------------------------------------------------------------------
STACK_ROWS = [
    (
        "BACKEND & LANGUAGES",
        [
            ("Python", "#3572A5"),
            ("TypeScript", "#3178C6"),
            ("JavaScript", "#EAB308"),
            ("Rust", "#C2410C"),
            ("FastAPI", "#009688"),
            ("Node.js", "#16A34A"),
        ],
    ),
    (
        "FRONTEND & INTERFACE",
        [
            ("Next.js", "#0F172A"),
            ("React", "#0EA5E9"),
            ("Tailwind CSS", "#06B6D4"),
            ("Framer Motion", "#C026D3"),
            ("HTML5", "#EA580C"),
            ("CSS3", "#7C3AED"),
        ],
    ),
    (
        "DATA & INFRASTRUCTURE",
        [
            ("PostgreSQL", "#4169E1"),
            ("MySQL", "#0369A1"),
            ("Supabase", "#10B981"),
            ("Prisma", "#5A67D8"),
            ("Docker", "#2496ED"),
            ("Linux", "#D97706"),
            ("Git & GitHub", "#EA580C"),
        ],
    ),
]


def build_stack() -> str:
    uid = "stack-glass"
    row_svgs = []
    for idx, (label, items) in enumerate(STACK_ROWS):
        row_y = 60 + idx * 71
        text_y = row_y + 40
        chip_y = row_y + 18
        if idx > 0:
            row_svgs.append(f'  <line x1="48" y1="{row_y}" x2="1152" y2="{row_y}" stroke="#FFFFFF" stroke-width="1.2" opacity="0.9"/>')
            row_svgs.append(f'  <line x1="48" y1="{row_y + 1}" x2="1152" y2="{row_y + 1}" stroke="#0F172A" stroke-width="0.6" opacity="0.06"/>')
        row_svgs.append(
            f'  <text x="52" y="{text_y}" font-family="{MONO}" font-size="10.8" font-weight="700" letter-spacing="0.9" fill="{C["muted"]}">{esc(label)}</text>'
        )
        cx = 274
        for name, color in items:
            w = max(72, int(round(est_text_width(name, 12.8) + 42)))
            row_svgs.append(
                f'  <g transform="translate({cx}, {chip_y})">'
                f'<rect width="{w}" height="35" rx="11" fill="url(#{uid}-chip-fill)" stroke="#FFFFFF" stroke-width="1.3"/>'
                f'<circle cx="15" cy="17.5" r="4.2" fill="{color}"/>'
                f'<text x="27" y="22" font-family="{SANS}" font-size="12.8" font-weight="600" fill="{C["heading"]}">{esc(name)}</text>'
                f"</g>"
            )
            cx += w + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="290" viewBox="0 0 1200 290" fill="none" role="img" aria-label="Tech Stack and Tooling">
  <defs>
    {common_glass_defs(uid)}
    <clipPath id="{uid}-outer">
      <rect x="0.75" y="38.75" width="1198.5" height="250.5" rx="24"/>
    </clipPath>
  </defs>

  <!-- Section Header -->
  <circle cx="10" cy="18" r="4" fill="{C["emerald_bright"]}"/>
  <circle cx="10" cy="18" r="7.5" fill="{C["emerald_bright"]}" opacity="0.16"/>
  <text x="24" y="22" font-family="{MONO}" font-size="11.8" font-weight="700" letter-spacing="1.2" fill="{C["heading"]}">03 / TECH STACK &amp; TOOLING</text>
  <text x="1194" y="22" text-anchor="end" font-family="{MONO}" font-size="10.6" font-weight="600" letter-spacing="1" fill="{C["muted"]}">DAILY DRIVERS &amp; PRODUCTION STACK</text>

  <!-- Luminous Glass Backdrop -->
  <g clip-path="url(#{uid}-outer)">
    <rect x="0" y="38" width="1200" height="252" fill="url(#{uid}-backdrop)"/>
    <g filter="url(#{uid}-orb-blur)">
      <ellipse cx="220" cy="90" rx="230" ry="130" fill="{C["mint_orb"]}" opacity="0.38"/>
      <ellipse cx="640" cy="260" rx="260" ry="130" fill="{C["iris_orb"]}" opacity="0.36"/>
      <ellipse cx="1040" cy="100" rx="230" ry="135" fill="{C["sky_orb"]}" opacity="0.36"/>
    </g>

    <!-- Floating Frosted Glass Container -->
    <g filter="url(#{uid}-shadow)">
      <rect x="24" y="60" width="1152" height="213" rx="20" fill="url(#{uid}-glass-fill)" stroke="url(#{uid}-glass-rim)" stroke-width="1.5"/>
    </g>
    <rect x="24" y="60" width="1152" height="50" rx="20" fill="url(#{uid}-glass-sheen)" opacity="0.48"/>
{chr(10).join(row_svgs)}
  </g>
  <rect x="0.75" y="38.75" width="1198.5" height="250.5" rx="24" stroke="{C["border_outer"]}" stroke-width="1.25"/>
</svg>'''


# ---------------------------------------------------------------------------
# 8. Footer — Luminous Liquid Glass (1200 x 195)
# ---------------------------------------------------------------------------
def build_footer() -> str:
    uid = "footer-glass"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="195" viewBox="0 0 1200 195" fill="none" role="img" aria-label="Learn. Build. Evolve. — Abolfazl Nasiri">
  <defs>
    {common_glass_defs(uid)}
    <clipPath id="{uid}-outer">
      <rect x="0.75" y="0.75" width="1198.5" height="193.5" rx="24"/>
    </clipPath>
    <style>
      @keyframes waveA {{
        0%, 100% {{ transform: translateX(0px); }}
        50% {{ transform: translateX(-28px); }}
      }}
      @keyframes waveB {{
        0%, 100% {{ transform: translateX(-18px); }}
        50% {{ transform: translateX(22px); }}
      }}
      .wa {{ animation: waveA 11s ease-in-out infinite; }}
      .wb {{ animation: waveB 14s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#{uid}-outer)">
    <rect width="1200" height="195" fill="url(#{uid}-backdrop)"/>
    <g filter="url(#{uid}-orb-blur)">
      <ellipse cx="260" cy="60" rx="240" ry="130" fill="{C["emerald_orb"]}" opacity="0.40"/>
      <ellipse cx="940" cy="140" rx="250" ry="130" fill="{C["sky_orb"]}" opacity="0.38"/>
      <ellipse cx="620" cy="40" rx="220" ry="110" fill="{C["iris_orb"]}" opacity="0.34"/>
    </g>

    <!-- Liquid translucent waves -->
    <path class="wa" d="M-40 138 C 190 106, 380 166, 630 134 C 890 104, 1050 160, 1280 128 L 1280 210 L -40 210 Z" fill="#10B981" opacity="0.13"/>
    <path class="wb" d="M-60 152 C 210 178, 430 116, 670 148 C 910 178, 1090 122, 1300 150 L 1300 210 L -60 210 Z" fill="#0EA5E9" opacity="0.12"/>

    <!-- Center floating Liquid Glass pill -->
    <g filter="url(#{uid}-shadow)">
      <rect x="270" y="34" width="660" height="114" rx="24" fill="url(#{uid}-glass-fill)" stroke="url(#{uid}-glass-rim)" stroke-width="1.5"/>
    </g>
    <rect x="270" y="34" width="660" height="44" rx="24" fill="url(#{uid}-glass-sheen)" opacity="0.6"/>

    <line x1="330" y1="81" x2="386" y2="81" stroke="url(#{uid}-accent-grad)" stroke-width="2" stroke-linecap="round"/>
    <line x1="814" y1="81" x2="870" y2="81" stroke="url(#{uid}-accent-grad)" stroke-width="2" stroke-linecap="round"/>

    <text x="600" y="90" text-anchor="middle" font-family="{SANS}" font-size="25" font-weight="800" letter-spacing="4.6" fill="{C["heading"]}">LEARN.  <tspan fill="url(#{uid}-accent-grad)">BUILD.</tspan>  EVOLVE.</text>
    <text x="600" y="124" text-anchor="middle" font-family="{MONO}" font-size="12.4" font-weight="600" letter-spacing="0.35" fill="{C["muted"]}">Abolfazl Nasiri  ·  abolfazlnasiri.com  ·  @AbolfazlNasiriDev</text>
  </g>
  <rect x="0.75" y="0.75" width="1198.5" height="193.5" rx="24" stroke="{C["border_outer"]}" stroke-width="1.25"/>
</svg>'''


def main() -> None:
    files = {
        "hero-glass.svg": build_hero(),
        "cta-site-glass.svg": build_cta("site"),
        "cta-repos-glass.svg": build_cta("repos"),
        "craft-glass.svg": build_craft(),
        "work-header-glass.svg": build_section_header(
            "work-header-glass.svg", "02", "SELECTED WORK", "SHIPPED PRODUCTS & ARCHITECTURE"
        ),
        "project-studio-glass.svg": build_project_studio(),
        "project-nexora-glass.svg": build_side_project(SIDE_PROJECTS[0]),
        "project-jaber-glass.svg": build_side_project(SIDE_PROJECTS[1]),
        "stack-glass.svg": build_stack(),
        "footer-glass.svg": build_footer(),
    }
    for fname, content in files.items():
        write_svg(fname, content)
    print(f"Generated {len(files)} Liquid Glass SVG assets in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
