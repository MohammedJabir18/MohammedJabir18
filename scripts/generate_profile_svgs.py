#!/usr/bin/env python3
"""
v5.0 — Greenara Motion Engine × D3Motion Zero-AI-Slop Architectural SVG Suite
for MohammedJabir18 GitHub Profile README.

Direct Motion Primitives Ported from Mohammed's Greenara Life PWA (`apps/web/src/components/ui/motion.tsx` + `globals.css`):
  1. `OdometerNumber` — Pure-SVG vertical mechanical digit reels (0..9, 620ms, cubic-bezier(0.22, 1, 0.36, 1), 32ms per-digit stagger)
  2. `greenara-stage-from-bottom` & `greenara-heading-right` — Tab-open / route-stage arrival (280-360ms, translate3d + scale(0.994->1))
  3. One-shot `110deg` Greenara Specular Loading Pass — Brief boot shimmer that fades out cleanly at rest (ZERO infinite AI-slop loops)
  4. `SegmentedCapsuleBar` — 20-segment tactile capsule bars cascading at 18ms/capsule over 520ms (Powers · Tech Stack)
  5. `GlassMedallion` — Soft 155deg frosted-rim circular icon jewels + `MiniSparkBars` (5-bar spark indicators with peak highlight)
  6. `live-beacon-ring` — Reserved strictly for ONE live telemetry dot + full `@media (prefers-reduced-motion: reduce)` support

Visual & Strategic Standards:
  - D3Motion Neutral Dark Surfaces (Zero Blue Tint): #09090B canvas, #111114 cards, #18181B tiles, #242429 1px hairlines
  - Locked Semantic Accent Ratio: 40% Signal Red (#F43F5E) / 40% Matrix Green (#22C55E) / 20% Electric Cyan (#38BDF8)
  - Flagship Hierarchy: CUBIX UAE PINT-AE ERP, Greenara Life PWA (612 req/s), InvoiceFlow, BillZen, Spendly, NexApply, Lintel, tabby-mcp-server
"""

import base64
import io
import json
import math
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

# D3Motion Neutral Dark Surfaces (Zero Blue Tint)
BG_APP = "#09090B"
BG_CARD = "#111114"
BG_TILE = "#18181B"
BG_TRACK = "#1F1F24"
BORDER = "#242429"
BORDER_SUB = "#1D1D22"
TXT_PRI = "#FAFAFA"
TXT_SEC = "#A1A1AA"
TXT_MUT = "#71717A"

# Locked Semantic Accents (40% Signal Red / 40% Matrix Green / 20% Electric Cyan)
RED_HI, RED_MD, RED_LO = "#FB7185", "#F43F5E", "#9F1239"
GRN_HI, GRN_MD, GRN_LO = "#4ADE80", "#22C55E", "#166534"
CYN_HI, CYN_MD, CYN_LO = "#7DD3FC", "#38BDF8", "#0369A1"

# Greenara Exact Motion Curves (`globals.css` — Emil Kowalski + d3motion-pro)
EASE_SPRING = "cubic-bezier(0.22, 1, 0.36, 1)"
EASE_OUT = "cubic-bezier(0.23, 1, 0.32, 1)"
EASE_POP = "cubic-bezier(0.34, 1.38, 0.64, 1)"

SANS = "-apple-system, BlinkMacSystemFont, 'Plus Jakarta Sans', 'Inter', 'Segoe UI', sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', Menlo, monospace"

FONT_5X7 = {
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    " ": ["00", "00", "00", "00", "00", "00", "00"],
}

MONTHS_SHORT = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

REDUCED_MOTION_CSS = (
    "@media (prefers-reduced-motion: reduce) { "
    "*, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; } "
    "}"
)


# ---------------------------------------------------------------------------
# GREENARA PURE-SVG MOTION PRIMITIVES
# ---------------------------------------------------------------------------
def odometer_css(prefix: str, step_h: float) -> str:
    """Generates exact browser-universal @keyframes for Greenara OdometerNumber vertical reels (0..9)."""
    lines = []
    for d in range(10):
        ty = -d * step_h
        lines.append(f"@keyframes {prefix}d{d} {{ 0% {{ transform: translateY(0px); }} 100% {{ transform: translateY({ty:.2f}px); }} }}")
        lines.append(f".{prefix}r{d} {{ animation: {prefix}d{d} 620ms {EASE_SPRING} both; }}")
    return "\n      ".join(lines)


def svg_odometer(
    uid: str,
    prefix: str,
    value_str: str,
    x: float,
    baseline_y: float,
    font_size: float,
    fill: str,
    base_delay: float = 0.14,
    anchor: str = "start",
    font_weight: int = 700,
    font_family: str = SANS,
) -> tuple[str, str]:
    """
    Pure-SVG port of Greenara's `OdometerNumber` / `OdometerValue` (`motion.tsx` lines 390-540).
    Returns `(defs_clip_xml, elements_xml)`. Every numeric digit rolls smoothly from 0 to target
    inside a tight clip viewport with 32ms per-digit stagger and tabular spacing, settling rock-solid.
    """
    step_h = round(font_size * 1.24, 2)
    digit_w = round(font_size * 0.62, 2)
    char_w = round(font_size * 0.56, 2)
    widths = [digit_w if ch.isdigit() else (font_size * 0.80 if ch == "%" else char_w) for ch in value_str]
    total_w = sum(widths)

    if anchor == "middle":
        cur_x = x - total_w / 2.0
    elif anchor == "end":
        cur_x = x - total_w
    else:
        cur_x = x

    clip_top = baseline_y - font_size * 0.92
    clip_id = f"odoClip_{uid}"
    defs_xml = f'<clipPath id="{clip_id}"><rect x="{cur_x - 2:.1f}" y="{clip_top:.1f}" width="{total_w + 4:.1f}" height="{step_h:.1f}"/></clipPath>'

    parts = [f'<g clip-path="url(#{clip_id})">']
    d_idx = 0
    for ch, cw in zip(value_str, widths):
        cx = cur_x + cw / 2.0
        if ch.isdigit():
            digit = int(ch)
            delay = base_delay + min(d_idx * 0.032, 0.18)
            d_idx += 1
            reel_digits = "".join(
                f'<text x="{cx:.1f}" y="{baseline_y + n * step_h:.1f}" text-anchor="middle" '
                f'font-family="{font_family}" font-size="{font_size}" font-weight="{font_weight}" fill="{fill}">{n}</text>'
                for n in range(10)
            )
            parts.append(f'<g class="{prefix}r{digit}" style="animation-delay:{delay:.3f}s">{reel_digits}</g>')
        else:
            parts.append(
                f'<text x="{cx:.1f}" y="{baseline_y:.1f}" text-anchor="middle" '
                f'font-family="{font_family}" font-size="{font_size}" font-weight="{font_weight}" fill="{fill}">{escape(ch)}</text>'
            )
        cur_x += cw
    parts.append("</g>")
    return defs_xml, "".join(parts)


def svg_glass_medallion(uid: str, cx: float, cy: float, r: float, accent: str, icon_inner: str) -> tuple[str, str]:
    """Pure-SVG port of Greenara's frosted circular `GlassMedallion` (`motion.tsx` lines 1130-1190)."""
    pool_id = f"gmPool_{uid}"
    rim_id = f"gmRim_{uid}"
    defs = (
        f'<radialGradient id="{pool_id}" cx="64%" cy="72%" r="75%">'
        f'<stop offset="0%" stop-color="{accent}" stop-opacity="0.30"/>'
        f'<stop offset="60%" stop-color="{accent}" stop-opacity="0.11"/>'
        f'<stop offset="100%" stop-color="#27272A" stop-opacity="0.45"/>'
        f'</radialGradient>'
        f'<linearGradient id="{rim_id}" x1="15%" y1="0%" x2="85%" y2="100%">'
        f'<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.22"/>'
        f'<stop offset="45%" stop-color="{accent}" stop-opacity="0.20"/>'
        f'<stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.06"/>'
        f'</linearGradient>'
    )
    body = (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{pool_id})" stroke="url(#{rim_id})" stroke-width="1.1"/>'
        f'{icon_inner}'
    )
    return defs, body


def svg_mini_spark_bars(x: float, bottom_y: float, values: list[int], accent: str, base_delay: float) -> str:
    """Pure-SVG port of Greenara's `MiniSparkBars` (`command-kpi-row.tsx` lines 25-56): 5 rounded vertical pills with peak highlight."""
    max_v = max(values) or 1
    out = []
    for idx, v in enumerate(values[:5]):
        bx = x + idx * 9.0
        bh = max(7.0, round((v / max_v) * 28.0, 1))
        by = bottom_y - bh
        is_peak = v == max_v
        col = accent if is_peak else "#2B2B33"
        dly = base_delay + idx * 0.045
        out.append(
            f'<g class="spark-rise" style="transform-origin:{bx + 3:.1f}px {bottom_y:.1f}px;animation-delay:{dly:.3f}s">'
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="5.5" height="{bh:.1f}" rx="2.75" fill="{col}"/>'
            f'</g>'
        )
    return "".join(out)


def svg_boot_shimmer_defs(uid: str) -> str:
    """One-shot Greenara `110deg` diagonal specular boot shimmer (plays ONCE on arrival, fades to 0 at rest)."""
    return (
        f'<linearGradient id="bootShim_{uid}" x1="0%" y1="0%" x2="100%" y2="28%">'
        f'<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>'
        f'<stop offset="48%" stop-color="#FFFFFF" stop-opacity="0.06"/>'
        f'<stop offset="52%" stop-color="#FFFFFF" stop-opacity="0.08"/>'
        f'<stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>'
        f'</linearGradient>'
    )


def load_github_data(json_path: Path | None = None) -> dict:
    if json_path and json_path.exists():
        return json.loads(json_path.read_text(encoding="utf-8"))["data"]["user"]
    query = """
    {
      user(login: "MohammedJabir18") {
        name
        followers { totalCount }
        repositories(privacy: PUBLIC, isFork: false, first: 50) {
          totalCount
          nodes { name stargazerCount }
        }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          contributionCalendar {
            totalContributions
            weeks { contributionDays { date contributionCount weekday } }
          }
        }
      }
    }
    """
    out = subprocess.check_output(["gh", "api", "graphql", "-f", f"query={query}"], text=True)
    return json.loads(out)["data"]["user"]


def compute_metrics(user: dict) -> dict:
    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    last90 = days[-90:]

    longest = cur = 0
    longest_start = longest_end = cur_start = ""
    for d in days:
        if d["contributionCount"] > 0:
            if cur == 0:
                cur_start = d["date"]
            cur += 1
            if cur > longest:
                longest = cur
                longest_start = cur_start
                longest_end = d["date"]
        else:
            cur = 0

    best = max(days, key=lambda d: d["contributionCount"])
    best_m = MONTHS_SHORT[int(best["date"][5:7])]
    best_d = int(best["date"][8:10])
    return {
        "total_year": cal["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "repos": user["repositories"]["totalCount"],
        "active_year": sum(1 for d in days if d["contributionCount"] > 0),
        "last90_total": sum(d["contributionCount"] for d in last90),
        "last90_active": sum(1 for d in last90 if d["contributionCount"] > 0),
        "best_count": best["contributionCount"],
        "best_date": best["date"],
        "best_label": f"{best_m} {best_d}",
        "longest_streak": longest,
        "longest_range": f"{MONTHS_SHORT[int(longest_start[5:7])]} {int(longest_start[8:10])} – {MONTHS_SHORT[int(longest_end[5:7])]} {int(longest_end[8:10])}" if longest_start else "",
        "weeks": weeks,
        "days": days,
        "last90": last90,
    }


def load_portrait_bw_data_uri(portrait_path: Path) -> str:
    im = Image.open(portrait_path).convert("RGB")
    w, h = im.size
    side = min(w, h)
    left = (w - side) // 2
    top = max(0, int((h - side) * 0.10))
    im = im.crop((left, top, left + side, top + side)).resize((620, 620), Image.Resampling.LANCZOS)
    gray = ImageOps.grayscale(im)
    gray = ImageEnhance.Contrast(gray).enhance(1.34)
    gray = ImageEnhance.Brightness(gray).enhance(1.04)
    tinted = ImageOps.colorize(gray, black="#09090B", mid="#6E6E76", white="#F4F4F5")
    buf = io.BytesIO()
    tinted.save(buf, format="JPEG", quality=85, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def render_full_github_avatar_matrix(avatar_path: Path, grid_n: int = 48) -> str:
    im = Image.open(avatar_path).convert("RGB")
    w, h = im.size
    side = min(w, h)
    left, top = (w - side) // 2, (h - side) // 2
    full_sq = im.crop((left, top, left + side, top + side))
    hi = full_sq.resize((grid_n * 4, grid_n * 4), Image.Resampling.LANCZOS)
    hi = hi.filter(ImageFilter.UnsharpMask(radius=1.1, percent=125, threshold=2))
    hi = ImageEnhance.Contrast(hi).enhance(1.08)
    hi = ImageEnhance.Color(hi).enhance(1.03)
    small = hi.resize((grid_n, grid_n), Image.Resampling.LANCZOS)
    px = small.load()

    pitch = 10
    size = grid_n * pitch
    canvas = Image.new("RGB", (size, size), (14, 14, 17))
    draw = ImageDraw.Draw(canvas)
    for y in range(grid_n):
        for x in range(grid_n):
            r, g, b = px[x, y]
            x0, y0 = x * pitch + 1, y * pitch + 1
            draw.rounded_rectangle([x0, y0, x0 + 7, y0 + 7], radius=1.6, fill=(r, g, b))

    buf = io.BytesIO()
    canvas.save(buf, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


# ---------------------------------------------------------------------------
# 01. EDITORIAL PORTRAIT HERO (Greenara Stage Arrival + Flagship Systems)
# ---------------------------------------------------------------------------
def build_hero_editorial_portrait(portrait_path: Path) -> str:
    portrait_uri = load_portrait_bw_data_uri(portrait_path)
    ticker = (
        "SELF-HOSTED N8N   ·   CUBIX UAE PINT-AE ERP   ·   GREENARA FIELD PWA (612 REQ/S)   ·   "
        "INVOICEFLOW   ·   BILLZEN   ·   SPENDLY   ·   TABBY MCP SERVER   ·   PYTHON OOP &amp; APIS   ·   "
        "HTML5 / CSS3   ·   COOLIFY VPS   ·   CLOUDFLARE EDGE   ·   DUBAI / ABU DHABI UAE 2027   ·   "
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="520" viewBox="0 0 1200 520" role="img" aria-label="Mohammed Jabir — AI-Native Builder Editorial Hero">
  <defs>
    <linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F0F12" stop-opacity="1"/>
      <stop offset="48%" stop-color="#0F0F12" stop-opacity="0.97"/>
      <stop offset="72%" stop-color="#0F0F12" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#0F0F12" stop-opacity="0.06"/>
    </linearGradient>
    <linearGradient id="fadeB" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0F0F12" stop-opacity="0.16"/>
      <stop offset="72%" stop-color="#0F0F12" stop-opacity="0"/>
      <stop offset="100%" stop-color="#0F0F12" stop-opacity="0.96"/>
    </linearGradient>
    {svg_boot_shimmer_defs("hero")}
    <clipPath id="heroClip"><rect width="1200" height="520" rx="20"/></clipPath>
    <clipPath id="tickClip"><rect x="0" y="468" width="1200" height="52"/></clipPath>
    <style>
      .mono {{ font-family: {MONO}; font-size: 11.5px; letter-spacing: 0.14em; }}
      .name {{ font-family: {SANS}; font-size: 86px; font-weight: 800; letter-spacing: -0.035em; fill: {TXT_PRI}; }}
      .role {{ font-family: {SANS}; font-size: 27px; font-weight: 500; letter-spacing: -0.015em; fill: #D4D4D8; }}
      .pill-t {{ font-family: {SANS}; font-size: 12.5px; font-weight: 500; fill: {TXT_PRI}; }}
      .tick {{ font-family: {MONO}; font-size: 12px; font-weight: 500; letter-spacing: 0.13em; fill: {TXT_SEC}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(14px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes headRight {{ 0% {{ opacity: 0; transform: translateX(10px); }} 100% {{ opacity: 1; transform: translateX(0px); }} }}
      @keyframes beaconRing {{ 0% {{ transform: scale(1); opacity: 0.58; }} 75%, 100% {{ transform: scale(2.25); opacity: 0; }} }}
      @keyframes bootSweep {{ 0% {{ transform: translateX(-100%); opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX(120%); opacity: 0; }} }}
      @keyframes glide {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(-1820px); }} }}
      .stage {{ transform-box: fill-box; transform-origin: center; animation: stageUp 340ms {EASE_SPRING} both; }}
      .h1 {{ animation: headRight 280ms {EASE_SPRING} 0.08s both; }}
      .h2 {{ animation: stageUp 360ms {EASE_SPRING} 0.14s both; }}
      .h3 {{ animation: stageUp 340ms {EASE_SPRING} 0.24s both; }}
      .beacon {{ transform-box: fill-box; transform-origin: center; animation: beaconRing 2.4s {EASE_OUT} infinite; }}
      .b-shim {{ animation: bootSweep 850ms {EASE_OUT} 0.05s both; }}
      .track {{ animation: glide 42s linear infinite; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g class="stage" clip-path="url(#heroClip)">
    <rect width="1200" height="520" fill="#0F0F12"/>
    <image href="{portrait_uri}" x="560" y="0" width="640" height="476" preserveAspectRatio="xMidYMin slice"/>
    <rect width="1200" height="476" fill="url(#fadeL)"/>
    <rect width="1200" height="476" fill="url(#fadeB)"/>
    <rect width="700" height="468" fill="url(#bootShim_hero)" class="b-shim"/>

    <text x="48" y="42" class="mono" fill="{TXT_SEC}">@MOHAMMEDJABIR18</text>
    <text x="530" y="42" class="mono" fill="{TXT_MUT}">PORTFOLIO · 2027</text>
    <text x="1152" y="42" text-anchor="end" class="mono" fill="{TXT_SEC}">KERALA, INDIA → DUBAI / ABU DHABI</text>
    <line x1="48" y1="62" x2="1152" y2="62" stroke="{BORDER_SUB}" stroke-width="1"/>

    <!-- Single Greenara Live Beacon Ring (Strictly Reserved for Live Status) -->
    <g class="h1">
      <rect x="48" y="96" width="326" height="32" rx="16" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="68" cy="112" r="4" fill="none" stroke="{GRN_MD}" stroke-width="1.4" class="beacon"/>
      <circle cx="68" cy="112" r="3.6" fill="{GRN_MD}"/>
      <text x="82" y="116" class="pill-t">Available Immediately · Remote &amp; UAE</text>
    </g>

    <g class="h2">
      <text x="44" y="220" class="name">Mohammed</text>
      <text x="44" y="304" class="name">Jabir</text>
      <circle cx="268" cy="296" r="7" fill="{RED_MD}"/>
    </g>

    <!-- Flagship Systems Strip (Zero BitBond Over-Indexing) -->
    <g class="h3">
      <text x="48" y="356" class="role">AI-Native Builder &amp; Workflow Automation Specialist</text>
      <rect x="48" y="384" width="160" height="34" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="64" cy="401" r="3.5" fill="{GRN_MD}"/>
      <text x="76" y="405" class="pill-t">mohammedjabir.me</text>

      <rect x="220" y="384" width="218" height="34" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="236" cy="401" r="3.5" fill="{RED_MD}"/>
      <text x="248" y="405" class="pill-t">CUBIX · Greenara · BillZen</text>

      <rect x="450" y="384" width="174" height="34" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="466" cy="401" r="3.5" fill="{CYN_MD}"/>
      <text x="478" y="405" class="pill-t">n8n · MCP · Coolify</text>
    </g>

    <rect x="0" y="468" width="1200" height="52" fill="{BG_CARD}"/>
    <line x1="0" y1="468" x2="1200" y2="468" stroke="{BORDER}" stroke-width="1"/>
    <rect x="0" y="518" width="480" height="2" fill="{RED_MD}" fill-opacity="0.75"/>
    <rect x="480" y="518" width="480" height="2" fill="{GRN_MD}" fill-opacity="0.75"/>
    <rect x="960" y="518" width="240" height="2" fill="{CYN_MD}" fill-opacity="0.75"/>
    <g clip-path="url(#tickClip)">
      <g class="track"><text x="0" y="499" class="tick">{ticker}{ticker}</text></g>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="1199" height="519" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 02. FULL GITHUB AVATAR + GREENARA ODOMETER KPIs + GLASS MEDALLIONS + MINI SPARK BARS
# ---------------------------------------------------------------------------
def build_pixel_identity_hero(avatar_path: Path, m: dict) -> str:
    avatar_uri = render_full_github_avatar_matrix(avatar_path, grid_n=48)

    wm_rects = []
    wx, wy = 282.0, 58.0
    sq, sgap = 6.0, 1.8
    step_w = sq + sgap
    text = "MOHAMMED JABIR"
    for idx_ch, ch in enumerate(text):
        glyph = FONT_5X7[ch]
        w_cols = len(glyph[0])
        is_second = idx_ch >= 9
        for r, row in enumerate(glyph):
            for c, bit in enumerate(row):
                if bit == "1":
                    x = wx + c * step_w
                    y = wy + r * step_w
                    fill = (GRN_HI if r <= 2 else GRN_MD) if not is_second else (RED_HI if r <= 2 else RED_MD)
                    wm_rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{sq}" height="{sq}" rx="1.4" fill="{fill}"/>')
        wx += (w_cols + 1) * step_w

    # Greenara OdometerNumber reels for the 3 Bento KPI cards (20px)
    c1_d, c1_el = svg_odometer("k1", "id_", str(m["total_year"]), 340, 214, 20, TXT_PRI, base_delay=0.22)
    c2_d, c2_el = svg_odometer("k2", "id_", str(m["repos"]), 634, 214, 20, TXT_PRI, base_delay=0.30)
    c3_d, c3_el = svg_odometer("k3", "id_", f'{m["longest_streak"]}d', 928, 214, 20, TXT_PRI, base_delay=0.38)

    # Greenara GlassMedallion frosted circular jewels
    m1_d, m1_el = svg_glass_medallion("gm1", 310, 214, 16, GRN_MD, f'<polyline points="303,217 308,211 312,215 317,209" fill="none" stroke="{GRN_HI}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    m2_d, m2_el = svg_glass_medallion("gm2", 604, 214, 16, RED_MD, f'<rect x="598" y="208" width="12" height="12" rx="2.5" fill="none" stroke="{RED_HI}" stroke-width="1.7"/><line x1="601" y1="214" x2="607" y2="214" stroke="{RED_HI}" stroke-width="1.5" stroke-linecap="round"/>')
    m3_d, m3_el = svg_glass_medallion("gm3", 898, 214, 16, CYN_MD, f'<path d="M 898 206 L 894 214 L 899 214 L 897 222 L 903 213 L 898 213 Z" fill="none" stroke="{CYN_HI}" stroke-width="1.5" stroke-linejoin="round"/>')

    # Greenara MiniSparkBars (5 vertical rounded bars, peak highlighted)
    sp1 = svg_mini_spark_bars(504, 229, [26, 48, 38, 82, 64], GRN_MD, 0.28)
    sp2 = svg_mini_spark_bars(798, 229, [30, 42, 68, 52, 85], RED_MD, 0.36)
    sp3 = svg_mini_spark_bars(1118, 229, [22, 36, 94, 54, 46], CYN_MD, 0.44)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="264" viewBox="0 0 1200 264" role="img" aria-label="Mohammed Jabir — Full GitHub Avatar Identity Bento">
  <defs>
    <clipPath id="avClip"><rect x="22" y="22" width="220" height="220" rx="12"/></clipPath>
    <clipPath id="idClip"><rect width="1200" height="264" rx="20"/></clipPath>
    {svg_boot_shimmer_defs("id")}
    {c1_d}{c2_d}{c3_d}{m1_d}{m2_d}{m3_d}
    <style>
      .mono {{ font-family: {MONO}; font-size: 11.5px; }}
      .sub {{ font-family: {SANS}; font-size: 16.5px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .meta {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_SEC}; }}
      .kpi-l {{ font-family: {SANS}; font-size: 11.5px; fill: {TXT_MUT}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(14px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes headRight {{ 0% {{ opacity: 0; transform: translateX(10px); }} 100% {{ opacity: 1; transform: translateX(0px); }} }}
      @keyframes sparkUp {{ 0% {{ transform: scaleY(0); }} 100% {{ transform: scaleY(1); }} }}
      @keyframes bootSweep {{ 0% {{ transform: translateX(-100%); opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX(140%); opacity: 0; }} }}
      .stage {{ transform-box: fill-box; transform-origin: center; animation: stageUp 320ms {EASE_SPRING} 0.04s both; }}
      .hr {{ animation: headRight 260ms {EASE_SPRING} 0.12s both; }}
      .spark-rise {{ animation: sparkUp 520ms {EASE_SPRING} both; }}
      .b-shim {{ animation: bootSweep 800ms {EASE_OUT} 0.06s both; }}
      {odometer_css("id_", 24.8)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g class="stage" clip-path="url(#idClip)">
    <rect width="1200" height="264" fill="{BG_CARD}"/>
    <rect width="600" height="264" fill="url(#bootShim_id)" class="b-shim"/>

    <rect x="21" y="21" width="222" height="222" rx="13" fill="{BG_APP}" stroke="{BORDER}" stroke-width="1"/>
    <g clip-path="url(#avClip)">
      <image href="{avatar_uri}" x="22" y="22" width="220" height="220" image-rendering="pixelated"/>
    </g>

    <g class="hr">
      <text x="282" y="40" class="mono" fill="{CYN_MD}">~/mohammedjabir18</text>
      <text x="424" y="40" class="mono" fill="{TXT_MUT}">·  48×48 full github avatar</text>
      {''.join(wm_rects)}
      <text x="282" y="140" class="sub">AI-Native Builder &amp; Workflow Automation Specialist</text>
      <text x="282" y="162" class="meta">Self-Hosted n8n · AI Agents · MCP · Python &amp; HTML/CSS · Coolify VPS &amp; Cloudflare</text>
    </g>

    <!-- 3 Greenara-Engineered Bento KPI Tiles (GlassMedallion + OdometerNumber + MiniSparkBars) -->
    <rect x="282" y="184" width="278" height="58" rx="12" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>
    {m1_el}
    {c1_el}
    <text x="340" y="232" class="kpi-l">contributions · 12m</text>
    {sp1}

    <rect x="576" y="184" width="278" height="58" rx="12" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>
    {m2_el}
    {c2_el}
    <text x="634" y="232" class="kpi-l">public repositories</text>
    {sp2}

    <rect x="870" y="184" width="306" height="58" rx="12" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>
    {m3_el}
    {c3_el}
    <text x="928" y="232" class="kpi-l">streak · peak {m["best_count"]}/day</text>
    {sp3}
  </g>
  <rect x="0.5" y="0.5" width="1199" height="263" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 03. ABOUT · GIT LOG (Greenara Directional Stage Rows + Real Flagship Hierarchy)
# ---------------------------------------------------------------------------
def build_about_gitlog(m: dict) -> str:
    commits = [
        ("a1e086d", "HEAD → main", "AI-Native Builder & Workflow Automation Specialist · n8n, AI Agents, MCP", "now", GRN_MD, True),
        ("9bd2c18", "flagships", "Built CUBIX UAE PINT-AE ERP, Greenara Field PWA (612 req/s) & NexApply UAE OS", "production", RED_MD, False),
        ("6d219dc", "coolify-vps", "Deployed self-hosted n8n + PostgreSQL + Instance-Level MCP behind Cloudflare SSL", "live", CYN_MD, False),
        ("5ce00f7", "open-source", "Shipped InvoiceFlow, BillZen, Spendly GCC Cashbooks & tabby-mcp-server (MIT)", "UAE / GCC", GRN_MD, False),
        ("1b5991b", "telemetry", f'{m["total_year"]} contributions · {m["longest_streak"]}-day streak · peak {m["best_count"]}/day ({m["best_label"]})', "12 months", RED_MD, False),
        ("83e0be1", "init", "Python OOP & HTML/CSS foundations · Available immediately (Remote / UAE)", "UAE 2027", CYN_MD, False),
    ]
    rows = []
    for i, (sha, tag, msg, when, col, active) in enumerate(commits):
        y = 104 + i * 32
        delay = 0.08 + i * 0.055
        bg = f'<rect x="66" y="{y - 18}" width="1104" height="28" rx="8" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>' if active else ""
        rows.append(
            f'<g class="row" style="animation-delay:{delay:.3f}s">'
            f'{bg}'
            f'<circle cx="46" cy="{y - 4}" r="4.5" fill="{col}" stroke="{BG_CARD}" stroke-width="2.2"/>'
            f'<text x="78" y="{y}" class="mono" fill="{TXT_MUT}">{sha}</text>'
            f'<rect x="148" y="{y - 13}" width="104" height="19" rx="6" fill="{col}" fill-opacity="0.13"/>'
            f'<text x="200" y="{y - 0.5}" text-anchor="middle" class="tag" style="fill:{col}">{escape(tag)}</text>'
            f'<text x="268" y="{y}" class="msg">{escape(msg)}</text>'
            f'<text x="1156" y="{y}" text-anchor="end" class="mono" fill="{TXT_MUT}">{escape(when)}</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="298" viewBox="0 0 1200 298" role="img" aria-label="About Mohammed Jabir — Git Log Timeline">
  <defs>
    <clipPath id="abClip"><rect width="1200" height="298" rx="20"/></clipPath>
    {svg_boot_shimmer_defs("ab")}
    <style>
      .title {{ font-family: {SANS}; font-size: 15px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .mono {{ font-family: {MONO}; font-size: 12px; font-variant-numeric: tabular-nums; }}
      .tag {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; }}
      .msg {{ font-family: {SANS}; font-size: 13px; fill: #E4E4E7; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(12px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes rowFromRight {{ 0% {{ opacity: 0; transform: translateX(14px); }} 100% {{ opacity: 1; transform: translateX(0px); }} }}
      @keyframes railDraw {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      @keyframes bootSweep {{ 0% {{ transform: translateX(-100%); opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX(140%); opacity: 0; }} }}
      .stage {{ transform-box: fill-box; transform-origin: center; animation: stageUp 300ms {EASE_SPRING} both; }}
      .row {{ animation: rowFromRight 280ms {EASE_SPRING} both; }}
      .rail {{ stroke-dasharray: 1; stroke-dashoffset: 1; animation: railDraw 650ms {EASE_SPRING} 0.08s forwards; }}
      .b-shim {{ animation: bootSweep 780ms {EASE_OUT} 0.05s both; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g class="stage" clip-path="url(#abClip)">
    <rect width="1200" height="298" fill="{BG_CARD}"/>
    <rect width="580" height="298" fill="url(#bootShim_ab)" class="b-shim"/>
    <text x="34" y="38" class="title">About</text>
    <text x="88" y="38" class="mono" fill="{TXT_MUT}">git log --graph --oneline</text>
    <text x="1156" y="38" text-anchor="end" class="mono" fill="{TXT_MUT}">6 milestones</text>
    <line x1="34" y1="56" x2="1166" y2="56" stroke="{BORDER_SUB}" stroke-width="1"/>
    <path pathLength="1" d="M 46 98 L 46 264" stroke="#2E2E35" stroke-width="1.6" fill="none" class="rail"/>
    {''.join(rows)}
  </g>
  <rect x="0.5" y="0.5" width="1199" height="297" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 04. POWERS · TECH STACK (Greenara SegmentedCapsuleBar + OdometerNumber + GlassMedallion)
# ---------------------------------------------------------------------------
def build_powers_tech_stack() -> str:
    powers = [
        ("n8n & AI Agents", "Workflow orchestration & guardrails", 92, GRN_MD, "N8N"),
        ("MCP & Webhooks", "Model Context Protocol & API bridges", 88, RED_MD, "MCP"),
        ("Coolify & Cloudflare", "Self-hosted VPS, Docker & edge DNS", 86, CYN_MD, "OPS"),
        ("HTML5 / CSS3 & UI", "Responsive editorial web systems", 84, RED_HI, "WEB"),
        ("AI-Assisted JS / TS", "Spec-driven Next.js & tooling builds", 82, GRN_HI, "TS"),
        ("Python (OOP & APIs)", "Core scripting, data & automation", 78, CYN_HI, "PY"),
    ]

    bar_x = 398.0
    bar_max_w = 682.0
    n_caps = 20
    cap_gap = 5.0
    cap_w = (bar_max_w - (n_caps - 1) * cap_gap) / n_caps  # 29.35px crisp capsules

    extra_defs = []
    rows_svg = []
    for i, (name, sub, pct, col, code) in enumerate(powers):
        ry = 104 + i * 50
        row_delay = 0.08 + i * 0.06
        cx, cy = 53.0, ry

        if code == "N8N":
            ico = (
                f'<circle cx="{cx - 6}" cy="{cy}" r="2.5" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<circle cx="{cx + 6}" cy="{cy - 5}" r="2.5" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<circle cx="{cx + 6}" cy="{cy + 5}" r="2.5" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<path d="M {cx - 3.5} {cy} C {cx} {cy}, {cx} {cy - 5}, {cx + 3.5} {cy - 5} '
                f'M {cx - 3.5} {cy} C {cx} {cy}, {cx} {cy + 5}, {cx + 3.5} {cy + 5}" '
                f'fill="none" stroke="{col}" stroke-width="1.6" stroke-linecap="round"/>'
            )
        elif code == "MCP":
            ico = (
                f'<circle cx="{cx}" cy="{cy}" r="4.2" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<path d="M {cx - 8} {cy} L {cx - 4.5} {cy} M {cx + 4.5} {cy} L {cx + 8} {cy} '
                f'M {cx} {cy - 8} L {cx} {cy - 4.5} M {cx} {cy + 4.5} L {cx} {cy + 8}" '
                f'stroke="{col}" stroke-width="1.7" stroke-linecap="round"/>'
            )
        elif code == "OPS":
            ico = (
                f'<rect x="{cx - 7.5}" y="{cy - 6.5}" width="15" height="5.2" rx="1.8" fill="none" stroke="{col}" stroke-width="1.6"/>'
                f'<rect x="{cx - 7.5}" y="{cy + 1.3}" width="15" height="5.2" rx="1.8" fill="none" stroke="{col}" stroke-width="1.6"/>'
                f'<circle cx="{cx - 4.2}" cy="{cy - 3.9}" r="1" fill="{col}"/>'
                f'<circle cx="{cx - 4.2}" cy="{cy + 3.9}" r="1" fill="{col}"/>'
            )
        elif code == "WEB":
            ico = (
                f'<path d="M {cx - 4} {cy - 4.5} L {cx - 8} {cy} L {cx - 4} {cy + 4.5} '
                f'M {cx + 4} {cy - 4.5} L {cx + 8} {cy} L {cx + 4} {cy + 4.5} '
                f'M {cx + 1.5} {cy - 5.5} L {cx - 1.5} {cy + 5.5}" '
                f'fill="none" stroke="{col}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        else:
            ico = f'<text x="{cx}" y="{cy + 4.2}" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{col}">{code}</text>'

        md_def, md_el = svg_glass_medallion(f"pw{i}", cx, cy, 17, col, ico)
        extra_defs.append(md_def)

        # Greenara 20-segment `SegmentedCapsuleBar` cascading at 18ms/capsule over 520ms
        caps = []
        pct_per_cap = 100.0 / n_caps  # 5% per capsule
        for c_idx in range(n_caps):
            seg_start = c_idx * pct_per_cap
            fill_frac = max(0.0, min(1.0, (pct - seg_start) / pct_per_cap))
            sx = bar_x + c_idx * (cap_w + cap_gap)
            sy = ry - 4.5
            caps.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{cap_w:.1f}" height="9" rx="4.5" fill="{BG_TRACK}"/>')
            if fill_frac > 0:
                fw = cap_w * fill_frac
                c_dly = row_delay + 0.08 + c_idx * 0.018
                caps.append(
                    f'<g class="cap-fill" style="transform-origin:{sx:.1f}px {ry:.1f}px;animation-delay:{c_dly:.3f}s">'
                    f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{fw:.1f}" height="9" rx="4.5" fill="{col}"/>'
                    f'</g>'
                )

        # Greenara OdometerNumber for percentage readout
        odo_def, odo_el = svg_odometer(f"pw_{i}", "pw_", f"{pct}%", 1158, ry + 5, 14, "#E4E4E7", base_delay=row_delay + 0.16, anchor="end", font_weight=600)
        extra_defs.append(odo_def)

        rows_svg.append(
            f'<g class="prow" style="animation-delay:{row_delay:.3f}s">'
            f'  {md_el}'
            f'  <text x="86" y="{ry - 1}" class="skill">{escape(name)}</text>'
            f'  <text x="86" y="{ry + 14}" class="sub">{escape(sub)}</text>'
            f'  {"".join(caps)}'
            f'  {odo_el}'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="408" viewBox="0 0 1200 408" role="img" aria-label="Powers — Mohammed Jabir Core Tech Stack">
  <defs>
    <clipPath id="pwClip"><rect width="1200" height="408" rx="20"/></clipPath>
    {svg_boot_shimmer_defs("pw")}
    {''.join(extra_defs)}
    <style>
      .eyebrow {{ font-family: {MONO}; font-size: 11.5px; font-weight: 600; letter-spacing: 0.16em; fill: {TXT_SEC}; }}
      .meta {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_MUT}; }}
      .skill {{ font-family: {SANS}; font-size: 14.5px; font-weight: 600; fill: {TXT_PRI}; }}
      .sub {{ font-family: {SANS}; font-size: 11.5px; fill: {TXT_MUT}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(14px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes rowIn {{ 0% {{ opacity: 0; transform: translateY(8px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      @keyframes capSettle {{ 0% {{ transform: scaleX(0); }} 100% {{ transform: scaleX(1); }} }}
      @keyframes bootSweep {{ 0% {{ transform: translateX(-100%); opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX(140%); opacity: 0; }} }}
      .stage {{ transform-box: fill-box; transform-origin: center; animation: stageUp 320ms {EASE_SPRING} both; }}
      .prow {{ animation: rowIn 300ms {EASE_SPRING} both; }}
      .cap-fill {{ animation: capSettle 520ms {EASE_SPRING} both; }}
      .b-shim {{ animation: bootSweep 820ms {EASE_OUT} 0.05s both; }}
      {odometer_css("pw_", 17.36)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g class="stage" clip-path="url(#pwClip)">
    <rect width="1200" height="408" fill="{BG_CARD}"/>
    <rect width="600" height="408" fill="url(#bootShim_pw)" class="b-shim"/>
    <text x="36" y="42" class="eyebrow">POWERS · TECH STACK</text>
    <text x="1158" y="42" text-anchor="end" class="meta">20-segment capsule telemetry</text>
    <line x1="36" y1="62" x2="1164" y2="62" stroke="{BORDER_SUB}" stroke-width="1"/>
    {''.join(rows_svg)}
  </g>
  <rect x="0.5" y="0.5" width="1199" height="407" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 05. STATS PILL BARS (Greenara Odometer + Spring Bars) + CLEAN 10x10 WAFFLE
# ---------------------------------------------------------------------------
def build_stats_and_waffle(m: dict) -> str:
    bars = [
        ("Commits", m["commits"], 0.80, GRN_MD),
        ("90d Output", m["last90_total"], 0.94, RED_MD),
        ("Peak Day", m["best_count"], 0.58, CYN_MD),
        ("Streak", m["longest_streak"], 0.48, GRN_MD),
        ("Repos", m["repos"], 0.34, RED_MD),
    ]
    bar_svg = []
    odo_defs = []
    base_y, max_h = 248.0, 144.0
    for bi, (label, val, frac, col) in enumerate(bars):
        bx = 64 + bi * 102
        bh = max_h * frac
        by = base_y - bh
        delay = 0.08 + bi * 0.065
        od_d, od_el = svg_odometer(f"st_{bi}", "st_", str(val), bx + 18, by - 10, 14, TXT_PRI, base_delay=delay + 0.12, anchor="middle", font_weight=700)
        odo_defs.append(od_d)
        bar_svg.append(
            f'<rect x="{bx}" y="{base_y - max_h:.0f}" width="36" height="{max_h:.0f}" rx="10" fill="{BG_TILE}"/>'
            f'<g class="bar-rise" style="transform-origin:{bx + 18}px {base_y}px;animation-delay:{delay:.3f}s">'
            f'  <rect x="{bx}" y="{by:.1f}" width="36" height="{bh:.1f}" rx="10" fill="{col}"/>'
            f'</g>'
            f'{od_el}'
            f'<text x="{bx + 18}" y="272" text-anchor="middle" class="lbl">{label}</text>'
        )

    slices = [
        ("n8n & AI Agents", 26, GRN_MD),
        ("MCP & Webhooks", 24, RED_MD),
        ("Python (OOP & APIs)", 20, CYN_MD),
        ("HTML5 / CSS3 & Web", 16, RED_HI),
        ("Coolify & Cloudflare", 14, GRN_HI),
    ]
    cell_colors = []
    for _, count, col in slices:
        cell_colors.extend([col] * count)

    waffle_rects = []
    wx0, wy0 = 646, 86
    for i, col in enumerate(cell_colors):
        r, c = divmod(i, 10)
        waffle_rects.append(f'<rect x="{wx0 + c * 18}" y="{wy0 + r * 18}" width="13.5" height="13.5" rx="3" fill="{col}"/>')

    legend_svg = []
    for si, (name, pct, col) in enumerate(slices):
        ly = 108 + si * 33
        legend_svg.append(
            f'<rect x="854" y="{ly - 9}" width="10" height="10" rx="3" fill="{col}"/>'
            f'<text x="874" y="{ly}" class="leg">{escape(name)}</text>'
            f'<text x="1160" y="{ly}" text-anchor="end" class="pct">{pct}%</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="316" viewBox="0 0 1200 316" role="img" aria-label="Mohammed Jabir — Output Metrics and Core Allocation Matrix">
  <defs>
    {''.join(odo_defs)}
    <style>
      .title {{ font-family: {SANS}; font-size: 15px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .meta {{ font-family: {SANS}; font-size: 12px; fill: {TXT_MUT}; }}
      .lbl {{ font-family: {SANS}; font-size: 11.5px; fill: {TXT_SEC}; }}
      .leg {{ font-family: {SANS}; font-size: 13px; fill: #E4E4E7; }}
      .pct {{ font-family: {SANS}; font-size: 12.5px; font-weight: 600; font-variant-numeric: tabular-nums; fill: {TXT_SEC}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(14px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes barUp {{ 0% {{ transform: scaleY(0); }} 100% {{ transform: scaleY(1); }} }}
      .cardL {{ transform-box: fill-box; transform-origin: center; animation: stageUp 320ms {EASE_SPRING} 0.04s both; }}
      .cardR {{ transform-box: fill-box; transform-origin: center; animation: stageUp 320ms {EASE_SPRING} 0.12s both; }}
      .bar-rise {{ animation: barUp 580ms {EASE_SPRING} both; }}
      {odometer_css("st_", 17.36)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g class="cardL">
    <rect x="0" y="0" width="588" height="316" rx="20" fill="{BG_CARD}" stroke="{BORDER}" stroke-width="1"/>
    <text x="32" y="38" class="title">Output Metrics</text>
    <text x="556" y="38" text-anchor="end" class="meta">Last 12 months · relative scale</text>
    <line x1="32" y1="56" x2="556" y2="56" stroke="{BORDER_SUB}" stroke-width="1"/>
    {''.join(bar_svg)}
    <text x="294" y="298" text-anchor="middle" class="meta">Real GitHub GraphQL · Zero synthetic inflation</text>
  </g>

  <g class="cardR">
    <rect x="612" y="0" width="588" height="316" rx="20" fill="{BG_CARD}" stroke="{BORDER}" stroke-width="1"/>
    <text x="646" y="38" class="title">Core Allocation</text>
    <text x="1164" y="38" text-anchor="end" class="meta">10×10 builder matrix</text>
    <line x1="646" y1="56" x2="1164" y2="56" stroke="{BORDER_SUB}" stroke-width="1"/>
    {''.join(waffle_rects)}
    {''.join(legend_svg)}
    <text x="646" y="292" class="meta">1 square = 1% active focus across UAE 2027 stack</text>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 06. ACTIVITY 90-DAY CURVE (Greenara Odometer KPIs + Smooth Curve Draw-In)
# ---------------------------------------------------------------------------
def build_activity_cyan_panel(m: dict) -> str:
    last90 = m["last90"]
    max_v = max(d["contributionCount"] for d in last90) or 10
    y_ceil = int(math.ceil(max_v / 20.0) * 20)
    x0, x1 = 68.0, 1152.0
    y0, y1 = 160.0, 316.0
    pw, ph = x1 - x0, y1 - y0

    pts = []
    n = len(last90)
    for i, d in enumerate(last90):
        px = x0 + (i / (n - 1)) * pw
        py = y1 - (d["contributionCount"] / y_ceil) * ph
        pts.append((px, py, d["date"], d["contributionCount"]))

    def smooth(points):
        segs = [f"M {points[0][0]:.1f} {points[0][1]:.1f}"]
        for i in range(len(points) - 1):
            p0 = points[max(0, i - 1)]
            p1 = points[i]
            p2 = points[i + 1]
            p3 = points[min(len(points) - 1, i + 2)]
            c1x = p1[0] + (p2[0] - p0[0]) / 6.0
            c1y = max(y0, min(y1, p1[1] + (p2[1] - p0[1]) / 6.0))
            c2x = p2[0] - (p3[0] - p1[0]) / 6.0
            c2y = max(y0, min(y1, p2[1] - (p3[1] - p1[1]) / 6.0))
            segs.append(f"C {c1x:.1f} {c1y:.1f}, {c2x:.1f} {c2y:.1f}, {p2[0]:.1f} {p2[1]:.1f}")
        return " ".join(segs)

    line_d = smooth(pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f} {y1:.1f} L {pts[0][0]:.1f} {y1:.1f} Z"
    peak = max(pts, key=lambda p: p[3])

    glines = []
    for k in range(5):
        frac = k / 4.0
        gy = y1 - frac * ph
        gv = int(round(y_ceil * frac))
        glines.append(
            f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="{BORDER_SUB}" stroke-width="1" stroke-dasharray="3 5"/>'
            f'<text x="{x0 - 14}" y="{gy + 4:.1f}" text-anchor="end" class="axis">{gv}</text>'
        )

    m_ticks = []
    seen_m = set()
    for px, _, dt, _ in pts:
        ym = dt[:7]
        if ym not in seen_m and int(dt[8:10]) <= 5:
            seen_m.add(ym)
            m_ticks.append(f'<text x="{px:.1f}" y="{y1 + 24}" text-anchor="middle" class="axis">{MONTHS_SHORT[int(dt[5:7])]}</text>')

    pill_x = peak[0] + 18 if peak[0] < 930 else peak[0] - 200
    pill_y = max(peak[1] - 16, 138)

    # 4 Greenara OdometerNumber KPIs (32px)
    o1_d, o1_el = svg_odometer("a1", "ac_", str(m["last90_total"]), 38, 88, 32, CYN_MD, base_delay=0.10)
    o2_d, o2_el = svg_odometer("a2", "ac_", str(m["last90_active"]), 328, 88, 32, TXT_PRI, base_delay=0.18)
    o3_d, o3_el = svg_odometer("a3", "ac_", str(m["best_count"]), 604, 88, 32, RED_HI, base_delay=0.26)
    o4_d, o4_el = svg_odometer("a4", "ac_", f'{m["longest_streak"]}d', 876, 88, 32, GRN_MD, base_delay=0.34)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="370" viewBox="0 0 1200 370" role="img" aria-label="Mohammed Jabir — 90-Day Contribution Activity">
  <defs>
    <clipPath id="acClip"><rect width="1200" height="370" rx="20"/></clipPath>
    {svg_boot_shimmer_defs("ac")}
    <linearGradient id="cleanArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CYN_MD}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{CYN_MD}" stop-opacity="0"/>
    </linearGradient>
    {o1_d}{o2_d}{o3_d}{o4_d}
    <style>
      .eyebrow {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0.14em; fill: {TXT_MUT}; }}
      .sub {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_MUT}; }}
      .axis {{ font-family: {MONO}; font-size: 11px; font-variant-numeric: tabular-nums; fill: {TXT_MUT}; }}
      .pill {{ font-family: {SANS}; font-size: 12px; font-weight: 600; font-variant-numeric: tabular-nums; fill: {TXT_PRI}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(14px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes curveDraw {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      @keyframes areaIn {{ 0% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
      @keyframes tipIn {{ 0% {{ opacity: 0; transform: translateY(5px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      @keyframes bootSweep {{ 0% {{ transform: translateX(-100%); opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX(140%); opacity: 0; }} }}
      .stage {{ transform-box: fill-box; transform-origin: center; animation: stageUp 320ms {EASE_SPRING} both; }}
      .curve {{ stroke-dasharray: 1; stroke-dashoffset: 1; animation: curveDraw 760ms {EASE_SPRING} 0.12s forwards; }}
      .area {{ opacity: 0; animation: areaIn 600ms {EASE_OUT} 0.42s forwards; }}
      .tip {{ animation: tipIn 340ms {EASE_SPRING} 0.62s both; }}
      .b-shim {{ animation: bootSweep 800ms {EASE_OUT} 0.05s both; }}
      {odometer_css("ac_", 39.68)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g class="stage" clip-path="url(#acClip)">
    <rect width="1200" height="370" fill="{BG_CARD}"/>
    <rect width="600" height="370" fill="url(#bootShim_ac)" class="b-shim"/>

    <text x="38" y="38" class="eyebrow">CONTRIBUTION ACTIVITY · LAST 90 DAYS</text>
    <rect x="1032" y="21" width="128" height="26" rx="13" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
    <text x="1096" y="38" text-anchor="middle" class="axis" style="fill:{TXT_SEC}">{m["total_year"]} / year</text>

    {o1_el}<text x="38" y="109" class="sub">contributions · 90d</text>
    {o2_el}<text x="328" y="109" class="sub">active days</text>
    {o3_el}<text x="604" y="109" class="sub">best day · {m["best_label"]}</text>
    {o4_el}<text x="876" y="109" class="sub">longest streak ({m["longest_range"]})</text>

    {''.join(glines)}
    <line x1="{peak[0]:.1f}" y1="{peak[1]:.1f}" x2="{peak[0]:.1f}" y2="{y1:.1f}" stroke="{CYN_MD}" stroke-opacity="0.35" stroke-width="1.2" stroke-dasharray="3 4"/>
    <path d="{area_d}" fill="url(#cleanArea)" class="area"/>
    <path pathLength="1" d="{line_d}" fill="none" stroke="{CYN_MD}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" class="curve"/>

    <g class="tip">
      <circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="5.5" fill="{BG_CARD}" stroke="{CYN_MD}" stroke-width="2.4"/>
      <rect x="{pill_x:.1f}" y="{pill_y:.1f}" width="178" height="30" rx="9" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="{pill_x + 16:.1f}" cy="{pill_y + 15:.1f}" r="3.5" fill="{CYN_MD}"/>
      <text x="{pill_x + 30:.1f}" y="{pill_y + 19.5:.1f}" class="pill">Peak · {m["best_label"]} · {m["best_count"]}</text>
    </g>

    {''.join(m_ticks)}
  </g>
  <rect x="0.5" y="0.5" width="1199" height="369" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 07. 3D ISOMETRIC CONTRIBUTION CITY (Greenara Odometer + Graceful Architectural Rise)
# ---------------------------------------------------------------------------
def build_contribution_city(m: dict) -> str:
    weeks = m["weeks"]
    tile_w, tile_h = 13.4, 6.7
    origin_x, origin_y = 342.0, 148.0

    def iso(col: float, row: float, z: float = 0.0) -> tuple[float, float]:
        return origin_x + (col - row) * tile_w * 0.96, origin_y + (col + row) * tile_h * 0.72 - z

    base_polys = []
    towers = []
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            di = d["weekday"]
            cnt = d["contributionCount"]
            pts_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in (iso(wi, di), iso(wi + 1, di), iso(wi + 1, di + 1), iso(wi, di + 1)))
            base_polys.append(f'<polygon points="{pts_str}" fill="#141418" stroke="#1F1F26" stroke-width="0.65"/>')
            if cnt > 0:
                h = 8.5 + math.pow(cnt, 0.72) * 7.0
                if cnt >= 25:
                    top_c, left_c, right_c = "#FB7185", "#E11D48", "#881337"
                elif cnt >= 10:
                    if (wi + di) % 2 == 0:
                        top_c, left_c, right_c = "#F43F5E", "#BE123C", "#7F1D1D"
                    else:
                        top_c, left_c, right_c = "#4ADE80", "#22C55E", "#14532D"
                elif cnt >= 4:
                    top_c, left_c, right_c = "#22C55E", "#16A34A", "#14532D"
                else:
                    top_c, left_c, right_c = "#38BDF8", "#0284C7", "#0C4A6E"

                pad = 0.11
                b0, b1, b2, b3 = iso(wi + pad, di + pad, 0), iso(wi + 1 - pad, di + pad, 0), iso(wi + 1 - pad, di + 1 - pad, 0), iso(wi + pad, di + 1 - pad, 0)
                t0, t1, t2, t3 = iso(wi + pad, di + pad, h), iso(wi + 1 - pad, di + pad, h), iso(wi + 1 - pad, di + 1 - pad, h), iso(wi + pad, di + 1 - pad, h)

                top_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (t0, t1, t2, t3))
                left_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (t3, t2, b2, b3))
                right_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (t2, t1, b1, b2))
                rise_d = min(0.85, 0.06 + wi * 0.014 + di * 0.018)
                towers.append((
                    wi + di,
                    f'<g class="tower-rise" style="animation-delay:{rise_d:.3f}s">'
                    f'<polygon points="{left_pts}" fill="{left_c}"/>'
                    f'<polygon points="{right_pts}" fill="{right_c}"/>'
                    f'<polygon points="{top_pts}" fill="{top_c}"/>'
                    f'<title>{d["date"]}: {cnt} contributions</title></g>'
                ))

    towers.sort(key=lambda item: item[0])
    big_d, big_el = svg_odometer("cty", "ct_", str(m["total_year"]), 44, 108, 48, TXT_PRI, base_delay=0.14, font_weight=800)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="476" viewBox="0 0 1200 476" role="img" aria-label="The City I Built This Year — 3D Isometric Contribution Maquette">
  <defs>
    {big_d}
    <style>
      .eyebrow {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0.14em; fill: {TXT_MUT}; }}
      .sub {{ font-family: {SANS}; font-size: 13.5px; fill: {TXT_SEC}; }}
      .stat {{ font-family: {SANS}; font-size: 13px; font-variant-numeric: tabular-nums; fill: #E4E4E7; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(14px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes towerRise {{ 0% {{ opacity: 0; transform: translateY(14px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .stage {{ transform-box: fill-box; transform-origin: center; animation: stageUp 320ms {EASE_SPRING} both; }}
      .tower-rise {{ animation: towerRise 560ms {EASE_SPRING} both; }}
      {odometer_css("ct_", 59.52)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g class="stage">
    <rect width="1200" height="476" rx="20" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="1199" height="475" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

    <text x="44" y="48" class="eyebrow">CONTRIBUTION CITY · 365-DAY ISOMETRIC MODEL</text>
    {big_el}
    <text x="44" y="132" class="sub">contributions in the last year</text>

    <rect x="44" y="162" width="10" height="10" rx="3" fill="{GRN_MD}"/>
    <text x="64" y="171" class="stat">{m["active_year"]} active days</text>
    <rect x="44" y="190" width="10" height="10" rx="3" fill="{RED_MD}"/>
    <text x="64" y="199" class="stat">Busiest day: {m["best_count"]} ({m["best_label"]})</text>
    <rect x="44" y="218" width="10" height="10" rx="3" fill="{CYN_MD}"/>
    <text x="64" y="227" class="stat">Longest streak: {m["longest_streak"]} days</text>

    {''.join(base_polys)}
    {''.join(t[1] for t in towers)}

    <text x="44" y="440" class="eyebrow" style="fill:{TXT_SEC}">@MOHAMMEDJABIR18 · REAL GITHUB GRAPHQL</text>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 08. SPACE SHOOTER ARCADE (Clean Hardware Restraint)
# ---------------------------------------------------------------------------
def build_space_shooter_contrib(m: dict) -> str:
    weeks = m["weeks"]
    gx0, gy0, cell, gap = 74.0, 74.0, 15.0, 5.2
    step = cell + gap

    target_specs = []
    buckets = [(4, 12), (13, 22), (23, 32), (33, 41), (42, 48), (49, 52)]
    for lo, hi in buckets:
        best_col, best_day, best_cnt = lo, 3, -1
        for wi in range(lo, min(hi + 1, len(weeks))):
            for d in weeks[wi]["contributionDays"]:
                if d["contributionCount"] > best_cnt:
                    best_cnt, best_col, best_day = d["contributionCount"], wi, d["weekday"]
        target_specs.append((best_col, best_day, max(1, best_cnt)))

    target_map = {(wi, di): idx for idx, (wi, di, _) in enumerate(target_specs)}
    grid_rects = []
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            di, cnt = d["weekday"], d["contributionCount"]
            x, y = gx0 + wi * step, gy0 + di * step
            if cnt <= 0:
                fill = "#18181D"
            elif cnt <= 3:
                fill = GRN_LO if wi % 2 == 0 else RED_LO
            elif cnt <= 10:
                fill = "#16A34A" if wi % 2 == 0 else "#BE123C"
            elif cnt <= 24:
                fill = GRN_MD if wi % 2 == 0 else RED_MD
            else:
                fill = RED_HI
            extra_cls = f' class="hit-{target_map[(wi, di)]}"' if (wi, di) in target_map else ""
            grid_rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3" fill="{fill}"{extra_cls}/>')

    ship_xs = [gx0 + wi * step + cell / 2.0 for wi, _, _ in target_specs]
    ship_kf = (
        f"0% {{ transform: translateX({ship_xs[0]:.1f}px); }} 12% {{ transform: translateX({ship_xs[0]:.1f}px); }} "
        f"24% {{ transform: translateX({ship_xs[1]:.1f}px); }} 30% {{ transform: translateX({ship_xs[1]:.1f}px); }} "
        f"42% {{ transform: translateX({ship_xs[2]:.1f}px); }} 48% {{ transform: translateX({ship_xs[2]:.1f}px); }} "
        f"60% {{ transform: translateX({ship_xs[3]:.1f}px); }} 66% {{ transform: translateX({ship_xs[3]:.1f}px); }} "
        f"78% {{ transform: translateX({ship_xs[4]:.1f}px); }} 84% {{ transform: translateX({ship_xs[4]:.1f}px); }} "
        f"93% {{ transform: translateX({ship_xs[5]:.1f}px); }} 100% {{ transform: translateX({ship_xs[0]:.1f}px); }}"
    )

    fire_pcts = [6, 26, 44, 62, 80, 95]
    laser_css, laser_els, hit_css = [], [], []
    for idx, ((wi, di, _), fp) in enumerate(zip(target_specs, fire_pcts)):
        tx, ty = gx0 + wi * step + cell / 2.0, gy0 + di * step + cell / 2.0
        l_col = RED_MD if idx % 2 == 0 else CYN_MD
        laser_css.append(
            f"@keyframes laser{idx} {{ 0%, {max(0, fp - 2)}% {{ opacity: 0; }} {fp}% {{ opacity: 1; }} {min(99, fp + 4)}% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}"
            f".lz-{idx} {{ opacity: 0; animation: laser{idx} 16s linear infinite; }}"
        )
        hit_css.append(
            f"@keyframes hit{idx} {{ 0%, {fp}% {{ fill-opacity: 1; }} {min(99, fp + 2)}% {{ fill: #FAFAFA; fill-opacity: 1; }} {min(99, fp + 6)}% {{ fill: {CYN_MD}; fill-opacity: 0.25; }} 98% {{ fill-opacity: 0.25; }} 100% {{ fill-opacity: 1; }} }}"
            f".hit-{idx} {{ animation: hit{idx} 16s linear infinite; }}"
        )
        laser_els.append(
            f'<g class="lz-{idx}">'
            f'<line x1="{tx:.1f}" y1="226" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{l_col}" stroke-width="2.2" stroke-dasharray="5 4" stroke-linecap="round"/>'
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="8" fill="none" stroke="{l_col}" stroke-width="1.6"/>'
            f'</g>'
        )

    tot = m["total_year"]
    scores = [27, 145, 289, 462, 644, tot]
    windows = [(0, 24), (24, 42), (42, 60), (60, 78), (78, 93), (93, 100)]
    score_css, score_els = [], []
    for idx, (sc, (a, b)) in enumerate(zip(scores, windows)):
        score_css.append(
            f"@keyframes sc{idx} {{ 0%, {max(0, a - 0.1):.1f}% {{ opacity: 0; }} {a:.1f}%, {b - 0.2:.1f}% {{ opacity: 1; }} {b:.1f}%, 100% {{ opacity: 0; }} }}"
            f".sc-{idx} {{ opacity: 0; animation: sc{idx} 16s steps(1) infinite; }}"
        )
        score_els.append(f'<text x="980" y="294" text-anchor="end" class="score sc-{idx}">SCORE {sc:03d}</text>')

    leg_cols = ["#18181D", GRN_LO, GRN_MD, RED_MD, RED_HI]
    leg_svg = "".join(f'<rect x="{1042 + i * 16}" y="283" width="11" height="11" rx="2.5" fill="{c}"/>' for i, c in enumerate(leg_cols))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="318" viewBox="0 0 1200 318" role="img" aria-label="Contribution Arcade — Minimal Space Shooter">
  <defs>
    <style>
      .mono-xs {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0.10em; }}
      .score {{ font-family: {MONO}; font-size: 12px; font-weight: 700; font-variant-numeric: tabular-nums; fill: {TXT_PRI}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(14px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes shipMove {{ {ship_kf} }}
      .stage {{ transform-box: fill-box; transform-origin: center; animation: stageUp 320ms {EASE_SPRING} both; }}
      .ship {{ animation: shipMove 16s {EASE_SPRING} infinite; }}
      {''.join(laser_css)}
      {''.join(hit_css)}
      {''.join(score_css)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g class="stage">
    <rect width="1200" height="318" rx="20" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="1199" height="317" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
    <text x="34" y="34" class="mono-xs" fill="{TXT_PRI}" font-weight="600">CONTRIBUTION ARCADE</text>
    <text x="1164" y="34" text-anchor="end" class="mono-xs" fill="{TXT_MUT}">53 WEEKS · REAL COMMITS</text>
    <line x1="30" y1="50" x2="1170" y2="50" stroke="{BORDER_SUB}" stroke-width="1"/>
    <text x="32" y="102" class="mono-xs" fill="{TXT_MUT}">MON</text>
    <text x="32" y="142" class="mono-xs" fill="{TXT_MUT}">WED</text>
    <text x="32" y="182" class="mono-xs" fill="{TXT_MUT}">FRI</text>
    {''.join(grid_rects)}
    {''.join(laser_els)}
    <g class="ship">
      <rect x="-4" y="226" width="8" height="6" rx="1.5" fill="{TXT_PRI}"/>
      <rect x="-12" y="232" width="24" height="8" rx="2" fill="#D4D4D8"/>
      <rect x="-19" y="240" width="38" height="8" rx="2" fill="#A1A1AA"/>
      <rect x="-19" y="236" width="5" height="9" rx="1" fill="{RED_MD}"/>
      <rect x="14" y="236" width="5" height="9" rx="1" fill="{RED_MD}"/>
      <rect x="-4.5" y="238" width="9" height="5" rx="1.5" fill="{CYN_MD}"/>
    </g>
    <line x1="30" y1="268" x2="1170" y2="268" stroke="{BORDER_SUB}" stroke-width="1"/>
    <text x="32" y="293" class="mono-xs" fill="{TXT_MUT}">GITHUB GRAPHQL · 6 PEAK TARGETS</text>
    {''.join(score_els)}
    <text x="1002" y="293" class="mono-xs" fill="{TXT_MUT}">LESS</text>
    {leg_svg}
    <text x="1130" y="293" class="mono-xs" fill="{TXT_SEC}">MORE</text>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 09. 6 FLAGSHIP PROJECT CARDS (Greenara GlassMedallion + Stage Arrival + True Hierarchy)
# ---------------------------------------------------------------------------
def build_project_card(idx: int, title: str, subtitle: str, desc1: str, desc2: str, tags: list[str], accent: str, badge: str, icon_kind: str) -> str:
    tag_svg = []
    tx = 24
    for tg in tags:
        tw = len(tg) * 6.9 + 18
        tag_svg.append(
            f'<rect x="{tx}" y="138" width="{tw:.0f}" height="24" rx="7" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>'
            f'<text x="{tx + tw / 2:.1f}" y="153.5" text-anchor="middle" class="tag">{escape(tg)}</text>'
        )
        tx += tw + 8

    icons = {
        "layers": f'<polygon points="42,32 50,36.5 42,41 34,36.5" fill="none" stroke="{accent}" stroke-width="1.7" stroke-linejoin="round"/><polyline points="34,40.5 42,45 50,40.5" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="34,44.5 42,49 50,44.5" fill="none" stroke="{accent}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
        "receipt": f'<rect x="35" y="32" width="14" height="16" rx="2.2" fill="none" stroke="{accent}" stroke-width="1.7"/><line x1="38.5" y1="37" x2="45.5" y2="37" stroke="{accent}" stroke-width="1.5" stroke-linecap="round"/><line x1="38.5" y1="41" x2="45.5" y2="41" stroke="{accent}" stroke-width="1.5" stroke-linecap="round"/><line x1="38.5" y1="45" x2="42.5" y2="45" stroke="{accent}" stroke-width="1.5" stroke-linecap="round"/>',
        "wallet": f'<rect x="34" y="34" width="16" height="12" rx="2.5" fill="none" stroke="{accent}" stroke-width="1.7"/><path d="M 45 40 L 50 40" stroke="{accent}" stroke-width="1.8" stroke-linecap="round"/>',
        "plug": f'<path d="M 38 35 L 38 39 M 46 35 L 46 39 M 36 39 L 48 39 L 48 42 A 6 6 0 0 1 36 42 Z M 42 48 L 42 45" fill="none" stroke="{accent}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
        "phone": f'<rect x="37" y="32" width="10" height="16" rx="2.2" fill="none" stroke="{accent}" stroke-width="1.7"/><circle cx="42" cy="45" r="1" fill="{accent}"/>',
        "cube": f'<polygon points="42,32 50,36.5 50,44.5 42,49 34,44.5 34,36.5" fill="none" stroke="{accent}" stroke-width="1.7" stroke-linejoin="round"/><path d="M 34 36.5 L 42 41 L 50 36.5 M 42 41 L 42 49" fill="none" stroke="{accent}" stroke-width="1.5"/>',
    }
    md_def, md_el = svg_glass_medallion(f"pj{idx}", 42, 40, 19, accent, icons[icon_kind])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="186" viewBox="0 0 584 186" role="img" aria-label="{escape(title)}">
  <defs>
    <clipPath id="pc{idx}"><rect width="584" height="186" rx="18"/></clipPath>
    {svg_boot_shimmer_defs(f"pj{idx}")}
    {md_def}
    <style>
      .title {{ font-family: {SANS}; font-size: 16.5px; font-weight: 600; letter-spacing: -0.015em; fill: {TXT_PRI}; }}
      .sub {{ font-family: {MONO}; font-size: 11px; fill: {TXT_MUT}; }}
      .desc {{ font-family: {SANS}; font-size: 13px; fill: {TXT_SEC}; }}
      .tag {{ font-family: {MONO}; font-size: 10.5px; fill: {TXT_SEC}; }}
      .pill {{ font-family: {MONO}; font-size: 10px; font-weight: 600; letter-spacing: 0.06em; fill: {accent}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(14px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes bootSweep {{ 0% {{ transform: translateX(-100%); opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX(150%); opacity: 0; }} }}
      .cin {{ transform-box: fill-box; transform-origin: center; animation: stageUp 320ms {EASE_SPRING} {idx * 0.055:.3f}s both; }}
      .b-shim {{ animation: bootSweep 720ms {EASE_OUT} {idx * 0.055:.3f}s both; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g class="cin" clip-path="url(#pc{idx})">
    <rect width="584" height="186" fill="{BG_CARD}"/>
    <rect width="340" height="186" fill="url(#bootShim_pj{idx})" class="b-shim"/>
    {md_el}
    <text x="74" y="38" class="title">{escape(title)}</text>
    <text x="74" y="55" class="sub">{escape(subtitle)}</text>

    <rect x="466" y="24" width="94" height="24" rx="12" fill="{accent}" fill-opacity="0.12"/>
    <text x="513" y="39.5" text-anchor="middle" class="pill">{escape(badge)}</text>

    <text x="24" y="92" class="desc">{escape(desc1)}</text>
    <text x="24" y="112" class="desc">{escape(desc2)}</text>

    {''.join(tag_svg)}

    <circle cx="546" cy="150" r="14" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
    <text x="546" y="154.5" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{TXT_PRI}">↗</text>
  </g>
  <rect x="0.5" y="0.5" width="583" height="185" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 10. 4 CLEAN CLICKABLE CONNECT TILES (Greenara GlassMedallion + Stage Arrival)
# ---------------------------------------------------------------------------
def build_cta_button(idx: int, label: str, handle: str, accent: str, kind: str) -> str:
    ico_map = {
        "web": f'<circle cx="36" cy="36" r="7.5" fill="none" stroke="{accent}" stroke-width="1.7"/><ellipse cx="36" cy="36" rx="3.4" ry="7.5" fill="none" stroke="{accent}" stroke-width="1.4"/><line x1="28.5" y1="36" x2="43.5" y2="36" stroke="{accent}" stroke-width="1.4"/>',
        "in": f'<text x="36" y="41" text-anchor="middle" font-family="{SANS}" font-size="13.5" font-weight="800" fill="{accent}">in</text>',
        "x": f'<path d="M 30.5 30.5 L 41.5 41.5 M 41.5 30.5 L 30.5 41.5" stroke="{accent}" stroke-width="1.9" stroke-linecap="round"/>',
        "mail": f'<rect x="28" y="30" width="16" height="12" rx="2.2" fill="none" stroke="{accent}" stroke-width="1.7"/><polyline points="29,31.5 36,37 43,31.5" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
    }
    md_def, md_el = svg_glass_medallion(f"ct{idx}", 36, 36, 17.5, accent, ico_map[kind])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="284" height="72" viewBox="0 0 284 72" role="img" aria-label="{escape(label)}">
  <defs>
    {md_def}
    <style>
      .lbl {{ font-family: {SANS}; font-size: 14.5px; font-weight: 600; fill: {TXT_PRI}; }}
      .sub {{ font-family: {MONO}; font-size: 11px; fill: {TXT_MUT}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(10px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      .bin {{ transform-box: fill-box; transform-origin: center; animation: stageUp 280ms {EASE_SPRING} {idx * 0.05:.3f}s both; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>
  <g class="bin">
    <rect width="284" height="72" rx="16" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="283" height="71" rx="15.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
    {md_el}
    <text x="66" y="33" class="lbl">{escape(label)}</text>
    <text x="66" y="50" class="sub">{escape(handle)}</text>
    <circle cx="254" cy="36" r="12" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
    <text x="254" y="40" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{TXT_SEC}">↗</text>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 11. CLEAN `git push origin main` TERMINAL BAR + EXECUTIVE DUAL FOOTER CARDS
# ---------------------------------------------------------------------------
def build_git_push_footer(m: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="122" viewBox="0 0 1200 122" role="img" aria-label="git push origin main — Everything up-to-date">
  <defs>
    <style>
      .mono {{ font-family: {MONO}; font-size: 13px; }}
      .xs {{ font-family: {SANS}; font-size: 12px; fill: {TXT_MUT}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(10px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes fillBar {{ 0% {{ transform: scaleX(0); }} 100% {{ transform: scaleX(1); }} }}
      .stage {{ transform-box: fill-box; transform-origin: center; animation: stageUp 300ms {EASE_SPRING} both; }}
      .bar {{ transform-origin: 34px 62px; animation: fillBar 680ms {EASE_SPRING} 0.12s both; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>
  <g class="stage">
    <rect width="1200" height="122" rx="18" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="1199" height="121" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
    <text x="34" y="36" class="mono" fill="{CYN_MD}">$</text>
    <text x="50" y="36" class="mono" fill="{TXT_PRI}" font-weight="600">git push origin main</text>
    <text x="234" y="36" class="xs">Writing objects: 100% ({m["total_year"]}/{m["total_year"]}), done.</text>
    <text x="1164" y="36" text-anchor="end" class="mono" fill="{GRN_MD}">Everything up-to-date</text>

    <rect x="34" y="58" width="1130" height="8" rx="4" fill="{BG_TRACK}"/>
    <g class="bar">
      <rect x="34" y="58" width="452" height="8" rx="4" fill="{RED_MD}"/>
      <rect x="480" y="58" width="456" height="8" fill="{GRN_MD}"/>
      <rect x="932" y="58" width="232" height="8" rx="4" fill="{CYN_MD}"/>
    </g>

    <text x="34" y="98" class="xs" style="fill:{TXT_SEC}">mohammedjabir.me · Open immediately for remote or UAE relocation (Dubai / Abu Dhabi)</text>
    <text x="1164" y="98" text-anchor="end" class="mono" fill="{TXT_MUT}" font-size="11.5">github.com/MohammedJabir18</text>
  </g>
</svg>'''


def build_footer_profile_views_btn(m: dict) -> str:
    md_def, md_el = svg_glass_medallion(
        "fv", 44, 45, 22, CYN_MD,
        f'<path d="M 32 45 Q 44 34 56 45 Q 44 56 32 45 Z" fill="none" stroke="{CYN_HI}" stroke-width="1.8" stroke-linejoin="round"/>'
        f'<circle cx="44" cy="45" r="3.6" fill="{CYN_HI}"/>'
    )
    sp = svg_mini_spark_bars(368, 59, [24, 52, 40, 86, 68], CYN_MD, 0.20)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="90" viewBox="0 0 584 90" role="img" aria-label="Profile Telemetry — MohammedJabir18">
  <defs>
    {md_def}
    <style>
      .t {{ font-family: {SANS}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .s {{ font-family: {SANS}; font-size: 12.5px; font-variant-numeric: tabular-nums; fill: {TXT_MUT}; }}
      .pill {{ font-family: {MONO}; font-size: 11px; font-weight: 600; font-variant-numeric: tabular-nums; fill: {RED_HI}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(10px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes sparkUp {{ 0% {{ transform: scaleY(0); }} 100% {{ transform: scaleY(1); }} }}
      @keyframes beaconRing {{ 0% {{ transform: scale(1); opacity: 0.58; }} 75%, 100% {{ transform: scale(2.15); opacity: 0; }} }}
      .boot {{ transform-box: fill-box; transform-origin: center; animation: stageUp 300ms {EASE_SPRING} 0.06s both; }}
      .spark-rise {{ animation: sparkUp 520ms {EASE_SPRING} both; }}
      .beacon {{ transform-box: fill-box; transform-origin: center; animation: beaconRing 2.4s {EASE_OUT} infinite; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>
  <g class="boot">
    <rect width="584" height="90" rx="18" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="583" height="89" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
    {md_el}
    <text x="82" y="41" class="t">Profile Views &amp; Telemetry</text>
    <text x="82" y="61" class="s">{m["total_year"]} contributions · {m["repos"]} repos · {m["longest_streak"]}d streak</text>
    {sp}
    <rect x="440" y="28" width="124" height="34" rx="17" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
    <circle cx="458" cy="45" r="3.8" fill="none" stroke="{RED_MD}" stroke-width="1.3" class="beacon"/>
    <circle cx="458" cy="45" r="3.4" fill="{RED_MD}"/>
    <text x="510" y="49" text-anchor="middle" class="pill">LIVE · 300+</text>
  </g>
</svg>'''


def build_footer_support_oss_btn() -> str:
    md_def, md_el = svg_glass_medallion(
        "so", 44, 45, 22, GRN_MD,
        f'<path d="M 38 35 Q 37 32 39 30 M 44 34 Q 43 31 45 29 M 50 35 Q 49 32 51 30" fill="none" stroke="{GRN_HI}" stroke-width="1.4" stroke-linecap="round" opacity="0.7"/>'
        f'<path d="M 34 39 L 52 39 L 50 56 Q 49.5 59 46.5 59 L 39.5 59 Q 36.5 59 36 56 Z" fill="none" stroke="{GRN_HI}" stroke-width="1.8" stroke-linejoin="round"/>'
        f'<path d="M 52 42 C 57.5 42, 57.5 52, 50.8 52" fill="none" stroke="{GRN_HI}" stroke-width="1.8" stroke-linecap="round"/>'
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="90" viewBox="0 0 584 90" role="img" aria-label="Support Open Source — Buy Me a Coffee">
  <defs>
    {md_def}
    <style>
      .t {{ font-family: {SANS}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .s {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_MUT}; }}
      .cta {{ font-family: {SANS}; font-size: 12.5px; font-weight: 700; fill: #09090B; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(10px) scale(0.994); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      .boot {{ transform-box: fill-box; transform-origin: center; animation: stageUp 300ms {EASE_SPRING} 0.14s both; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>
  <g class="boot">
    <rect width="584" height="90" rx="18" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="583" height="89" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
    {md_el}
    <text x="82" y="41" class="t">Support Open Source</text>
    <text x="82" y="61" class="s">buymeacoffee.com/mohammedjabir · fuel UAE/OSS</text>
    <rect x="430" y="27" width="134" height="36" rx="18" fill="{GRN_MD}"/>
    <text x="497" y="49.5" text-anchor="middle" class="cta">Buy a Coffee ↗</text>
  </g>
</svg>'''


def main():
    json_arg = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    portrait_arg = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/home/jabir/.gemini/antigravity/brain/72544b68-a0b7-43b8-b200-dc9c931a1cb2/scratch/my_photo.png")
    avatar_arg = Path(sys.argv[3]) if len(sys.argv) > 3 else Path("/home/jabir/.gemini/antigravity/brain/72544b68-a0b7-43b8-b200-dc9c931a1cb2/scratch/gh-avatar.png")
    if not portrait_arg.exists():
        portrait_arg = ROOT.parent / "Personal-Portfolio/public/images/avatar.webp"
    if not avatar_arg.exists():
        avatar_arg = portrait_arg

    user = load_github_data(json_arg)
    m = compute_metrics(user)

    outputs = {
        "hero-editorial-portrait.svg": build_hero_editorial_portrait(portrait_arg),
        "pixel-identity-hero.svg": build_pixel_identity_hero(avatar_arg, m),
        "about-gitlog.svg": build_about_gitlog(m),
        "powers-tech-stack.svg": build_powers_tech_stack(),
        "stats-and-waffle.svg": build_stats_and_waffle(m),
        "activity-cyan-panel.svg": build_activity_cyan_panel(m),
        "contribution-city.svg": build_contribution_city(m),
        "space-shooter-contrib.svg": build_space_shooter_contrib(m),
        # TRUE FLAGSHIP HIERARCHY (BitBond demoted — biggest systems lead!)
        "proj-casestudies.svg": build_project_card(
            0, "Flagship Architecture Showcase", "MohammedJabir18/engineering-case-studies",
            "Code-free architecture studies of CUBIX UAE PINT-AE ERP, Greenara",
            "Field PWA (612 req/s), NexApply 74k UAE OS, Lintel Voice AI & more.",
            ["cubix-erp", "greenara-pwa", "uae-pint-ae", "archify"], GRN_MD, "6 SYSTEMS", "layers"
        ),
        "proj-invoiceflow.svg": build_project_card(
            1, "InvoiceFlow", "MohammedJabir18/InvoiceFlow",
            "Multi-tenant invoicing suite (5-crate Rust/Tauri, Fastify 5, Postgres",
            "RLS with 75 isolation tests) + UAE Tabby BNPL integration.",
            ["rust-tauri", "postgresql-rls", "uae-bnpl", "flagship"], RED_MD, "FLAGSHIP", "receipt"
        ),
        "proj-billzen.svg": build_project_card(
            2, "BillZen", "MohammedJabir18/BillZen",
            "Offline-first company cashbook for India & 6 GCC markets (AED/SAR/",
            "KWD/BHD/OMR, EN/ML/AR RTL) with Cloudflare Edge sync.",
            ["gcc", "arabic-rtl", "cloudflare", "open-source"], CYN_MD, "OPEN SOURCE", "wallet"
        ),
        "proj-tabby.svg": build_project_card(
            3, "tabby-mcp-server", "MohammedJabir18/tabby-mcp-server",
            "Open-source zero-dependency MCP server for UAE/GCC Tabby BNPL",
            "4-installment plans (AED, SAR, KWD, BHD, USD) with offline sandbox.",
            ["mcp", "uae-fintech", "typescript", "mit"], GRN_MD, "UAE FINTECH", "plug"
        ),
        "proj-spendly.svg": build_project_card(
            4, "Spendly", "MohammedJabir18/Spendly-distribution",
            "Offline-first Android cashbook supporting 6 GCC currencies",
            "(3-decimal safe) with NIST P-256 signed APK update releases.",
            ["android", "gcc-currencies", "rtl", "releases"], RED_MD, "APK RELEASES", "phone"
        ),
        "proj-villasol.svg": build_project_card(
            5, "villa-sol-3d", "MohammedJabir18/villa-sol-3d",
            "Interactive WebGL2 + Blender MCP R&D lab experiment optimizing",
            "an architectural 3D villa scene (11 -> 60 FPS) on Cloudflare Pages.",
            ["blender-mcp", "webgl2", "r&d-lab", "60-fps"], CYN_MD, "3D R&D LAB", "cube"
        ),
        "cta-portfolio.svg": build_cta_button(0, "Portfolio", "mohammedjabir.me", RED_MD, "web"),
        "cta-linkedin.svg": build_cta_button(1, "LinkedIn", "in/mohammed--jabir", CYN_MD, "in"),
        "cta-x.svg": build_cta_button(2, "X / Twitter", "@mohammedjabir__", GRN_MD, "x"),
        "cta-email.svg": build_cta_button(3, "Hire / Email", "jabirahmedz111@gmail.com", RED_MD, "mail"),
        "git-push-footer.svg": build_git_push_footer(m),
        "btn-profile-views.svg": build_footer_profile_views_btn(m),
        "btn-support-oss.svg": build_footer_support_oss_btn(),
    }

    for fname, svg in outputs.items():
        ET.fromstring(svg.encode("utf-8"))
        out_path = ASSETS / fname
        out_path.write_text(svg, encoding="utf-8")
        print(f"[VALID XML SVG] {fname:30s} {len(svg.encode('utf-8')):>7,} bytes")


if __name__ == "__main__":
    main()
