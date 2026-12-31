#!/usr/bin/env python3
"""
v6.0 — Greenara Motion & 3D Pie Engine × D3Motion Zero-AI-Slop Suite
for MohammedJabir18 GitHub Profile README.

Key Upgrades in v6.0:
  1. Authentic Greenara Skeleton-to-Live Presentation Cycle (14s loop with 10s serene reading hold):
     - Solves GitHub's lack of JS IntersectionObserver / loading="lazy" cleanly without neon AI slop.
     - Staggered down the page so as a visitor scrolls down, sections transition visibly from
       Greenara's 110deg dark `shimmer-bar` skeleton -> crisp spring reveal -> OdometerNumber reels ->
       SegmentedCapsuleBar cascade -> 3D Pie wedge pop -> Cyan spline draw -> 10 FULL SECONDS at calm rest!
  2. True Port of Greenara's `Portfolio3DPieChart` (`portfolio-3d-pie.tsx`) for `languages-3d-pie.svg`:
     - Exact solid 3D pie geometry with quadratic-Bezier rounded outer corners, GAP_PX separation,
       0.6 orthographic tilt, `buildFrontExtrusionWalls` shaded 3D ribbons, painter's order sorting,
       popped-out lead wedge (`TypeScript 44%`), Bencho live focal pill, and Odometer legend breakdown!
  3. Modern Production Stack Positioning (ZERO beginner "HTML/CSS & Python basics" framing):
     - Spotlights Next.js 16 / React 19, TypeScript, Fastify 5 + PostgreSQL 18 RLS, Rust / Tauri 2,
       Docker / Coolify VPS, Cloudflare Edge, Self-Hosted n8n, AI Agents & MCP Servers.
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
BG_SKEL = "#1A1A20"
BORDER = "#242429"
BORDER_SUB = "#1D1D22"
TXT_PRI = "#FAFAFA"
TXT_SEC = "#A1A1AA"
TXT_MUT = "#71717A"

# Locked Semantic Accents (40% Signal Red / 40% Matrix Green / 20% Electric Cyan)
RED_HI, RED_MD, RED_LO = "#FB7185", "#F43F5E", "#9F1239"
GRN_HI, GRN_MD, GRN_LO = "#4ADE80", "#22C55E", "#166534"
CYN_HI, CYN_MD, CYN_LO = "#7DD3FC", "#38BDF8", "#0369A1"

# Greenara Exact Motion Curves (`globals.css`)
EASE_SPRING = "cubic-bezier(0.22, 1, 0.36, 1)"
EASE_OUT = "cubic-bezier(0.23, 1, 0.32, 1)"

SANS = "-apple-system, BlinkMacSystemFont, 'Plus Jakarta Sans', 'Inter', 'Segoe UI', sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', Menlo, monospace"

CYCLE_S = 14.0  # 1.5s Greenara skeleton -> 1.6s crisp spring reveal -> 10.0s serene rest -> 0.9s soft reset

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
    ".skel-layer { display: none !important; } "
    ".live-layer { opacity: 1 !important; transform: none !important; } "
    "*, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; } "
    "}"
)


# ---------------------------------------------------------------------------
# GREENARA 14s SKELETON-TO-LIVE MOTION ENGINE HELPERS
# ---------------------------------------------------------------------------
def skel_cycle_css(phase_s: float = 0.0) -> str:
    """
    Synchronized 14s Greenara skeleton -> spring live arrival -> 10s calm rest -> soft reset.
      0% - 9%:   Clean dark `shimmer-bar` skeleton active
      9% - 13%:  Skeleton fades out while live content springs up (translateY 12px -> 0, scale 0.994 -> 1)
      13% - 93%: 11.2 FULL SECONDS of rock-solid serene stillness at rest!
      93% - 100%: Gentle crossfade reset ready for next scroll viewing
    """
    return f"""
      @keyframes skelVis {{
        0%, 8.5% {{ opacity: 1; }}
        12.5%, 94% {{ opacity: 0; }}
        98.5%, 100% {{ opacity: 1; }}
      }}
      @keyframes skelGloss {{
        0% {{ transform: translateX(-100%); }}
        100% {{ transform: translateX(130%); }}
      }}
      @keyframes liveVis {{
        0%, 9% {{ opacity: 0; transform: translateY(11px) scale(0.995); }}
        14.5%, 92.5% {{ opacity: 1; transform: translateY(0px) scale(1); }}
        97%, 100% {{ opacity: 0; transform: translateY(4px) scale(0.998); }}
      }}
      .skel-layer {{ animation: skelVis {CYCLE_S}s {EASE_OUT} {phase_s:.2f}s infinite both; }}
      .skel-gloss {{ animation: skelGloss 1.35s cubic-bezier(0.4, 0, 0.2, 1) infinite; }}
      .live-layer {{ transform-box: fill-box; transform-origin: center; animation: liveVis {CYCLE_S}s {EASE_SPRING} {phase_s:.2f}s infinite both; }}
    """


def skel_shimmer_defs(uid: str) -> str:
    return (
        f'<linearGradient id="skG_{uid}" x1="0%" y1="0%" x2="100%" y2="25%">'
        f'<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>'
        f'<stop offset="46%" stop-color="#FFFFFF" stop-opacity="0.06"/>'
        f'<stop offset="54%" stop-color="#FFFFFF" stop-opacity="0.09"/>'
        f'<stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>'
        f'</linearGradient>'
    )


def odometer_cycle_css(prefix: str, step_h: float, phase_s: float = 0.0) -> str:
    """14s synchronized Greenara OdometerNumber reels: roll 0->target at 10%-18%, hold locked until 94%."""
    lines = []
    for d in range(10):
        ty = -d * step_h
        lines.append(
            f"@keyframes {prefix}d{d} {{ "
            f"0%, 10% {{ transform: translateY(0px); }} "
            f"18%, 94% {{ transform: translateY({ty:.2f}px); }} "
            f"100% {{ transform: translateY(0px); }} }}"
        )
        lines.append(f".{prefix}r{d} {{ animation: {prefix}d{d} {CYCLE_S}s {EASE_SPRING} infinite both; }}")
    return "\n      ".join(lines)


def svg_odometer(
    uid: str,
    prefix: str,
    value_str: str,
    x: float,
    baseline_y: float,
    font_size: float,
    fill: str,
    phase_s: float = 0.0,
    anchor: str = "start",
    font_weight: int = 700,
    font_family: str = SANS,
) -> tuple[str, str]:
    step_h = round(font_size * 1.24, 2)
    digit_w = round(font_size * 0.62, 2)
    char_w = round(font_size * 0.56, 2)
    widths = [digit_w if ch.isdigit() else (font_size * 0.80 if ch == "%" else char_w) for ch in value_str]
    total_w = sum(widths)
    cur_x = (x - total_w / 2.0) if anchor == "middle" else ((x - total_w) if anchor == "end" else x)

    clip_top = baseline_y - font_size * 0.92
    clip_id = f"odoClip_{uid}"
    defs_xml = f'<clipPath id="{clip_id}"><rect x="{cur_x - 2:.1f}" y="{clip_top:.1f}" width="{total_w + 4:.1f}" height="{step_h:.1f}"/></clipPath>'

    parts = [f'<g clip-path="url(#{clip_id})">']
    d_idx = 0
    for ch, cw in zip(value_str, widths):
        cx = cur_x + cw / 2.0
        if ch.isdigit():
            digit = int(ch)
            delay = phase_s + min(d_idx * 0.04, 0.20)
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


def svg_mini_spark_bars(x: float, bottom_y: float, values: list[int], accent: str, phase_s: float) -> str:
    max_v = max(values) or 1
    out = []
    for idx, v in enumerate(values[:5]):
        bx = x + idx * 9.0
        bh = max(7.0, round((v / max_v) * 28.0, 1))
        by = bottom_y - bh
        col = accent if v == max_v else "#2B2B33"
        dly = phase_s + idx * 0.055
        out.append(
            f'<g class="spark-rise" style="transform-origin:{bx + 3:.1f}px {bottom_y:.1f}px;animation-delay:{dly:.3f}s">'
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="5.5" height="{bh:.1f}" rx="2.75" fill="{col}"/>'
            f'</g>'
        )
    return "".join(out)


# ---------------------------------------------------------------------------
# EXACT PORT OF GREENARA `portfolio-3d-pie.tsx` 3D SCULPTED PIE GEOMETRY
# ---------------------------------------------------------------------------
def _polar(angle: float, radius: float) -> tuple[float, float]:
    return (radius * math.cos(angle), radius * math.sin(angle))


def build_rounded_pie_wedge(raw_a0: float, raw_a1: float, r_out: float, cr_target: float = 9.0) -> list[tuple[float, float]]:
    """Direct mathematical port of Greenara's `buildRoundedPieWedgeContour` (`portfolio-3d-pie.tsx` lines 69-130)."""
    gap_px = 4.4
    apex_gap = 2.8
    raw_sweep = raw_a1 - raw_a0
    pad_out = min(gap_px / (2.0 * r_out), raw_sweep * 0.24)
    a0 = raw_a0 + pad_out
    a1 = raw_a1 - pad_out
    mid = (a0 + a1) / 2.0
    if a1 <= a0 + 0.01:
        return []

    max_cr = min(r_out * 0.25, (a1 - a0) * r_out * 0.42)
    cr = max(0.0, min(cr_target, max_cr))
    d_out = cr / r_out

    pts = [_polar(mid, apex_gap)]

    def push_quad(p0, ctrl, p2, steps=5):
        for s in range(1, steps + 1):
            t = s / steps
            omt = 1.0 - t
            pts.append((
                omt * omt * p0[0] + 2 * omt * t * ctrl[0] + t * t * p2[0],
                omt * omt * p0[1] + 2 * omt * t * ctrl[1] + t * t * p2[1],
            ))

    p_rad_s = _polar(a0, r_out - cr)
    pts.append(p_rad_s)
    push_quad(p_rad_s, _polar(a0, r_out), _polar(a0 + d_out, r_out), 5)

    arc_span = a1 - a0 - 2 * d_out
    arc_steps = max(10, int(math.ceil(arc_span * 24)))
    for i in range(1, arc_steps + 1):
        pts.append(_polar(a0 + d_out + (arc_span * i) / arc_steps, r_out))

    p_arc_e = _polar(a1 - d_out, r_out)
    push_quad(p_arc_e, _polar(a1, r_out), _polar(a1, r_out - cr), 5)
    return pts


def pts_to_path(pts: list[tuple[float, float]]) -> str:
    if not pts:
        return ""
    return "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts) + " Z"


def build_front_extrusion_walls(top_pts: list[tuple[float, float]], wall_h: float) -> list[str]:
    """Direct mathematical port of Greenara's `buildFrontExtrusionWalls` (`portfolio-3d-pie.tsx` lines 149-197)."""
    n = len(top_pts)
    if n < 3 or wall_h <= 0.4:
        return []
    vis = [((top_pts[(i + 1) % n][0] - top_pts[i][0]) < -0.02) for i in range(n)]
    start = 0
    for i in range(n):
        if not vis[i]:
            start = (i + 1) % n
            break
    ribbons = []
    i = 0
    while i < n:
        idx = (start + i) % n
        if not vis[idx]:
            i += 1
            continue
        run = [top_pts[idx]]
        while i < n and vis[(start + i) % n]:
            run.append(top_pts[(start + i + 1) % n])
            i += 1
        if len(run) >= 2:
            top_seg = " L ".join(f"{x:.2f} {y:.2f}" for x, y in run)
            bot_seg = " L ".join(f"{x:.2f} {y + wall_h:.2f}" for x, y in reversed(run))
            ribbons.append(f"M {top_seg} L {bot_seg} Z")
    return ribbons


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
# 01. EDITORIAL PORTRAIT HERO (Modern Systems Positioning — Zero Beginner Fluff)
# ---------------------------------------------------------------------------
def build_hero_editorial_portrait(portrait_path: Path) -> str:
    portrait_uri = load_portrait_bw_data_uri(portrait_path)
    ticker = (
        "NEXT.JS 16   ·   REACT 19   ·   TYPESCRIPT   ·   FASTIFY 5 &amp; POSTGRESQL RLS   ·   "
        "RUST / TAURI 2   ·   DOCKER &amp; COOLIFY VPS   ·   CLOUDFLARE EDGE   ·   "
        "SELF-HOSTED N8N &amp; MCP SERVERS   ·   CUBIX UAE PINT-AE ERP   ·   GREENARA PWA (612 REQ/S)   ·   "
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="520" viewBox="0 0 1200 520" role="img" aria-label="Mohammed Jabir — AI-Native Systems Builder Editorial Hero">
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
    <clipPath id="heroClip"><rect width="1200" height="520" rx="20"/></clipPath>
    <clipPath id="tickClip"><rect x="0" y="468" width="1200" height="52"/></clipPath>
    <style>
      .mono {{ font-family: {MONO}; font-size: 11.5px; letter-spacing: 0.14em; }}
      .name {{ font-family: {SANS}; font-size: 86px; font-weight: 800; letter-spacing: -0.035em; fill: {TXT_PRI}; }}
      .role {{ font-family: {SANS}; font-size: 26px; font-weight: 500; letter-spacing: -0.015em; fill: #D4D4D8; }}
      .pill-t {{ font-family: {SANS}; font-size: 12.5px; font-weight: 500; fill: {TXT_PRI}; }}
      .tick {{ font-family: {MONO}; font-size: 12px; font-weight: 500; letter-spacing: 0.13em; fill: {TXT_SEC}; }}
      @keyframes stageUp {{ 0% {{ opacity: 0; transform: translateY(12px) scale(0.995); }} 100% {{ opacity: 1; transform: translateY(0px) scale(1); }} }}
      @keyframes beaconRing {{ 0% {{ transform: scale(1); opacity: 0.58; }} 75%, 100% {{ transform: scale(2.25); opacity: 0; }} }}
      @keyframes glide {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(-1880px); }} }}
      .h1 {{ animation: stageUp 450ms {EASE_SPRING} 0.05s both; }}
      .h2 {{ animation: stageUp 520ms {EASE_SPRING} 0.14s both; }}
      .h3 {{ animation: stageUp 520ms {EASE_SPRING} 0.24s both; }}
      .beacon {{ transform-box: fill-box; transform-origin: center; animation: beaconRing 2.4s {EASE_OUT} infinite; }}
      .track {{ animation: glide 44s linear infinite; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect width="1200" height="520" fill="#0F0F12"/>
    <image href="{portrait_uri}" x="560" y="0" width="640" height="476" preserveAspectRatio="xMidYMin slice"/>
    <rect width="1200" height="476" fill="url(#fadeL)"/>
    <rect width="1200" height="476" fill="url(#fadeB)"/>

    <text x="48" y="42" class="mono" fill="{TXT_SEC}">@MOHAMMEDJABIR18</text>
    <text x="530" y="42" class="mono" fill="{TXT_MUT}">SYSTEMS · 2027</text>
    <text x="1152" y="42" text-anchor="end" class="mono" fill="{TXT_SEC}">KERALA, INDIA → DUBAI / ABU DHABI</text>
    <line x1="48" y1="62" x2="1152" y2="62" stroke="{BORDER_SUB}" stroke-width="1"/>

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

    <g class="h3">
      <text x="48" y="356" class="role">AI-Native Systems Builder &amp; Automation Architect</text>
      <rect x="48" y="384" width="160" height="34" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="64" cy="401" r="3.5" fill="{GRN_MD}"/>
      <text x="76" y="405" class="pill-t">mohammedjabir.me</text>

      <rect x="220" y="384" width="234" height="34" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="236" cy="401" r="3.5" fill="{RED_MD}"/>
      <text x="248" y="405" class="pill-t">CUBIX · Greenara · InvoiceFlow</text>

      <rect x="466" y="384" width="212" height="34" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="482" cy="401" r="3.5" fill="{CYN_MD}"/>
      <text x="494" y="405" class="pill-t">Next.js · Rust · Docker · n8n</text>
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
# 02. FULL GITHUB AVATAR + GREENARA 14s SKELETON-TO-LIVE ODOMETER BENTO
# ---------------------------------------------------------------------------
def build_pixel_identity_hero(avatar_path: Path, m: dict) -> str:
    phase = 0.0
    avatar_uri = render_full_github_avatar_matrix(avatar_path, grid_n=48)

    wm_rects = []
    wx, wy = 282.0, 58.0
    sq, sgap = 6.0, 1.8
    step_w = sq + sgap
    for idx_ch, ch in enumerate("MOHAMMED JABIR"):
        glyph = FONT_5X7[ch]
        w_cols = len(glyph[0])
        is_second = idx_ch >= 9
        for r, row in enumerate(glyph):
            for c, bit in enumerate(row):
                if bit == "1":
                    fill = (GRN_HI if r <= 2 else GRN_MD) if not is_second else (RED_HI if r <= 2 else RED_MD)
                    wm_rects.append(f'<rect x="{wx + c * step_w:.1f}" y="{wy + r * step_w:.1f}" width="{sq}" height="{sq}" rx="1.4" fill="{fill}"/>')
        wx += (w_cols + 1) * step_w

    c1_d, c1_el = svg_odometer("k1", "id_", str(m["total_year"]), 340, 214, 20, TXT_PRI, phase_s=phase)
    c2_d, c2_el = svg_odometer("k2", "id_", str(m["repos"]), 634, 214, 20, TXT_PRI, phase_s=phase + 0.08)
    c3_d, c3_el = svg_odometer("k3", "id_", f'{m["longest_streak"]}d', 928, 214, 20, TXT_PRI, phase_s=phase + 0.16)

    m1_d, m1_el = svg_glass_medallion("gm1", 310, 214, 16, GRN_MD, f'<polyline points="303,217 308,211 312,215 317,209" fill="none" stroke="{GRN_HI}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    m2_d, m2_el = svg_glass_medallion("gm2", 604, 214, 16, RED_MD, f'<rect x="598" y="208" width="12" height="12" rx="2.5" fill="none" stroke="{RED_HI}" stroke-width="1.7"/><line x1="601" y1="214" x2="607" y2="214" stroke="{RED_HI}" stroke-width="1.5" stroke-linecap="round"/>')
    m3_d, m3_el = svg_glass_medallion("gm3", 898, 214, 16, CYN_MD, f'<path d="M 898 206 L 894 214 L 899 214 L 897 222 L 903 213 L 898 213 Z" fill="none" stroke="{CYN_HI}" stroke-width="1.5" stroke-linejoin="round"/>')

    sp1 = svg_mini_spark_bars(504, 229, [26, 48, 38, 82, 64], GRN_MD, phase)
    sp2 = svg_mini_spark_bars(798, 229, [30, 42, 68, 52, 85], RED_MD, phase + 0.08)
    sp3 = svg_mini_spark_bars(1118, 229, [22, 36, 94, 54, 46], CYN_MD, phase + 0.16)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="264" viewBox="0 0 1200 264" role="img" aria-label="Mohammed Jabir — Full GitHub Avatar Identity Bento">
  <defs>
    <clipPath id="avClip"><rect x="22" y="22" width="220" height="220" rx="12"/></clipPath>
    <clipPath id="idClip"><rect width="1200" height="264" rx="20"/></clipPath>
    {skel_shimmer_defs("id")}
    {c1_d}{c2_d}{c3_d}{m1_d}{m2_d}{m3_d}
    <style>
      .mono {{ font-family: {MONO}; font-size: 11.5px; }}
      .sub {{ font-family: {SANS}; font-size: 16.5px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .meta {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_SEC}; }}
      .kpi-l {{ font-family: {SANS}; font-size: 11.5px; fill: {TXT_MUT}; }}
      @keyframes sparkCycle {{
        0%, 10% {{ transform: scaleY(0); }}
        18%, 93% {{ transform: scaleY(1); }}
        100% {{ transform: scaleY(0); }}
      }}
      .spark-rise {{ animation: sparkCycle {CYCLE_S}s {EASE_SPRING} infinite both; }}
      {skel_cycle_css(phase)}
      {odometer_cycle_css("id_", 24.8, phase)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g clip-path="url(#idClip)">
    <rect width="1200" height="264" fill="{BG_CARD}"/>

    <!-- Greenara Skeleton Loading State (0% - 10% of 14s cycle) -->
    <g class="skel-layer">
      <rect x="22" y="22" width="220" height="220" rx="12" fill="{BG_SKEL}"/>
      <rect x="282" y="30" width="220" height="14" rx="6" fill="{BG_SKEL}"/>
      <rect x="282" y="58" width="540" height="52" rx="10" fill="{BG_SKEL}"/>
      <rect x="282" y="128" width="380" height="16" rx="6" fill="{BG_SKEL}"/>
      <rect x="282" y="152" width="520" height="12" rx="5" fill="{BG_SKEL}"/>
      <rect x="282" y="184" width="278" height="58" rx="12" fill="{BG_SKEL}"/>
      <rect x="576" y="184" width="278" height="58" rx="12" fill="{BG_SKEL}"/>
      <rect x="870" y="184" width="306" height="58" rx="12" fill="{BG_SKEL}"/>
      <rect width="540" height="264" fill="url(#skG_id)" class="skel-gloss"/>
    </g>

    <!-- Live Settled Bento Layer (10% - 94% calm hold!) -->
    <g class="live-layer">
      <rect x="21" y="21" width="222" height="222" rx="13" fill="{BG_APP}" stroke="{BORDER}" stroke-width="1"/>
      <g clip-path="url(#avClip)">
        <image href="{avatar_uri}" x="22" y="22" width="220" height="220" image-rendering="pixelated"/>
      </g>

      <text x="282" y="40" class="mono" fill="{CYN_MD}">~/mohammedjabir18</text>
      <text x="424" y="40" class="mono" fill="{TXT_MUT}">·  48×48 full github avatar</text>
      {''.join(wm_rects)}
      <text x="282" y="140" class="sub">AI-Native Systems Builder &amp; Automation Architect</text>
      <text x="282" y="162" class="meta">Next.js · TypeScript · Fastify &amp; PostgreSQL RLS · Rust/Tauri · Docker &amp; Coolify VPS · n8n &amp; MCP</text>

      <rect x="282" y="184" width="278" height="58" rx="12" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>
      {m1_el}{c1_el}<text x="340" y="232" class="kpi-l">contributions · 12m</text>{sp1}

      <rect x="576" y="184" width="278" height="58" rx="12" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>
      {m2_el}{c2_el}<text x="634" y="232" class="kpi-l">public repositories</text>{sp2}

      <rect x="870" y="184" width="306" height="58" rx="12" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>
      {m3_el}{c3_el}<text x="928" y="232" class="kpi-l">streak · peak {m["best_count"]}/day</text>{sp3}
    </g>
  </g>
  <rect x="0.5" y="0.5" width="1199" height="263" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 03. ABOUT · GIT LOG (Greenara TableSkeleton -> Directional Row Arrival)
# ---------------------------------------------------------------------------
def build_about_gitlog(m: dict) -> str:
    phase = 1.0
    commits = [
        ("a1e086d", "HEAD → main", "AI-Native Systems Builder & Automation Architect · Next.js, Rust/Tauri, n8n, MCP", "now", GRN_MD, True),
        ("9bd2c18", "flagships", "Shipped CUBIX UAE PINT-AE ERP, Greenara Field PWA (612 req/s) & NexApply UAE OS", "production", RED_MD, False),
        ("6d219dc", "infra-vps", "Orchestrated Docker, Coolify VPS, self-hosted n8n + PostgreSQL & Cloudflare Edge SSL", "live", CYN_MD, False),
        ("5ce00f7", "open-source", "Published InvoiceFlow, BillZen, Spendly GCC Cashbooks & tabby-mcp-server (MIT)", "UAE / GCC", GRN_MD, False),
        ("1b5991b", "telemetry", f'{m["total_year"]} contributions · {m["longest_streak"]}-day streak · peak {m["best_count"]}/day ({m["best_label"]})', "12 months", RED_MD, False),
        ("83e0be1", "deploy-uae", "Spec-driven full-stack & AI systems delivery · Available immediately (Remote / UAE)", "UAE 2027", CYN_MD, False),
    ]
    rows, skel_rows = [], []
    for i, (sha, tag, msg, when, col, active) in enumerate(commits):
        y = 104 + i * 32
        delay = phase + i * 0.06
        bg = f'<rect x="66" y="{y - 18}" width="1104" height="28" rx="8" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>' if active else ""
        skel_rows.append(f'<rect x="34" y="{y - 16}" width="{1080 - (i % 3) * 90}" height="22" rx="7" fill="{BG_SKEL}"/>')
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
    {skel_shimmer_defs("ab")}
    <style>
      .title {{ font-family: {SANS}; font-size: 15px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .mono {{ font-family: {MONO}; font-size: 12px; font-variant-numeric: tabular-nums; }}
      .tag {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; }}
      .msg {{ font-family: {SANS}; font-size: 13px; fill: #E4E4E7; }}
      @keyframes rowSlide {{
        0%, 9.5% {{ opacity: 0; transform: translateX(14px); }}
        15.5%, 93% {{ opacity: 1; transform: translateX(0px); }}
        100% {{ opacity: 0; transform: translateX(0px); }}
      }}
      @keyframes railCycle {{
        0%, 9.5% {{ stroke-dashoffset: 1; }}
        17%, 93% {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 1; }}
      }}
      .row {{ animation: rowSlide {CYCLE_S}s {EASE_SPRING} infinite both; }}
      .rail {{ stroke-dasharray: 1; animation: railCycle {CYCLE_S}s {EASE_SPRING} {phase:.2f}s infinite both; }}
      {skel_cycle_css(phase)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g clip-path="url(#abClip)">
    <rect width="1200" height="298" fill="{BG_CARD}"/>
    <text x="34" y="38" class="title">About</text>
    <text x="88" y="38" class="mono" fill="{TXT_MUT}">git log --graph --oneline</text>
    <text x="1156" y="38" text-anchor="end" class="mono" fill="{TXT_MUT}">6 milestones</text>
    <line x1="34" y1="56" x2="1166" y2="56" stroke="{BORDER_SUB}" stroke-width="1"/>

    <g class="skel-layer">
      {''.join(skel_rows)}
      <rect width="540" height="298" fill="url(#skG_ab)" class="skel-gloss"/>
    </g>

    <g class="live-layer">
      <path pathLength="1" d="M 46 98 L 46 264" stroke="#2E2E35" stroke-width="1.6" fill="none" class="rail"/>
      {''.join(rows)}
    </g>
  </g>
  <rect x="0.5" y="0.5" width="1199" height="297" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 04. POWERS · MODERN PRODUCTION TECH STACK (Greenara 20-Segment Capsule Cascade)
# ---------------------------------------------------------------------------
def build_powers_tech_stack() -> str:
    phase = 2.0
    powers = [
        ("Next.js, React & TypeScript", "App Router, Offline PWAs & D3Motion UI", 94, GRN_MD, "NX"),
        ("Self-Hosted n8n & AI Agents", "Instance-Level MCP & guardrailed flows", 92, RED_MD, "N8N"),
        ("Docker, Coolify & Cloudflare", "VPS container orchestration, SSL & edge", 90, CYN_MD, "OPS"),
        ("MCP Servers & LLM Tooling", "Model Context Protocol & agentic systems", 88, RED_HI, "MCP"),
        ("Fastify, PostgreSQL RLS & APIs", "Multi-tenant isolation & OpenAPI backends", 86, GRN_HI, "DB"),
        ("Rust / Tauri 2 & Native Builds", "Offline SQLite & signed desktop/Android APKs", 84, CYN_HI, "RS"),
    ]

    bar_x = 408.0
    bar_max_w = 672.0
    n_caps = 20
    cap_gap = 5.0
    cap_w = (bar_max_w - (n_caps - 1) * cap_gap) / n_caps

    extra_defs, rows_svg, skel_rows = [], [], []
    for i, (name, sub, pct, col, code) in enumerate(powers):
        ry = 104 + i * 50
        row_phase = phase + i * 0.07
        cx, cy = 53.0, ry

        skel_rows.append(
            f'<circle cx="{cx}" cy="{cy}" r="17" fill="{BG_SKEL}"/>'
            f'<rect x="86" y="{ry - 12}" width="210" height="12" rx="5" fill="{BG_SKEL}"/>'
            f'<rect x="86" y="{ry + 5}" width="160" height="9" rx="4" fill="{BG_SKEL}"/>'
            f'<rect x="{bar_x}" y="{ry - 4.5}" width="{bar_max_w:.0f}" height="9" rx="4.5" fill="{BG_SKEL}"/>'
            f'<rect x="1118" y="{ry - 7}" width="38" height="14" rx="5" fill="{BG_SKEL}"/>'
        )

        if code == "N8N":
            ico = (
                f'<circle cx="{cx - 6}" cy="{cy}" r="2.5" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<circle cx="{cx + 6}" cy="{cy - 5}" r="2.5" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<circle cx="{cx + 6}" cy="{cy + 5}" r="2.5" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<path d="M {cx - 3.5} {cy} C {cx} {cy}, {cx} {cy - 5}, {cx + 3.5} {cy - 5} M {cx - 3.5} {cy} C {cx} {cy}, {cx} {cy + 5}, {cx + 3.5} {cy + 5}" fill="none" stroke="{col}" stroke-width="1.6" stroke-linecap="round"/>'
            )
        elif code == "MCP":
            ico = (
                f'<circle cx="{cx}" cy="{cy}" r="4.2" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<path d="M {cx - 8} {cy} L {cx - 4.5} {cy} M {cx + 4.5} {cy} L {cx + 8} {cy} M {cx} {cy - 8} L {cx} {cy - 4.5} M {cx} {cy + 4.5} L {cx} {cy + 8}" stroke="{col}" stroke-width="1.7" stroke-linecap="round"/>'
            )
        elif code == "OPS":
            ico = (
                f'<rect x="{cx - 7.5}" y="{cy - 6.5}" width="15" height="5.2" rx="1.8" fill="none" stroke="{col}" stroke-width="1.6"/>'
                f'<rect x="{cx - 7.5}" y="{cy + 1.3}" width="15" height="5.2" rx="1.8" fill="none" stroke="{col}" stroke-width="1.6"/>'
                f'<circle cx="{cx - 4.2}" cy="{cy - 3.9}" r="1" fill="{col}"/><circle cx="{cx - 4.2}" cy="{cy + 3.9}" r="1" fill="{col}"/>'
            )
        else:
            ico = f'<text x="{cx}" y="{cy + 4.2}" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{col}">{code}</text>'

        md_def, md_el = svg_glass_medallion(f"pw{i}", cx, cy, 17, col, ico)
        extra_defs.append(md_def)

        caps = []
        pct_per_cap = 100.0 / n_caps
        for c_idx in range(n_caps):
            seg_start = c_idx * pct_per_cap
            fill_frac = max(0.0, min(1.0, (pct - seg_start) / pct_per_cap))
            sx = bar_x + c_idx * (cap_w + cap_gap)
            sy = ry - 4.5
            caps.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{cap_w:.1f}" height="9" rx="4.5" fill="{BG_TRACK}"/>')
            if fill_frac > 0:
                fw = cap_w * fill_frac
                c_dly = row_phase + c_idx * 0.022
                caps.append(
                    f'<g class="cap-fill" style="transform-origin:{sx:.1f}px {ry:.1f}px;animation-delay:{c_dly:.3f}s">'
                    f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{fw:.1f}" height="9" rx="4.5" fill="{col}"/>'
                    f'</g>'
                )

        odo_def, odo_el = svg_odometer(f"pw_{i}", "pw_", f"{pct}%", 1158, ry + 5, 14, "#E4E4E7", phase_s=row_phase, anchor="end", font_weight=600)
        extra_defs.append(odo_def)
        rows_svg.append(
            f'<g>{md_el}<text x="86" y="{ry - 1}" class="skill">{escape(name)}</text>'
            f'<text x="86" y="{ry + 14}" class="sub">{escape(sub)}</text>{"".join(caps)}{odo_el}</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="408" viewBox="0 0 1200 408" role="img" aria-label="Powers — Modern Production Tech Stack">
  <defs>
    <clipPath id="pwClip"><rect width="1200" height="408" rx="20"/></clipPath>
    {skel_shimmer_defs("pw")}
    {''.join(extra_defs)}
    <style>
      .eyebrow {{ font-family: {MONO}; font-size: 11.5px; font-weight: 600; letter-spacing: 0.16em; fill: {TXT_SEC}; }}
      .meta {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_MUT}; }}
      .skill {{ font-family: {SANS}; font-size: 14.5px; font-weight: 600; fill: {TXT_PRI}; }}
      .sub {{ font-family: {SANS}; font-size: 11.5px; fill: {TXT_MUT}; }}
      @keyframes capCycle {{
        0%, 10% {{ transform: scaleX(0); }}
        17%, 93.5% {{ transform: scaleX(1); }}
        100% {{ transform: scaleX(0); }}
      }}
      .cap-fill {{ animation: capCycle {CYCLE_S}s {EASE_SPRING} infinite both; }}
      {skel_cycle_css(phase)}
      {odometer_cycle_css("pw_", 17.36, phase)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g clip-path="url(#pwClip)">
    <rect width="1200" height="408" fill="{BG_CARD}"/>
    <text x="36" y="42" class="eyebrow">POWERS · PRODUCTION STACK</text>
    <text x="1158" y="42" text-anchor="end" class="meta">20-segment capsule telemetry</text>
    <line x1="36" y1="62" x2="1164" y2="62" stroke="{BORDER_SUB}" stroke-width="1"/>

    <g class="skel-layer">
      {''.join(skel_rows)}
      <rect width="540" height="408" fill="url(#skG_pw)" class="skel-gloss"/>
    </g>

    <g class="live-layer">
      {''.join(rows_svg)}
    </g>
  </g>
  <rect x="0.5" y="0.5" width="1199" height="407" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 04B. LANGUAGES · GREENARA 3D SCULPTED PIE CHART (EXACT `portfolio-3d-pie.tsx` PORT!)
# ---------------------------------------------------------------------------
def build_languages_3d_pie() -> str:
    phase = 3.0
    # Real modern production languages across CUBIX, Greenara, InvoiceFlow, BillZen, Spendly, tabby-mcp-server
    slices_spec = [
        ("ts", "TypeScript", 44, "Next.js 16 · React 19 · Fastify · MCP", "#34D399", "#065F46", GRN_MD),
        ("rs", "Rust", 18, "Tauri 2 multi-crate backends · SQLite", "#F43F5E", "#881337", RED_MD),
        ("js", "JavaScript / Node", 14, "Edge workers · automation · tooling", "#38BDF8", "#0369A1", CYN_MD),
        ("kt", "Kotlin", 10, "Android Jetpack Compose · Spendly", "#FB7185", "#9F1239", RED_HI),
        ("py", "Python", 8, "AI agent orchestration & scripts", "#22C55E", "#14532D", GRN_HI),
        ("sql", "SQL & Docker / Shell", 6, "PostgreSQL 18 RLS · Coolify VPS", "#7DD3FC", "#0C4A6E", CYN_HI),
    ]

    cx, cy = 266.0, 212.0
    r_out = 152.0
    tilt = 0.60
    wall_h = 26.0
    start_cursor = -math.pi / 2.0 + 0.18
    total = sum(s[2] for s in slices_spec)

    computed = []
    for sid, label, pct, desc, top_col, side_col, dot_col in slices_spec:
        sweep = (pct / total) * (2.0 * math.pi)
        a0 = start_cursor
        a1 = start_cursor + sweep
        mid = (a0 + a1) / 2.0
        start_cursor = a1

        is_lead = (sid == "ts")
        contour = build_rounded_pie_wedge(a0, a1, r_out, cr_target=10.0)
        # Base position (lead slice will animate smoothly outward & upward via CSS pop!)
        projected = [(cx + px, cy + py * tilt) for px, py in contour]
        walls = build_front_extrusion_walls(projected, wall_h)
        lx = cx + math.cos(mid) * (r_out * 0.58)
        ly = cy + math.sin(mid) * (r_out * 0.58) * tilt
        pop_dx = math.cos(mid) * 14.0 if is_lead else 0.0
        pop_dy = math.sin(mid) * 14.0 * tilt - 10.0 if is_lead else 0.0

        computed.append({
            "id": sid, "label": label, "pct": pct, "desc": desc,
            "top": top_col, "side": side_col, "dot": dot_col,
            "mid": mid, "depth": math.sin(mid), "is_lead": is_lead,
            "top_path": pts_to_path(projected), "walls": walls,
            "lx": lx, "ly": ly, "pop_dx": pop_dx, "pop_dy": pop_dy,
        })

    # Greenara Painter's Order: rear slices first -> front slices -> lead popped slice LAST!
    ordered = sorted(computed, key=lambda s: (1 if s["is_lead"] else 0, s["depth"]))

    lead_dx = next(s["pop_dx"] for s in computed if s["is_lead"])
    lead_dy = next(s["pop_dy"] for s in computed if s["is_lead"])

    pie_svg = []
    for idx_s, s in enumerate(ordered):
        walls_xml = "".join(f'<path d="{wp}" fill="{s["side"]}"/>' for wp in s["walls"])
        lbl_xml = (
            f'<text x="{s["lx"]:.1f}" y="{s["ly"] + 4.5:.1f}" text-anchor="middle" '
            f'font-family="{SANS}" font-size="13" font-weight="800" fill="#09090B">{s["pct"]}%</text>'
            if s["pct"] >= 10 else ""
        )
        cls = "lead-pop" if s["is_lead"] else "wedge-in"
        dly = phase + (0.20 if s["is_lead"] else idx_s * 0.045)
        pie_svg.append(
            f'<g class="{cls}" style="animation-delay:{dly:.3f}s">'
            f'{walls_xml}<path d="{s["top_path"]}" fill="{s["top"]}"/>{lbl_xml}'
            f'<title>{escape(s["label"])}: {s["pct"]}%</title></g>'
        )

    # Right side: Greenara Legend Breakdown Cards with OdometerNumber percentages
    odo_defs, legend_svg, skel_leg = [], [], []
    for i, (sid, label, pct, desc, top_col, side_col, dot_col) in enumerate(slices_spec):
        ry = 114 + i * 48
        is_lead = (sid == "ts")
        row_bg = f'<rect x="576" y="{ry - 19}" width="584" height="40" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>' if is_lead else f'<rect x="576" y="{ry - 19}" width="584" height="40" rx="10" fill="#141418" stroke="{BORDER_SUB}" stroke-width="1"/>'
        skel_leg.append(f'<rect x="576" y="{ry - 19}" width="584" height="40" rx="10" fill="{BG_SKEL}"/>')

        od_d, od_el = svg_odometer(f"lg_{i}", "lg_", f"{pct}%", 1142, ry + 5, 14, top_col if is_lead else "#E4E4E7", phase_s=phase + i * 0.06, anchor="end", font_weight=700)
        odo_defs.append(od_d)

        # Mini inline share bar inside each legend row (Greenara style!)
        bar_w = round((pct / 44.0) * 116.0, 1)
        legend_svg.append(
            f'<g>{row_bg}'
            f'<circle cx="598" cy="{ry + 1}" r="5" fill="{top_col}"/>'
            f'<text x="614" y="{ry - 1}" class="l-name">{escape(label)}</text>'
            f'<text x="614" y="{ry + 13}" class="l-desc">{escape(desc)}</text>'
            f'<rect x="964" y="{ry - 3}" width="116" height="6" rx="3" fill="{BG_TRACK}"/>'
            f'<rect x="964" y="{ry - 3}" width="{bar_w}" height="6" rx="3" fill="{top_col}"/>'
            f'{od_el}</g>'
        )

    md_d, md_el = svg_glass_medallion(
        "piehd", 52, 42, 16, GRN_MD,
        f'<circle cx="52" cy="42" r="7" fill="none" stroke="{GRN_HI}" stroke-width="1.6"/>'
        f'<path d="M 52 35 L 52 42 L 58 45" fill="none" stroke="{GRN_HI}" stroke-width="1.6" stroke-linecap="round"/>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="444" viewBox="0 0 1200 444" role="img" aria-label="Languages — Greenara 3D Sculpted Pie Breakdown">
  <defs>
    <clipPath id="pieClip"><rect width="1200" height="444" rx="20"/></clipPath>
    {skel_shimmer_defs("pie")}
    {md_d}{''.join(odo_defs)}
    <style>
      .title {{ font-family: {SANS}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.015em; fill: {TXT_PRI}; }}
      .meta {{ font-family: {SANS}; font-size: 12px; fill: {TXT_MUT}; }}
      .mono {{ font-family: {MONO}; font-size: 11px; }}
      .l-name {{ font-family: {SANS}; font-size: 13.5px; font-weight: 600; fill: {TXT_PRI}; }}
      .l-desc {{ font-family: {SANS}; font-size: 11px; fill: {TXT_MUT}; }}
      @keyframes leadPop {{
        0%, 11% {{ transform: translate(0px, 0px); }}
        19%, 92% {{ transform: translate({lead_dx:.1f}px, {lead_dy:.1f}px); }}
        100% {{ transform: translate(0px, 0px); }}
      }}
      @keyframes wedgeIn {{
        0%, 9.5% {{ opacity: 0; transform: translateY(10px); }}
        15.5%, 93% {{ opacity: 1; transform: translateY(0px); }}
        100% {{ opacity: 0; transform: translateY(0px); }}
      }}
      .lead-pop {{ animation: leadPop {CYCLE_S}s {EASE_SPRING} infinite both; }}
      .wedge-in {{ animation: wedgeIn {CYCLE_S}s {EASE_SPRING} infinite both; }}
      {skel_cycle_css(phase)}
      {odometer_cycle_css("lg_", 17.36, phase)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g clip-path="url(#pieClip)">
    <rect width="1200" height="444" fill="{BG_CARD}"/>

    <!-- Greenara Header with GlassMedallion + Perspective Indicator Pill -->
    {md_el}
    <text x="80" y="39" class="title">Languages · 3D Breakdown</text>
    <text x="80" y="55" class="meta">Sculpted 3D distribution across shipped full-stack, native &amp; AI systems</text>
    <rect x="1038" y="28" width="122" height="28" rx="9" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
    <rect x="1042" y="32" width="56" height="20" rx="6" fill="#27272A"/>
    <text x="1070" y="46" text-anchor="middle" class="mono" fill="{TXT_PRI}" font-weight="700">3D</text>
    <text x="1128" y="46" text-anchor="middle" class="mono" fill="{TXT_MUT}">6 langs</text>
    <line x1="36" y1="74" x2="1164" y2="74" stroke="{BORDER_SUB}" stroke-width="1"/>

    <!-- Skeleton Loading Layer -->
    <g class="skel-layer">
      <rect x="36" y="94" width="504" height="316" rx="16" fill="#141418" stroke="{BORDER_SUB}" stroke-width="1"/>
      <ellipse cx="288" cy="222" rx="146" ry="88" fill="{BG_SKEL}"/>
      <rect x="58" y="352" width="460" height="40" rx="10" fill="{BG_SKEL}"/>
      {''.join(skel_leg)}
      <rect width="540" height="444" fill="url(#skG_pie)" class="skel-gloss"/>
    </g>

    <!-- Live Sculpted 3D Pie + Bencho Focal Readout + Legend -->
    <g class="live-layer">
      <rect x="36" y="94" width="504" height="316" rx="16" fill="#141418" stroke="{BORDER_SUB}" stroke-width="1"/>
      <!-- Soft contact shadow under 3D pie -->
      <ellipse cx="268" cy="242" rx="150" ry="88" fill="#000000" fill-opacity="0.34"/>
      {''.join(pie_svg)}

      <!-- Greenara Bencho-Style Live Focal Readout Pill -->
      <rect x="58" y="348" width="460" height="44" rx="11" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="78" cy="370" r="4.5" fill="#34D399"/>
      <text x="92" y="366" class="l-name" font-size="12.5">Primary · TypeScript</text>
      <text x="92" y="381" class="l-desc">Next.js 16 · React 19 · Fastify 5 · MCP Servers</text>
      <text x="502" y="374" text-anchor="end" class="mono" fill="#34D399" font-size="13" font-weight="700">44%</text>

      <!-- Right: 6 Language Breakdown Rows -->
      {''.join(legend_svg)}
    </g>
  </g>
  <rect x="0.5" y="0.5" width="1199" height="443" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 05. STATS PILL BARS + MODERN CORE ALLOCATION (14s Skeleton-to-Live Cycle)
# ---------------------------------------------------------------------------
def build_stats_and_waffle(m: dict) -> str:
    phase = 4.0
    bars = [
        ("Commits", m["commits"], 0.80, GRN_MD),
        ("90d Output", m["last90_total"], 0.94, RED_MD),
        ("Peak Day", m["best_count"], 0.58, CYN_MD),
        ("Streak", m["longest_streak"], 0.48, GRN_MD),
        ("Repos", m["repos"], 0.34, RED_MD),
    ]
    bar_svg, odo_defs, skel_bars = [], [], []
    base_y, max_h = 248.0, 144.0
    for bi, (label, val, frac, col) in enumerate(bars):
        bx = 64 + bi * 102
        bh = max_h * frac
        by = base_y - bh
        delay = phase + bi * 0.07
        od_d, od_el = svg_odometer(f"st_{bi}", "st_", str(val), bx + 18, by - 10, 14, TXT_PRI, phase_s=delay, anchor="middle", font_weight=700)
        odo_defs.append(od_d)
        skel_bars.append(f'<rect x="{bx}" y="{base_y - max_h:.0f}" width="36" height="{max_h:.0f}" rx="10" fill="{BG_SKEL}"/>')
        bar_svg.append(
            f'<rect x="{bx}" y="{base_y - max_h:.0f}" width="36" height="{max_h:.0f}" rx="10" fill="{BG_TILE}"/>'
            f'<g class="bar-rise" style="transform-origin:{bx + 18}px {base_y}px;animation-delay:{delay:.3f}s">'
            f'  <rect x="{bx}" y="{by:.1f}" width="36" height="{bh:.1f}" rx="10" fill="{col}"/>'
            f'</g>'
            f'{od_el}'
            f'<text x="{bx + 18}" y="272" text-anchor="middle" class="lbl">{label}</text>'
        )

    slices = [
        ("Next.js / TS & Systems UI", 28, GRN_MD),
        ("n8n, AI Agents & MCP", 24, RED_MD),
        ("Docker, Coolify & Edge", 20, CYN_MD),
        ("PostgreSQL & Fastify APIs", 16, RED_HI),
        ("Rust / Tauri & Native", 12, GRN_HI),
    ]
    cell_colors = []
    for _, count, col in slices:
        cell_colors.extend([col] * count)

    waffle_rects = [
        f'<rect x="{646 + (i % 10) * 18}" y="{86 + (i // 10) * 18}" width="13.5" height="13.5" rx="3" fill="{col}"/>'
        for i, col in enumerate(cell_colors)
    ]
    legend_svg = [
        f'<rect x="854" y="{108 + si * 33 - 9}" width="10" height="10" rx="3" fill="{col}"/>'
        f'<text x="874" y="{108 + si * 33}" class="leg">{escape(name)}</text>'
        f'<text x="1160" y="{108 + si * 33}" text-anchor="end" class="pct">{pct}%</text>'
        for si, (name, pct, col) in enumerate(slices)
    ]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="316" viewBox="0 0 1200 316" role="img" aria-label="Mohammed Jabir — Output Metrics and Core Allocation Matrix">
  <defs>
    <clipPath id="stClip"><rect width="1200" height="316" rx="20"/></clipPath>
    {skel_shimmer_defs("st")}
    {''.join(odo_defs)}
    <style>
      .title {{ font-family: {SANS}; font-size: 15px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .meta {{ font-family: {SANS}; font-size: 12px; fill: {TXT_MUT}; }}
      .lbl {{ font-family: {SANS}; font-size: 11.5px; fill: {TXT_SEC}; }}
      .leg {{ font-family: {SANS}; font-size: 13px; fill: #E4E4E7; }}
      .pct {{ font-family: {SANS}; font-size: 12.5px; font-weight: 600; font-variant-numeric: tabular-nums; fill: {TXT_SEC}; }}
      @keyframes barCycle {{
        0%, 10% {{ transform: scaleY(0); }}
        18%, 93.5% {{ transform: scaleY(1); }}
        100% {{ transform: scaleY(0); }}
      }}
      .bar-rise {{ animation: barCycle {CYCLE_S}s {EASE_SPRING} infinite both; }}
      {skel_cycle_css(phase)}
      {odometer_cycle_css("st_", 17.36, phase)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <rect x="0" y="0" width="588" height="316" rx="20" fill="{BG_CARD}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="612" y="0" width="588" height="316" rx="20" fill="{BG_CARD}" stroke="{BORDER}" stroke-width="1"/>

  <text x="32" y="38" class="title">Output Metrics</text>
  <text x="556" y="38" text-anchor="end" class="meta">Last 12 months · relative scale</text>
  <line x1="32" y1="56" x2="556" y2="56" stroke="{BORDER_SUB}" stroke-width="1"/>

  <text x="646" y="38" class="title">Core Allocation</text>
  <text x="1164" y="38" text-anchor="end" class="meta">10×10 systems matrix</text>
  <line x1="646" y1="56" x2="1164" y2="56" stroke="{BORDER_SUB}" stroke-width="1"/>

  <g clip-path="url(#stClip)">
    <g class="skel-layer">
      {''.join(skel_bars)}
      <rect x="646" y="86" width="176" height="176" rx="10" fill="{BG_SKEL}"/>
      <rect x="854" y="96" width="300" height="18" rx="6" fill="{BG_SKEL}"/>
      <rect x="854" y="130" width="270" height="18" rx="6" fill="{BG_SKEL}"/>
      <rect x="854" y="164" width="285" height="18" rx="6" fill="{BG_SKEL}"/>
      <rect x="854" y="198" width="250" height="18" rx="6" fill="{BG_SKEL}"/>
      <rect x="854" y="232" width="260" height="18" rx="6" fill="{BG_SKEL}"/>
      <rect width="540" height="316" fill="url(#skG_st)" class="skel-gloss"/>
    </g>

    <g class="live-layer">
      {''.join(bar_svg)}
      <text x="294" y="298" text-anchor="middle" class="meta">Real GitHub GraphQL · Zero synthetic inflation</text>
      {''.join(waffle_rects)}
      {''.join(legend_svg)}
      <text x="646" y="292" class="meta">1 square = 1% active focus across modern stack</text>
    </g>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 06. ACTIVITY 90-DAY CURVE (14s Greenara Skeleton -> Odometer + Curve Draw-In)
# ---------------------------------------------------------------------------
def build_activity_cyan_panel(m: dict) -> str:
    phase = 5.0
    last90 = m["last90"]
    max_v = max(d["contributionCount"] for d in last90) or 10
    y_ceil = int(math.ceil(max_v / 20.0) * 20)
    x0, x1 = 68.0, 1152.0
    y0, y1 = 160.0, 316.0
    pw, ph = x1 - x0, y1 - y0

    pts = [(x0 + (i / (len(last90) - 1)) * pw, y1 - (d["contributionCount"] / y_ceil) * ph, d["date"], d["contributionCount"]) for i, d in enumerate(last90)]

    def smooth(points):
        segs = [f"M {points[0][0]:.1f} {points[0][1]:.1f}"]
        for i in range(len(points) - 1):
            p0, p1, p2, p3 = points[max(0, i - 1)], points[i], points[i + 1], points[min(len(points) - 1, i + 2)]
            c1x, c1y = p1[0] + (p2[0] - p0[0]) / 6.0, max(y0, min(y1, p1[1] + (p2[1] - p0[1]) / 6.0))
            c2x, c2y = p2[0] - (p3[0] - p1[0]) / 6.0, max(y0, min(y1, p2[1] - (p3[1] - p1[1]) / 6.0))
            segs.append(f"C {c1x:.1f} {c1y:.1f}, {c2x:.1f} {c2y:.1f}, {p2[0]:.1f} {p2[1]:.1f}")
        return " ".join(segs)

    line_d = smooth(pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f} {y1:.1f} L {pts[0][0]:.1f} {y1:.1f} Z"
    peak = max(pts, key=lambda p: p[3])

    glines = [
        f'<line x1="{x0}" y1="{y1 - (k / 4.0) * ph:.1f}" x2="{x1}" y2="{y1 - (k / 4.0) * ph:.1f}" stroke="{BORDER_SUB}" stroke-width="1" stroke-dasharray="3 5"/>'
        f'<text x="{x0 - 14}" y="{y1 - (k / 4.0) * ph + 4:.1f}" text-anchor="end" class="axis">{int(round(y_ceil * k / 4.0))}</text>'
        for k in range(5)
    ]

    m_ticks, seen_m = [], set()
    for px, _, dt, _ in pts:
        ym = dt[:7]
        if ym not in seen_m and int(dt[8:10]) <= 5:
            seen_m.add(ym)
            m_ticks.append(f'<text x="{px:.1f}" y="{y1 + 24}" text-anchor="middle" class="axis">{MONTHS_SHORT[int(dt[5:7])]}</text>')

    pill_x = peak[0] + 18 if peak[0] < 930 else peak[0] - 200
    pill_y = max(peak[1] - 16, 138)

    o1_d, o1_el = svg_odometer("a1", "ac_", str(m["last90_total"]), 38, 88, 32, CYN_MD, phase_s=phase)
    o2_d, o2_el = svg_odometer("a2", "ac_", str(m["last90_active"]), 328, 88, 32, TXT_PRI, phase_s=phase + 0.08)
    o3_d, o3_el = svg_odometer("a3", "ac_", str(m["best_count"]), 604, 88, 32, RED_HI, phase_s=phase + 0.16)
    o4_d, o4_el = svg_odometer("a4", "ac_", f'{m["longest_streak"]}d', 876, 88, 32, GRN_MD, phase_s=phase + 0.24)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="370" viewBox="0 0 1200 370" role="img" aria-label="Mohammed Jabir — 90-Day Contribution Activity">
  <defs>
    <clipPath id="acClip"><rect width="1200" height="370" rx="20"/></clipPath>
    {skel_shimmer_defs("ac")}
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
      @keyframes curveCycle {{
        0%, 10% {{ stroke-dashoffset: 1; }}
        20%, 93% {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 1; }}
      }}
      @keyframes tipCycle {{
        0%, 15% {{ opacity: 0; transform: translateY(6px); }}
        21%, 92.5% {{ opacity: 1; transform: translateY(0px); }}
        98%, 100% {{ opacity: 0; transform: translateY(0px); }}
      }}
      .curve {{ stroke-dasharray: 1; animation: curveCycle {CYCLE_S}s {EASE_SPRING} {phase:.2f}s infinite both; }}
      .tip {{ animation: tipCycle {CYCLE_S}s {EASE_SPRING} {phase:.2f}s infinite both; }}
      {skel_cycle_css(phase)}
      {odometer_cycle_css("ac_", 39.68, phase)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g clip-path="url(#acClip)">
    <rect width="1200" height="370" fill="{BG_CARD}"/>
    <text x="38" y="38" class="eyebrow">CONTRIBUTION ACTIVITY · LAST 90 DAYS</text>
    <rect x="1032" y="21" width="128" height="26" rx="13" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
    <text x="1096" y="38" text-anchor="middle" class="axis" style="fill:{TXT_SEC}">{m["total_year"]} / year</text>

    <g class="skel-layer">
      <rect x="38" y="60" width="140" height="34" rx="8" fill="{BG_SKEL}"/>
      <rect x="328" y="60" width="110" height="34" rx="8" fill="{BG_SKEL}"/>
      <rect x="604" y="60" width="110" height="34" rx="8" fill="{BG_SKEL}"/>
      <rect x="876" y="60" width="130" height="34" rx="8" fill="{BG_SKEL}"/>
      <rect x="68" y="158" width="1084" height="162" rx="12" fill="{BG_SKEL}"/>
      <rect width="540" height="370" fill="url(#skG_ac)" class="skel-gloss"/>
    </g>

    <g class="live-layer">
      {o1_el}<text x="38" y="109" class="sub">contributions · 90d</text>
      {o2_el}<text x="328" y="109" class="sub">active days</text>
      {o3_el}<text x="604" y="109" class="sub">best day · {m["best_label"]}</text>
      {o4_el}<text x="876" y="109" class="sub">longest streak ({m["longest_range"]})</text>
      {''.join(glines)}
      <line x1="{peak[0]:.1f}" y1="{peak[1]:.1f}" x2="{peak[0]:.1f}" y2="{y1:.1f}" stroke="{CYN_MD}" stroke-opacity="0.35" stroke-width="1.2" stroke-dasharray="3 4"/>
      <path d="{area_d}" fill="url(#cleanArea)"/>
      <path pathLength="1" d="{line_d}" fill="none" stroke="{CYN_MD}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" class="curve"/>
      <g class="tip">
        <circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="5.5" fill="{BG_CARD}" stroke="{CYN_MD}" stroke-width="2.4"/>
        <rect x="{pill_x:.1f}" y="{pill_y:.1f}" width="178" height="30" rx="9" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
        <circle cx="{pill_x + 16:.1f}" cy="{pill_y + 15:.1f}" r="3.5" fill="{CYN_MD}"/>
        <text x="{pill_x + 30:.1f}" y="{pill_y + 19.5:.1f}" class="pill">Peak · {m["best_label"]} · {m["best_count"]}</text>
      </g>
      {''.join(m_ticks)}
    </g>
  </g>
  <rect x="0.5" y="0.5" width="1199" height="369" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 07. 3D ISOMETRIC CONTRIBUTION CITY (14s Greenara Skeleton -> Rising City Wave)
# ---------------------------------------------------------------------------
def build_contribution_city(m: dict) -> str:
    phase = 6.0
    weeks = m["weeks"]
    tile_w, tile_h = 13.4, 6.7
    origin_x, origin_y = 342.0, 148.0

    def iso(col: float, row: float, z: float = 0.0) -> tuple[float, float]:
        return origin_x + (col - row) * tile_w * 0.96, origin_y + (col + row) * tile_h * 0.72 - z

    base_polys, towers = [], []
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            di, cnt = d["weekday"], d["contributionCount"]
            pts_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in (iso(wi, di), iso(wi + 1, di), iso(wi + 1, di + 1), iso(wi, di + 1)))
            base_polys.append(f'<polygon points="{pts_str}" fill="#141418" stroke="#1F1F26" stroke-width="0.65"/>')
            if cnt > 0:
                h = 8.5 + math.pow(cnt, 0.72) * 7.0
                if cnt >= 25:
                    top_c, left_c, right_c = "#FB7185", "#E11D48", "#881337"
                elif cnt >= 10:
                    top_c, left_c, right_c = ("#F43F5E", "#BE123C", "#7F1D1D") if (wi + di) % 2 == 0 else ("#4ADE80", "#22C55E", "#14532D")
                elif cnt >= 4:
                    top_c, left_c, right_c = "#22C55E", "#16A34A", "#14532D"
                else:
                    top_c, left_c, right_c = "#38BDF8", "#0284C7", "#0C4A6E"
                pad = 0.11
                b0, b1, b2, b3 = iso(wi + pad, di + pad, 0), iso(wi + 1 - pad, di + pad, 0), iso(wi + 1 - pad, di + 1 - pad, 0), iso(wi + pad, di + 1 - pad, 0)
                t0, t1, t2, t3 = iso(wi + pad, di + pad, h), iso(wi + 1 - pad, di + pad, h), iso(wi + 1 - pad, di + 1 - pad, h), iso(wi + pad, di + 1 - pad, h)
                rise_d = phase + min(0.75, wi * 0.014 + di * 0.015)
                towers.append((
                    wi + di,
                    f'<g class="tower-rise" style="animation-delay:{rise_d:.3f}s">'
                    f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in (t3, t2, b2, b3))}" fill="{left_c}"/>'
                    f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in (t2, t1, b1, b2))}" fill="{right_c}"/>'
                    f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in (t0, t1, t2, t3))}" fill="{top_c}"/>'
                    f'<title>{d["date"]}: {cnt} contributions</title></g>'
                ))

    towers.sort(key=lambda item: item[0])
    big_d, big_el = svg_odometer("cty", "ct_", str(m["total_year"]), 44, 108, 48, TXT_PRI, phase_s=phase, font_weight=800)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="476" viewBox="0 0 1200 476" role="img" aria-label="The City I Built This Year — 3D Isometric Contribution Maquette">
  <defs>
    <clipPath id="ctClip"><rect width="1200" height="476" rx="20"/></clipPath>
    {skel_shimmer_defs("ct")}
    {big_d}
    <style>
      .eyebrow {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0.14em; fill: {TXT_MUT}; }}
      .sub {{ font-family: {SANS}; font-size: 13.5px; fill: {TXT_SEC}; }}
      .stat {{ font-family: {SANS}; font-size: 13px; font-variant-numeric: tabular-nums; fill: #E4E4E7; }}
      @keyframes towerCycle {{
        0%, 10% {{ opacity: 0; transform: translateY(16px); }}
        17.5%, 93% {{ opacity: 1; transform: translateY(0px); }}
        100% {{ opacity: 0; transform: translateY(0px); }}
      }}
      .tower-rise {{ animation: towerCycle {CYCLE_S}s {EASE_SPRING} infinite both; }}
      {skel_cycle_css(phase)}
      {odometer_cycle_css("ct_", 59.52, phase)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g clip-path="url(#ctClip)">
    <rect width="1200" height="476" fill="{BG_CARD}"/>
    <text x="44" y="48" class="eyebrow">CONTRIBUTION CITY · 365-DAY ISOMETRIC MODEL</text>

    <g class="skel-layer">
      <rect x="44" y="66" width="140" height="48" rx="10" fill="{BG_SKEL}"/>
      <rect x="44" y="128" width="210" height="14" rx="5" fill="{BG_SKEL}"/>
      <rect x="44" y="160" width="180" height="14" rx="5" fill="{BG_SKEL}"/>
      <rect x="44" y="188" width="200" height="14" rx="5" fill="{BG_SKEL}"/>
      <rect x="44" y="216" width="170" height="14" rx="5" fill="{BG_SKEL}"/>
      {''.join(base_polys)}
      <rect width="540" height="476" fill="url(#skG_ct)" class="skel-gloss"/>
    </g>

    <g class="live-layer">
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
  </g>
  <rect x="0.5" y="0.5" width="1199" height="475" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 08. SPACE SHOOTER ARCADE (Clean Hardware Restraint)
# ---------------------------------------------------------------------------
def build_space_shooter_contrib(m: dict) -> str:
    weeks = m["weeks"]
    gx0, gy0, cell, gap = 74.0, 74.0, 15.0, 5.2
    step = cell + gap
    target_specs = []
    for lo, hi in [(4, 12), (13, 22), (23, 32), (33, 41), (42, 48), (49, 52)]:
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
            fill = "#18181D" if cnt <= 0 else (GRN_LO if wi % 2 == 0 else RED_LO) if cnt <= 3 else ("#16A34A" if wi % 2 == 0 else "#BE123C") if cnt <= 10 else (GRN_MD if wi % 2 == 0 else RED_MD) if cnt <= 24 else RED_HI
            cls = f' class="hit-{target_map[(wi, di)]}"' if (wi, di) in target_map else ""
            grid_rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3" fill="{fill}"{cls}/>')

    ship_xs = [gx0 + wi * step + cell / 2.0 for wi, _, _ in target_specs]
    ship_kf = (
        f"0% {{ transform: translateX({ship_xs[0]:.1f}px); }} 12% {{ transform: translateX({ship_xs[0]:.1f}px); }} "
        f"24% {{ transform: translateX({ship_xs[1]:.1f}px); }} 30% {{ transform: translateX({ship_xs[1]:.1f}px); }} "
        f"42% {{ transform: translateX({ship_xs[2]:.1f}px); }} 48% {{ transform: translateX({ship_xs[2]:.1f}px); }} "
        f"60% {{ transform: translateX({ship_xs[3]:.1f}px); }} 66% {{ transform: translateX({ship_xs[3]:.1f}px); }} "
        f"78% {{ transform: translateX({ship_xs[4]:.1f}px); }} 84% {{ transform: translateX({ship_xs[4]:.1f}px); }} "
        f"93% {{ transform: translateX({ship_xs[5]:.1f}px); }} 100% {{ transform: translateX({ship_xs[0]:.1f}px); }}"
    )
    laser_css, laser_els, hit_css = [], [], []
    for idx, ((wi, di, _), fp) in enumerate(zip(target_specs, [6, 26, 44, 62, 80, 95])):
        tx, ty = gx0 + wi * step + cell / 2.0, gy0 + di * step + cell / 2.0
        l_col = RED_MD if idx % 2 == 0 else CYN_MD
        laser_css.append(f"@keyframes laser{idx} {{ 0%, {max(0, fp - 2)}% {{ opacity: 0; }} {fp}% {{ opacity: 1; }} {min(99, fp + 4)}% {{ opacity: 0; }} 100% {{ opacity: 0; }} }} .lz-{idx} {{ opacity: 0; animation: laser{idx} 16s linear infinite; }}")
        hit_css.append(f"@keyframes hit{idx} {{ 0%, {fp}% {{ fill-opacity: 1; }} {min(99, fp + 2)}% {{ fill: #FAFAFA; fill-opacity: 1; }} {min(99, fp + 6)}% {{ fill: {CYN_MD}; fill-opacity: 0.25; }} 98% {{ fill-opacity: 0.25; }} 100% {{ fill-opacity: 1; }} }} .hit-{idx} {{ animation: hit{idx} 16s linear infinite; }}")
        laser_els.append(f'<g class="lz-{idx}"><line x1="{tx:.1f}" y1="226" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{l_col}" stroke-width="2.2" stroke-dasharray="5 4" stroke-linecap="round"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="8" fill="none" stroke="{l_col}" stroke-width="1.6"/></g>')

    scores = [27, 145, 289, 462, 644, m["total_year"]]
    score_css, score_els = [], []
    for idx, (sc, (a, b)) in enumerate(zip(scores, [(0, 24), (24, 42), (42, 60), (60, 78), (78, 93), (93, 100)])):
        score_css.append(f"@keyframes sc{idx} {{ 0%, {max(0, a - 0.1):.1f}% {{ opacity: 0; }} {a:.1f}%, {b - 0.2:.1f}% {{ opacity: 1; }} {b:.1f}%, 100% {{ opacity: 0; }} }} .sc-{idx} {{ opacity: 0; animation: sc{idx} 16s steps(1) infinite; }}")
        score_els.append(f'<text x="980" y="294" text-anchor="end" class="score sc-{idx}">SCORE {sc:03d}</text>')

    leg_svg = "".join(f'<rect x="{1042 + i * 16}" y="283" width="11" height="11" rx="2.5" fill="{c}"/>' for i, c in enumerate(["#18181D", GRN_LO, GRN_MD, RED_MD, RED_HI]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="318" viewBox="0 0 1200 318" role="img" aria-label="Contribution Arcade — Minimal Space Shooter">
  <defs>
    <style>
      .mono-xs {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0.10em; }}
      .score {{ font-family: {MONO}; font-size: 12px; font-weight: 700; font-variant-numeric: tabular-nums; fill: {TXT_PRI}; }}
      @keyframes shipMove {{ {ship_kf} }}
      .ship {{ animation: shipMove 16s {EASE_SPRING} infinite; }}
      {''.join(laser_css)}{''.join(hit_css)}{''.join(score_css)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>
  <rect width="1200" height="318" rx="20" fill="{BG_CARD}"/>
  <rect x="0.5" y="0.5" width="1199" height="317" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
  <text x="34" y="34" class="mono-xs" fill="{TXT_PRI}" font-weight="600">CONTRIBUTION ARCADE</text>
  <text x="1164" y="34" text-anchor="end" class="mono-xs" fill="{TXT_MUT}">53 WEEKS · REAL COMMITS</text>
  <line x1="30" y1="50" x2="1170" y2="50" stroke="{BORDER_SUB}" stroke-width="1"/>
  <text x="32" y="102" class="mono-xs" fill="{TXT_MUT}">MON</text>
  <text x="32" y="142" class="mono-xs" fill="{TXT_MUT}">WED</text>
  <text x="32" y="182" class="mono-xs" fill="{TXT_MUT}">FRI</text>
  {''.join(grid_rects)}{''.join(laser_els)}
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
  <text x="1002" y="293" class="mono-xs" fill="{TXT_MUT}">LESS</text>{leg_svg}<text x="1130" y="293" class="mono-xs" fill="{TXT_SEC}">MORE</text>
</svg>'''


# ---------------------------------------------------------------------------
# 09. 6 FLAGSHIP PROJECT CARDS (14s Staggered Greenara Skeleton -> Live Settle)
# ---------------------------------------------------------------------------
def build_project_card(idx: int, title: str, subtitle: str, desc1: str, desc2: str, tags: list[str], accent: str, badge: str, icon_kind: str) -> str:
    phase = 6.8 + idx * 0.22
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
    {skel_shimmer_defs(f"pj{idx}")}
    {md_def}
    <style>
      .title {{ font-family: {SANS}; font-size: 16.5px; font-weight: 600; letter-spacing: -0.015em; fill: {TXT_PRI}; }}
      .sub {{ font-family: {MONO}; font-size: 11px; fill: {TXT_MUT}; }}
      .desc {{ font-family: {SANS}; font-size: 13px; fill: {TXT_SEC}; }}
      .tag {{ font-family: {MONO}; font-size: 10.5px; fill: {TXT_SEC}; }}
      .pill {{ font-family: {MONO}; font-size: 10px; font-weight: 600; letter-spacing: 0.06em; fill: {accent}; }}
      {skel_cycle_css(phase)}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>

  <g clip-path="url(#pc{idx})">
    <rect width="584" height="186" fill="{BG_CARD}"/>

    <g class="skel-layer">
      <circle cx="42" cy="40" r="19" fill="{BG_SKEL}"/>
      <rect x="74" y="25" width="210" height="15" rx="6" fill="{BG_SKEL}"/>
      <rect x="74" y="46" width="160" height="10" rx="4" fill="{BG_SKEL}"/>
      <rect x="466" y="24" width="94" height="24" rx="12" fill="{BG_SKEL}"/>
      <rect x="24" y="80" width="480" height="12" rx="5" fill="{BG_SKEL}"/>
      <rect x="24" y="100" width="410" height="12" rx="5" fill="{BG_SKEL}"/>
      <rect x="24" y="138" width="90" height="24" rx="7" fill="{BG_SKEL}"/>
      <rect x="122" y="138" width="90" height="24" rx="7" fill="{BG_SKEL}"/>
      <rect x="220" y="138" width="90" height="24" rx="7" fill="{BG_SKEL}"/>
      <rect width="340" height="186" fill="url(#skG_pj{idx})" class="skel-gloss"/>
    </g>

    <g class="live-layer">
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
  </g>
  <rect x="0.5" y="0.5" width="583" height="185" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
</svg>'''


# ---------------------------------------------------------------------------
# 10. 4 CLEAN CLICKABLE CONNECT TILES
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
  <defs>{md_def}<style>.lbl {{ font-family: {SANS}; font-size: 14.5px; font-weight: 600; fill: {TXT_PRI}; }} .sub {{ font-family: {MONO}; font-size: 11px; fill: {TXT_MUT}; }}</style></defs>
  <rect width="284" height="72" rx="16" fill="{BG_CARD}"/>
  <rect x="0.5" y="0.5" width="283" height="71" rx="15.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
  {md_el}
  <text x="66" y="33" class="lbl">{escape(label)}</text>
  <text x="66" y="50" class="sub">{escape(handle)}</text>
  <circle cx="254" cy="36" r="12" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
  <text x="254" y="40" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{TXT_SEC}">↗</text>
</svg>'''


# ---------------------------------------------------------------------------
# 11. TERMINAL FOOTER & DUAL EXECUTIVE ACTION CARDS
# ---------------------------------------------------------------------------
def build_git_push_footer(m: dict) -> str:
    phase = 8.4
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="122" viewBox="0 0 1200 122" role="img" aria-label="git push origin main — Everything up-to-date">
  <defs>
    <style>
      .mono {{ font-family: {MONO}; font-size: 13px; }}
      .xs {{ font-family: {SANS}; font-size: 12px; fill: {TXT_MUT}; }}
      @keyframes fillCycle {{
        0%, 10% {{ transform: scaleX(0); }}
        19%, 93% {{ transform: scaleX(1); }}
        100% {{ transform: scaleX(0); }}
      }}
      .bar {{ transform-origin: 34px 62px; animation: fillCycle {CYCLE_S}s {EASE_SPRING} {phase:.2f}s infinite both; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>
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
</svg>'''


def build_footer_profile_views_btn(m: dict) -> str:
    phase = 8.6
    md_def, md_el = svg_glass_medallion(
        "fv", 44, 45, 22, CYN_MD,
        f'<path d="M 32 45 Q 44 34 56 45 Q 44 56 32 45 Z" fill="none" stroke="{CYN_HI}" stroke-width="1.8" stroke-linejoin="round"/>'
        f'<circle cx="44" cy="45" r="3.6" fill="{CYN_HI}"/>'
    )
    sp = svg_mini_spark_bars(368, 59, [24, 52, 40, 86, 68], CYN_MD, phase)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="90" viewBox="0 0 584 90" role="img" aria-label="Profile Telemetry — MohammedJabir18">
  <defs>
    {md_def}
    <style>
      .t {{ font-family: {SANS}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .s {{ font-family: {SANS}; font-size: 12.5px; font-variant-numeric: tabular-nums; fill: {TXT_MUT}; }}
      .pill {{ font-family: {MONO}; font-size: 11px; font-weight: 600; font-variant-numeric: tabular-nums; fill: {RED_HI}; }}
      @keyframes sparkCycle {{ 0%, 10% {{ transform: scaleY(0); }} 18%, 93% {{ transform: scaleY(1); }} 100% {{ transform: scaleY(0); }} }}
      @keyframes beaconRing {{ 0% {{ transform: scale(1); opacity: 0.58; }} 75%, 100% {{ transform: scale(2.15); opacity: 0; }} }}
      .spark-rise {{ animation: sparkCycle {CYCLE_S}s {EASE_SPRING} infinite both; }}
      .beacon {{ transform-box: fill-box; transform-origin: center; animation: beaconRing 2.4s {EASE_OUT} infinite; }}
      {REDUCED_MOTION_CSS}
    </style>
  </defs>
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
</svg>'''


def build_footer_support_oss_btn() -> str:
    md_def, md_el = svg_glass_medallion(
        "so", 44, 45, 22, GRN_MD,
        f'<path d="M 38 35 Q 37 32 39 30 M 44 34 Q 43 31 45 29 M 50 35 Q 49 32 51 30" fill="none" stroke="{GRN_HI}" stroke-width="1.4" stroke-linecap="round" opacity="0.7"/>'
        f'<path d="M 34 39 L 52 39 L 50 56 Q 49.5 59 46.5 59 L 39.5 59 Q 36.5 59 36 56 Z" fill="none" stroke="{GRN_HI}" stroke-width="1.8" stroke-linejoin="round"/>'
        f'<path d="M 52 42 C 57.5 42, 57.5 52, 50.8 52" fill="none" stroke="{GRN_HI}" stroke-width="1.8" stroke-linecap="round"/>'
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="90" viewBox="0 0 584 90" role="img" aria-label="Support Open Source — Buy Me a Coffee">
  <defs>{md_def}<style>.t {{ font-family: {SANS}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }} .s {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_MUT}; }} .cta {{ font-family: {SANS}; font-size: 12.5px; font-weight: 700; fill: #09090B; }}</style></defs>
  <rect width="584" height="90" rx="18" fill="{BG_CARD}"/>
  <rect x="0.5" y="0.5" width="583" height="89" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
  {md_el}
  <text x="82" y="41" class="t">Support Open Source</text>
  <text x="82" y="61" class="s">buymeacoffee.com/mohammedjabir · fuel UAE/OSS</text>
  <rect x="430" y="27" width="134" height="36" rx="18" fill="{GRN_MD}"/>
  <text x="497" y="49.5" text-anchor="middle" class="cta">Buy a Coffee ↗</text>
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
        "languages-3d-pie.svg": build_languages_3d_pie(),
        "stats-and-waffle.svg": build_stats_and_waffle(m),
        "activity-cyan-panel.svg": build_activity_cyan_panel(m),
        "contribution-city.svg": build_contribution_city(m),
        "space-shooter-contrib.svg": build_space_shooter_contrib(m),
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
