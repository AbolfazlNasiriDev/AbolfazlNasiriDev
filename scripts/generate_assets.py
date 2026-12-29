#!/usr/bin/env python3
"""Generate theme-adaptive (dark & light) animated SVGs for AbolfazlNasiriDev's GitHub profile README.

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

THEMES = {
    "dark": {
        "bg": "#0B0F14",
        "surface": "#111821",
        "surface_2": "#0F1620",
        "card": "#0E141C",
        "border": "#1E293B",
        "border_accent": "#10B9813D",
        "border_emerald": "#10B98155",
        "hairline": "#1E293B",
        "heading": "#F8FAFC",
        "body": "#94A3B8",
        "muted": "#64748B",
        "label": "#94A3B8",
        "emerald": "#10B981",
        "mint": "#34D399",
        "teal": "#06B6D4",
        "pill_bg": "#10B98114",
        "pill_border": "#10B9813A",
        "pill_text": "#34D399",
        "chip_bg": "#131C27",
        "chip_border": "#223044",
        "chip_text": "#E2E8F0",
        "dot_grid": "#334155",
        "aurora_1": "#10B981",
        "aurora_2": "#06B6D4",
        "aurora_opacity": "0.18",
        "term_bg": "#090D12",
        "term_bar": "#111821",
        "term_border": "#1E293B",
        "syn_kw": "#C084FC",
        "syn_fn": "#34D399",
        "syn_key": "#7DD3FC",
        "syn_str": "#86EFAC",
        "syn_punc": "#64748B",
        "syn_num": "#FCD34D",
        "cta_primary_bg": "#10B981",
        "cta_primary_text": "#04130D",
        "cta_primary_border": "#34D399",
        "cta_sec_bg": "#111821",
        "cta_sec_text": "#E2E8F0",
        "cta_sec_border": "#283548",
        "wave_1": "#10B98126",
        "wave_2": "#06B6D41A",
        "shadow_color": "#00000055",
    },
    "light": {
        "bg": "#FFFFFF",
        "surface": "#F8FAFC",
        "surface_2": "#F1F5F9",
        "card": "#FFFFFF",
        "border": "#E2E8F0",
        "border_accent": "#A7F3D0",
        "border_emerald": "#6EE7B7",
        "hairline": "#E2E8F0",
        "heading": "#0F172A",
        "body": "#475569",
        "muted": "#64748B",
        "label": "#475569",
        "emerald": "#059669",
        "mint": "#10B981",
        "teal": "#0891B2",
        "pill_bg": "#ECFDF5",
        "pill_border": "#A7F3D0",
        "pill_text": "#047857",
        "chip_bg": "#F8FAFC",
        "chip_border": "#CBD5E1",
        "chip_text": "#0F172A",
        "dot_grid": "#CBD5E1",
        "aurora_1": "#10B981",
        "aurora_2": "#06B6D4",
        "aurora_opacity": "0.13",
        "term_bg": "#F8FAFC",
        "term_bar": "#F1F5F9",
        "term_border": "#E2E8F0",
        "syn_kw": "#7C3AED",
        "syn_fn": "#059669",
        "syn_key": "#0284C7",
        "syn_str": "#047857",
        "syn_punc": "#64748B",
        "syn_num": "#D97706",
        "cta_primary_bg": "#059669",
        "cta_primary_text": "#FFFFFF",
        "cta_primary_border": "#047857",
        "cta_sec_bg": "#FFFFFF",
        "cta_sec_text": "#0F172A",
        "cta_sec_border": "#CBD5E1",
        "wave_1": "#10B98122",
        "wave_2": "#06B6D418",
        "shadow_color": "#0F172A12",
    },
}


def esc(text: str) -> str:
    return xml_escape(text, quote=True)


def write_svg(filename: str, content: str) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    (ASSETS_DIR / filename).write_text(content.strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# 1. Hero (1200 x 360)
# ---------------------------------------------------------------------------
def build_hero(mode: str) -> str:
    t = THEMES[mode]
    uid = f"hero-{mode}"
    pills = [
        ("Python · FastAPI", "#10B981"),
        ("Next.js · TypeScript", "#3178C6"),
        ("AI & Systems", "#06B6D4"),
    ]
    pill_parts = []
    px = 52
    for label, dot in pills:
        w = int(len(label) * 7.6 + 34)
        pill_parts.append(
            f'<g transform="translate({px}, 276)">'
            f'<rect width="{w}" height="32" rx="16" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>'
            f'<circle cx="15" cy="16" r="4" fill="{dot}"/>'
            f'<text x="27" y="20.5" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t["chip_text"]}">{esc(label)}</text>'
            f"</g>"
        )
        px += w + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" fill="none" role="img" aria-label="Abolfazl Nasiri — Software Architect, Full-Stack Developer &amp; AI Systems">
  <defs>
    <clipPath id="{uid}-clip">
      <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="20"/>
    </clipPath>
    <pattern id="{uid}-dots" x="0" y="0" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.15" fill="{t["dot_grid"]}" opacity="0.45"/>
    </pattern>
    <linearGradient id="{uid}-dot-mask-g" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fff" stop-opacity="0.75"/>
      <stop offset="55%" stop-color="#fff" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#fff" stop-opacity="0.06"/>
    </linearGradient>
    <mask id="{uid}-dot-mask">
      <rect width="1200" height="360" fill="url(#{uid}-dot-mask-g)"/>
    </mask>
    <radialGradient id="{uid}-aurora-a" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t["aurora_1"]}" stop-opacity="{t["aurora_opacity"]}"/>
      <stop offset="100%" stop-color="{t["aurora_1"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{uid}-aurora-b" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t["aurora_2"]}" stop-opacity="{t["aurora_opacity"]}"/>
      <stop offset="100%" stop-color="{t["aurora_2"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{uid}-name-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["emerald"]}"/>
      <stop offset="55%" stop-color="{t["mint"]}"/>
      <stop offset="100%" stop-color="{t["teal"]}"/>
    </linearGradient>
    <linearGradient id="{uid}-border-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["border_emerald"]}"/>
      <stop offset="45%" stop-color="{t["border"]}"/>
      <stop offset="100%" stop-color="{t["border_accent"]}"/>
    </linearGradient>
    <linearGradient id="{uid}-shimmer" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["emerald"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t["mint"]}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{t["teal"]}" stop-opacity="0"/>
    </linearGradient>
    <style>
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.45; transform: scale(0.88); }}
      }}
      @keyframes pulseRing {{
        0% {{ opacity: 0.55; transform: scale(0.8); }}
        100% {{ opacity: 0; transform: scale(2.15); }}
      }}
      @keyframes blink {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes auroraDrift {{
        0%, 100% {{ transform: translate(0px, 0px) scale(1); opacity: 0.9; }}
        50% {{ transform: translate(22px, -12px) scale(1.06); opacity: 1; }}
      }}
      @keyframes auroraDriftB {{
        0%, 100% {{ transform: translate(0px, 0px) scale(1); opacity: 0.75; }}
        50% {{ transform: translate(-18px, 14px) scale(1.05); opacity: 1; }}
      }}
      @keyframes shimmerSlide {{
        0% {{ transform: translateX(-260px); opacity: 0; }}
        15% {{ opacity: 1; }}
        85% {{ opacity: 1; }}
        100% {{ transform: translateX(460px); opacity: 0; }}
      }}
      .dot-live {{ transform-origin: 68px 63px; animation: pulseDot 2.2s ease-in-out infinite; }}
      .dot-ring {{ transform-origin: 68px 63px; animation: pulseRing 2.2s ease-out infinite; }}
      .cursor {{ animation: blink 1.1s steps(1, end) infinite; }}
      .aurora-1 {{ transform-origin: 260px 80px; animation: auroraDrift 11s ease-in-out infinite; }}
      .aurora-2 {{ transform-origin: 1020px 300px; animation: auroraDriftB 13s ease-in-out infinite; }}
      .shimmer {{ animation: shimmerSlide 4.8s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#{uid}-clip)">
    <rect width="1200" height="360" fill="{t["bg"]}"/>
    <rect width="1200" height="360" fill="url(#{uid}-dots)" mask="url(#{uid}-dot-mask)"/>
    <ellipse class="aurora-1" cx="250" cy="40" rx="380" ry="230" fill="url(#{uid}-aurora-a)"/>
    <ellipse class="aurora-2" cx="1010" cy="310" rx="360" ry="220" fill="url(#{uid}-aurora-b)"/>
    <rect x="0" y="0" width="1200" height="2" fill="url(#{uid}-name-grad)" opacity="0.65"/>

    <!-- Status Pill -->
    <g>
      <rect x="52" y="47" width="320" height="32" rx="16" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>
      <circle class="dot-ring" cx="68" cy="63" r="4.5" fill="{t["emerald"]}"/>
      <circle class="dot-live" cx="68" cy="63" r="4" fill="{t["emerald"]}"/>
      <text x="83" y="67" font-family="{MONO}" font-size="10.8" font-weight="600" letter-spacing="0.7" fill="{t["pill_text"]}">AVAILABLE · FULL-STACK &amp; AI</text>
    </g>

    <!-- Display Heading -->
    <text x="52" y="138" font-family="{SANS}" font-size="52" font-weight="800" letter-spacing="-1.6" fill="{t["heading"]}">Abolfazl <tspan fill="url(#{uid}-name-grad)">Nasiri</tspan></text>
    <rect class="cursor" x="424" y="96" width="4" height="46" rx="2" fill="{t["emerald"]}"/>

    <!-- Role Line -->
    <text x="52" y="178" font-family="{SANS}" font-size="17" font-weight="600" fill="{t["emerald"]}">Software Architect<tspan fill="{t["muted"]}" font-weight="400">   ·   </tspan><tspan fill="{t["heading"]}">Full-Stack Developer</tspan><tspan fill="{t["muted"]}" font-weight="400">   ·   </tspan><tspan fill="{t["teal"]}">AI Systems</tspan></text>

    <!-- Tagline -->
    <text x="52" y="217" font-family="{SANS}" font-size="14.5" font-weight="400" fill="{t["body"]}">Turning ambitious ideas into fast, clean, and reliable software —</text>
    <text x="52" y="241" font-family="{SANS}" font-size="14.5" font-weight="400" fill="{t["body"]}">from backend architecture and APIs to polished web &amp; AI products.</text>

    <!-- Highlight Pills -->
    {''.join(pill_parts)}

    <!-- Right Terminal / Code Card -->
    <g transform="translate(724, 46)">
      <rect x="0" y="6" width="424" height="268" rx="16" fill="{t["shadow_color"]}"/>
      <rect x="0" y="0" width="424" height="268" rx="16" fill="{t["term_bg"]}" stroke="{t["term_border"]}" stroke-width="1"/>
      <clipPath id="{uid}-term-clip">
        <rect x="0" y="0" width="424" height="268" rx="16"/>
      </clipPath>
      <g clip-path="url(#{uid}-term-clip)">
        <rect x="0" y="0" width="424" height="40" fill="{t["term_bar"]}"/>
        <line x1="0" y1="40" x2="424" y2="40" stroke="{t["term_border"]}" stroke-width="1"/>
        <rect class="shimmer" x="0" y="0" width="180" height="2" fill="url(#{uid}-shimmer)"/>
        <!-- Window dots -->
        <circle cx="20" cy="20" r="5" fill="#EF4444" opacity="0.8"/>
        <circle cx="36" cy="20" r="5" fill="#F59E0B" opacity="0.8"/>
        <circle cx="52" cy="20" r="5" fill="#10B981" opacity="0.85"/>
        <text x="212" y="24" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="500" fill="{t["muted"]}">profile.ts</text>

        <!-- Code Content -->
        <g font-family="{MONO}" font-size="12.3">
          <text x="22" y="72"><tspan fill="{t["syn_kw"]}">export const</tspan> <tspan fill="{t["syn_fn"]}" font-weight="600">abolfazl</tspan> <tspan fill="{t["syn_punc"]}">=</tspan> <tspan fill="{t["syn_punc"]}">&#123;</tspan></text>
          <text x="22" y="96">  <tspan fill="{t["syn_key"]}">handle</tspan><tspan fill="{t["syn_punc"]}">:</tspan> <tspan fill="{t["syn_str"]}">"@AbolfazlNasiriDev"</tspan><tspan fill="{t["syn_punc"]}">,</tspan></text>
          <text x="22" y="120">  <tspan fill="{t["syn_key"]}">role</tspan><tspan fill="{t["syn_punc"]}">:</tspan>   <tspan fill="{t["syn_str"]}">"Full-Stack &amp; AI Dev"</tspan><tspan fill="{t["syn_punc"]}">,</tspan></text>
          <text x="22" y="144">  <tspan fill="{t["syn_key"]}">core</tspan><tspan fill="{t["syn_punc"]}">:</tspan>   <tspan fill="{t["syn_punc"]}">[</tspan><tspan fill="{t["syn_str"]}">"Python"</tspan><tspan fill="{t["syn_punc"]}">,</tspan> <tspan fill="{t["syn_str"]}">"FastAPI"</tspan><tspan fill="{t["syn_punc"]}">,</tspan> <tspan fill="{t["syn_str"]}">"Next.js"</tspan><tspan fill="{t["syn_punc"]}">],</tspan></text>
          <text x="22" y="168">  <tspan fill="{t["syn_key"]}">db</tspan><tspan fill="{t["syn_punc"]}">:</tspan>     <tspan fill="{t["syn_punc"]}">[</tspan><tspan fill="{t["syn_str"]}">"Postgres"</tspan><tspan fill="{t["syn_punc"]}">,</tspan> <tspan fill="{t["syn_str"]}">"MySQL"</tspan><tspan fill="{t["syn_punc"]}">,</tspan> <tspan fill="{t["syn_str"]}">"Prisma"</tspan><tspan fill="{t["syn_punc"]}">],</tspan></text>
          <text x="22" y="192">  <tspan fill="{t["syn_key"]}">motto</tspan><tspan fill="{t["syn_punc"]}">:</tspan>  <tspan fill="{t["syn_str"]}">"Learn. Build. Evolve."</tspan><tspan fill="{t["syn_punc"]}">,</tspan></text>
          <text x="22" y="216">  <tspan fill="{t["syn_key"]}">status</tspan><tspan fill="{t["syn_punc"]}">:</tspan> <tspan fill="{t["syn_str"]}">"shipping"</tspan></text>
          <text x="22" y="240"><tspan fill="{t["syn_punc"]}">&#125;</tspan> <tspan fill="{t["syn_kw"]}">as const</tspan><tspan fill="{t["syn_punc"]}">;</tspan></text>
        </g>
      </g>
    </g>
  </g>

  <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="20" stroke="url(#{uid}-border-grad)" stroke-width="1.25"/>
</svg>'''


# ---------------------------------------------------------------------------
# 2. Engineering Focus Bento (1200 x 240)
# ---------------------------------------------------------------------------
def build_craft(mode: str) -> str:
    t = THEMES[mode]
    uid = f"craft-{mode}"
    cards = [
        {
            "title": "Backend & APIs",
            "line1": "High-throughput REST APIs, auth flows,",
            "line2": "and clean relational schemas built to scale.",
            "tags": "Python · FastAPI · Prisma · SQL",
            "accent": t["emerald"],
            "icon": (
                f'<path d="M12 5L4 9.5L12 14L20 9.5L12 5Z" stroke="{t["emerald"]}" stroke-width="1.8" stroke-linejoin="round"/>'
                f'<path d="M4 14L12 18.5L20 14" stroke="{t["emerald"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            ),
        },
        {
            "title": "Modern Web Systems",
            "line1": "Fast, responsive, accessible interfaces",
            "line2": "with thoughtful typography and motion.",
            "tags": "Next.js · React · TypeScript · Tailwind",
            "accent": t["teal"],
            "icon": (
                f'<rect x="3.5" y="5" width="17" height="14" rx="2.5" stroke="{t["teal"]}" stroke-width="1.8"/>'
                f'<line x1="3.5" y1="9.5" x2="20.5" y2="9.5" stroke="{t["teal"]}" stroke-width="1.8"/>'
                f'<circle cx="7" cy="7.25" r="0.9" fill="{t["teal"]}"/>'
                f'<circle cx="9.8" cy="7.25" r="0.9" fill="{t["teal"]}"/>'
            ),
        },
        {
            "title": "AI & Desktop Tools",
            "line1": "Practical AI workflows, MCP integrations,",
            "line2": "and cross-platform developer software.",
            "tags": "AI Agents · MCP · Go · Rust",
            "accent": t["mint"],
            "icon": (
                f'<path d="M12 3.5L14.2 9.2L20 11.5L14.2 13.8L12 19.5L9.8 13.8L4 11.5L9.8 9.2L12 3.5Z" stroke="{t["mint"]}" stroke-width="1.8" stroke-linejoin="round"/>'
            ),
        },
    ]

    card_svg = []
    for i, c in enumerate(cards):
        x = i * (384 + 24)
        card_svg.append(
            f'''  <g transform="translate({x}, 44)">
    <rect x="0" y="0" width="384" height="188" rx="16" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>
    <rect x="24" y="0" width="84" height="2.5" rx="1.25" fill="{c["accent"]}"/>
    <rect x="24" y="24" width="40" height="40" rx="11" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>
    <g transform="translate(32, 32)">{c["icon"]}</g>
    <text x="78" y="42" font-family="{SANS}" font-size="16.5" font-weight="700" fill="{t["heading"]}">{esc(c["title"])}</text>
    <text x="78" y="59" font-family="{MONO}" font-size="10.5" font-weight="500" fill="{t["muted"]}">0{i + 1} · PILLAR</text>
    <text x="24" y="96" font-family="{SANS}" font-size="13.5" fill="{t["body"]}">{esc(c["line1"])}</text>
    <text x="24" y="117" font-family="{SANS}" font-size="13.5" fill="{t["body"]}">{esc(c["line2"])}</text>
    <line x1="24" y1="142" x2="360" y2="142" stroke="{t["hairline"]}" stroke-width="1"/>
    <text x="24" y="166" font-family="{MONO}" font-size="11.2" font-weight="500" fill="{c["accent"]}">{esc(c["tags"])}</text>
  </g>'''
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="240" viewBox="0 0 1200 240" fill="none" role="img" aria-label="Engineering Focus">
  <g>
    <circle cx="8" cy="18" r="3.5" fill="{t["emerald"]}"/>
    <text x="20" y="22" font-family="{MONO}" font-size="11.5" font-weight="600" letter-spacing="1.2" fill="{t["heading"]}">01 / ENGINEERING FOCUS</text>
    <text x="1196" y="22" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="500" letter-spacing="1" fill="{t["muted"]}">ARCHITECTURE · PRODUCT · PERFORMANCE</text>
  </g>
{chr(10).join(card_svg)}
</svg>'''


# ---------------------------------------------------------------------------
# 3. Project Cards (584 x 196)
# ---------------------------------------------------------------------------
PROJECTS = [
    {
        "slug": "nexora",
        "title": "Nexora",
        "badge": "PUBLIC · PLATFORM",
        "desc1": "Modern web platform architecture and core",
        "desc2": "source code for the Nexora ecosystem.",
        "pills": [("JavaScript", "#F1E05A"), ("HTML5", "#E34C26"), ("CSS3", "#663399")],
        "accent": "#10B981",
    },
    {
        "slug": "jaber",
        "title": "Jaber School",
        "badge": "PRODUCTION · SYSTEM",
        "desc1": "Complete school management portal built",
        "desc2": "for Honarestan Jaber ibn Hayyan, Sari.",
        "pills": [("Next.js", "#10B981"), ("TypeScript", "#3178C6"), ("Prisma", "#5A67D8"), ("PostgreSQL", "#4169E1")],
        "accent": "#06B6D4",
    },
    {
        "slug": "studio",
        "title": "Personal Studio",
        "badge": "PORTFOLIO · WORKSPACE",
        "desc1": "Persian-first studio website with interactive",
        "desc2": "project estimator and client workspace.",
        "pills": [("Next.js 16", "#10B981"), ("Tailwind v4", "#06B6D4"), ("Prisma", "#5A67D8"), ("MySQL", "#4479A1")],
        "accent": "#10B981",
    },
    {
        "slug": "macron",
        "title": "Macron Agent",
        "badge": "CONTRIBUTOR · AI AGENT",
        "desc1": "Cross-platform personal AI agent with desktop",
        "desc2": "app, TUI, memory & MCP integrations.",
        "pills": [("Go", "#00ADD8"), ("TypeScript", "#3178C6"), ("Python", "#3572A5")],
        "accent": "#34D399",
    },
]


def build_project_card(project: dict, mode: str) -> str:
    t = THEMES[mode]
    uid = f'proj-{project["slug"]}-{mode}'
    badge_w = int(len(project["badge"]) * 6.9 + 34)

    pills_svg = []
    px = 26
    for label, dot in project["pills"]:
        pw = int(len(label) * 7.2 + 28)
        pills_svg.append(
            f'<g transform="translate({px}, 144)">'
            f'<rect width="{pw}" height="28" rx="14" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>'
            f'<circle cx="13" cy="14" r="3.8" fill="{dot}"/>'
            f'<text x="23" y="18" font-family="{SANS}" font-size="11.5" font-weight="600" fill="{t["chip_text"]}">{esc(label)}</text>'
            f"</g>"
        )
        px += pw + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="196" viewBox="0 0 584 196" fill="none" role="img" aria-label="{esc(project["title"])}">
  <defs>
    <clipPath id="{uid}-clip">
      <rect x="0.75" y="0.75" width="582.5" height="194.5" rx="16"/>
    </clipPath>
    <radialGradient id="{uid}-glow" cx="100%" cy="0%" r="65%">
      <stop offset="0%" stop-color="{project["accent"]}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{project["accent"]}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g clip-path="url(#{uid}-clip)">
    <rect width="584" height="196" fill="{t["surface"]}"/>
    <rect width="584" height="196" fill="url(#{uid}-glow)"/>
    <rect x="0" y="0" width="584" height="2" fill="{project["accent"]}" opacity="0.65"/>

    <!-- Badge -->
    <rect x="26" y="22" width="{badge_w}" height="24" rx="12" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>
    <circle cx="38" cy="34" r="3.5" fill="{t["emerald"]}"/>
    <text x="48" y="38" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="0.6" fill="{t["pill_text"]}">{esc(project["badge"])}</text>

    <!-- Arrow icon -->
    <g transform="translate(534, 22)">
      <rect width="26" height="26" rx="8" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>
      <path d="M9.5 16.5L16.5 9.5M16.5 9.5H11M16.5 9.5V15" stroke="{t["muted"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </g>

    <!-- Title & Description -->
    <text x="26" y="76" font-family="{SANS}" font-size="22" font-weight="750" letter-spacing="-0.4" fill="{t["heading"]}">{esc(project["title"])}</text>
    <text x="26" y="102" font-family="{SANS}" font-size="13.5" fill="{t["body"]}">{esc(project["desc1"])}</text>
    <text x="26" y="122" font-family="{SANS}" font-size="13.5" fill="{t["body"]}">{esc(project["desc2"])}</text>

    <!-- Pills -->
    {''.join(pills_svg)}
  </g>
  <rect x="0.75" y="0.75" width="582.5" height="194.5" rx="16" stroke="{t["border"]}" stroke-width="1.2"/>
</svg>'''


# ---------------------------------------------------------------------------
# 4. Tech Stack Matrix (1200 x 270)
# ---------------------------------------------------------------------------
STACK_ROWS = [
    (
        "BACKEND & LANGUAGES",
        [
            ("Python", "#3572A5"),
            ("TypeScript", "#3178C6"),
            ("JavaScript", "#F1E05A"),
            ("Go", "#00ADD8"),
            ("Rust", "#DEA584"),
            ("FastAPI", "#009688"),
            ("Node.js", "#5FA04E"),
        ],
    ),
    (
        "FRONTEND & INTERFACE",
        [
            ("Next.js", "#10B981"),
            ("React", "#61DAFB"),
            ("Tailwind CSS", "#06B6D4"),
            ("Framer Motion", "#BB4B96"),
            ("HTML5", "#E34C26"),
            ("CSS3", "#663399"),
        ],
    ),
    (
        "DATA & INFRASTRUCTURE",
        [
            ("PostgreSQL", "#4169E1"),
            ("MySQL", "#4479A1"),
            ("Supabase", "#3ECF8E"),
            ("Prisma", "#5A67D8"),
            ("Docker", "#2496ED"),
            ("Linux", "#FCC624"),
            ("Git & GitHub", "#F05032"),
        ],
    ),
]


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


def build_section_header(mode: str, num: str, title: str, right: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="34" viewBox="0 0 1200 34" fill="none" role="img" aria-label="{esc(num)} / {esc(title)}">
  <g>
    <circle cx="8" cy="18" r="3.5" fill="{t["emerald"]}"/>
    <text x="20" y="22" font-family="{MONO}" font-size="11.5" font-weight="600" letter-spacing="1.2" fill="{t["heading"]}">{esc(num)} / {esc(title)}</text>
    <text x="1196" y="22" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="500" letter-spacing="1" fill="{t["muted"]}">{esc(right)}</text>
  </g>
</svg>'''


def build_stack(mode: str) -> str:
    t = THEMES[mode]
    row_svgs = []
    for idx, (label, items) in enumerate(STACK_ROWS):
        row_y = 42 + idx * 73
        text_y = row_y + 41
        chip_y = row_y + 20
        if idx > 0:
            row_svgs.append(f'  <line x1="28" y1="{row_y}" x2="1172" y2="{row_y}" stroke="{t["hairline"]}" stroke-width="1"/>')
        row_svgs.append(
            f'  <text x="32" y="{text_y}" font-family="{MONO}" font-size="10.8" font-weight="600" letter-spacing="0.9" fill="{t["muted"]}">{esc(label)}</text>'
        )
        cx = 258
        for name, color in items:
            w = max(72, int(round(est_text_width(name, 12.8) + 42)))
            row_svgs.append(
                f'  <g transform="translate({cx}, {chip_y})">'
                f'<rect width="{w}" height="34" rx="10" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>'
                f'<circle cx="15" cy="17" r="4.2" fill="{color}"/>'
                f'<text x="27" y="21.5" font-family="{SANS}" font-size="12.8" font-weight="600" fill="{t["chip_text"]}">{esc(name)}</text>'
                f"</g>"
            )
            cx += w + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="270" viewBox="0 0 1200 270" fill="none" role="img" aria-label="Tech Stack and Tooling">
  <g>
    <circle cx="8" cy="18" r="3.5" fill="{t["emerald"]}"/>
    <text x="20" y="22" font-family="{MONO}" font-size="11.5" font-weight="600" letter-spacing="1.2" fill="{t["heading"]}">03 / TECH STACK &amp; TOOLING</text>
    <text x="1196" y="22" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="500" letter-spacing="1" fill="{t["muted"]}">DAILY DRIVERS &amp; PRODUCTION STACK</text>
  </g>
  <rect x="0.75" y="42" width="1198.5" height="220" rx="18" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2"/>
{chr(10).join(row_svgs)}
</svg>'''


# ---------------------------------------------------------------------------
# 5. CTA Pill Buttons (210 x 42)
# ---------------------------------------------------------------------------
def build_cta(kind: str, mode: str) -> str:
    t = THEMES[mode]
    if kind == "site":
        bg = t["cta_primary_bg"]
        fg = t["cta_primary_text"]
        bd = t["cta_primary_border"]
        label = "abolfazlnasiri.com"
        icon = (
            f'<circle cx="12" cy="12" r="7.5" stroke="{fg}" stroke-width="1.6"/>'
            f'<path d="M4.8 12H19.2M12 4.5C14.1 6.7 15.2 9.2 15.2 12C15.2 14.8 14.1 17.3 12 19.5C9.9 17.3 8.8 14.8 8.8 12C8.8 9.2 9.9 6.7 12 4.5Z" stroke="{fg}" stroke-width="1.4"/>'
        )
    else:
        bg = t["cta_sec_bg"]
        fg = t["cta_sec_text"]
        bd = t["cta_sec_border"]
        label = "Explore Repositories"
        icon = (
            f'<path d="M6.5 4.5H17.5C18.3 4.5 19 5.2 19 6V18C19 18.8 18.3 19.5 17.5 19.5H6.5C5.7 19.5 5 18.8 5 18V6C5 5.2 5.7 4.5 6.5 4.5Z" stroke="{fg}" stroke-width="1.6"/>'
            f'<path d="M8.5 9.5H15.5M8.5 13H13.5" stroke="{fg}" stroke-width="1.6" stroke-linecap="round"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="210" height="42" viewBox="0 0 210 42" fill="none" role="img" aria-label="{esc(label)}">
  <rect x="0.75" y="0.75" width="208.5" height="40.5" rx="20.25" fill="{bg}" stroke="{bd}" stroke-width="1.25"/>
  <g transform="translate(18, 9)">{icon}</g>
  <text x="48" y="25.5" font-family="{SANS}" font-size="13" font-weight="650" fill="{fg}">{esc(label)}</text>
</svg>'''


# ---------------------------------------------------------------------------
# 6. Footer (1200 x 180)
# ---------------------------------------------------------------------------
def build_footer(mode: str) -> str:
    t = THEMES[mode]
    uid = f"footer-{mode}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="180" viewBox="0 0 1200 180" fill="none" role="img" aria-label="Learn. Build. Evolve. — Abolfazl Nasiri">
  <defs>
    <clipPath id="{uid}-clip">
      <rect x="0.75" y="0.75" width="1198.5" height="178.5" rx="20"/>
    </clipPath>
    <linearGradient id="{uid}-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["emerald"]}"/>
      <stop offset="50%" stop-color="{t["mint"]}"/>
      <stop offset="100%" stop-color="{t["teal"]}"/>
    </linearGradient>
    <style>
      @keyframes waveShift {{
        0%, 100% {{ transform: translateX(0px); }}
        50% {{ transform: translateX(-28px); }}
      }}
      @keyframes waveShiftB {{
        0%, 100% {{ transform: translateX(-20px); }}
        50% {{ transform: translateX(18px); }}
      }}
      .wave-a {{ animation: waveShift 10s ease-in-out infinite; }}
      .wave-b {{ animation: waveShiftB 13s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#{uid}-clip)">
    <rect width="1200" height="180" fill="{t["bg"]}"/>
    <path class="wave-a" d="M-40 126 C 180 96, 360 156, 620 126 C 880 96, 1040 152, 1280 122 L 1280 190 L -40 190 Z" fill="{t["wave_1"]}"/>
    <path class="wave-b" d="M-60 142 C 200 168, 420 108, 660 138 C 900 168, 1080 112, 1300 140 L 1300 190 L -60 190 Z" fill="{t["wave_2"]}"/>

    <!-- Center divider accents -->
    <line x1="340" y1="68" x2="404" y2="68" stroke="url(#{uid}-grad)" stroke-width="2" stroke-linecap="round"/>
    <line x1="796" y1="68" x2="860" y2="68" stroke="url(#{uid}-grad)" stroke-width="2" stroke-linecap="round"/>

    <!-- Motto -->
    <text x="600" y="76" text-anchor="middle" font-family="{SANS}" font-size="25" font-weight="800" letter-spacing="5" fill="{t["heading"]}">LEARN.  <tspan fill="url(#{uid}-grad)">BUILD.</tspan>  EVOLVE.</text>

    <!-- Signature -->
    <text x="600" y="112" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="500" letter-spacing="0.4" fill="{t["muted"]}">Abolfazl Nasiri  ·  abolfazlnasiri.com  ·  @AbolfazlNasiriDev</text>
  </g>
  <rect x="0.75" y="0.75" width="1198.5" height="178.5" rx="20" stroke="{t["border"]}" stroke-width="1.25"/>
</svg>'''


def main() -> None:
    generated = []
    for mode in ("dark", "light"):
        write_svg(f"hero-{mode}.svg", build_hero(mode))
        generated.append(f"hero-{mode}.svg")

        write_svg(f"craft-{mode}.svg", build_craft(mode))
        generated.append(f"craft-{mode}.svg")

        write_svg(
            f"work-header-{mode}.svg",
            build_section_header(mode, "02", "SELECTED WORK", "SHIPPED PRODUCTS & OPEN SOURCE"),
        )
        generated.append(f"work-header-{mode}.svg")

        for proj in PROJECTS:
            fname = f'project-{proj["slug"]}-{mode}.svg'
            write_svg(fname, build_project_card(proj, mode))
            generated.append(fname)

        write_svg(f"stack-{mode}.svg", build_stack(mode))
        generated.append(f"stack-{mode}.svg")

        for kind in ("site", "repos"):
            fname = f"cta-{kind}-{mode}.svg"
            write_svg(fname, build_cta(kind, mode))
            generated.append(fname)

        write_svg(f"footer-{mode}.svg", build_footer(mode))
        generated.append(f"footer-{mode}.svg")

    print(f"Generated {len(generated)} SVG assets in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
