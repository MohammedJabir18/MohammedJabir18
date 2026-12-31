#!/usr/bin/env python3
"""
Clean-room original animated SVG motion suite (v2 — Full CSS + SMIL Motion Graphics)
for MohammedJabir18 GitHub Profile README.

Locked Color System (Matte Deep Obsidian #07090D / #0D1117):
  - 40% Signal Red       (#F43F5E / #E11D48 / #BE123C / #5C0A1E)
  - 40% Matrix Green     (#39D353 / #26A641 / #006D32 / #0E4429)
  - 20% Electric Cyan    (#38BDF8 / #0EA5E9 / #0284C7 / #0C2D48)

Motion Techniques Used (100% Native GitHub-Safe SVG CSS + SMIL — Zero JS):
  - SMIL <animateMotion> glowing orbs riding spline paths, git branch lines & 3D skylines
  - SMIL <linearGradient> glassmorphism shimmer sweeps across hero, cards & CTA buttons
  - pathLength="1" stroke-dashoffset continuous curve & outline tracing
  - 28x28 background-isolated recognizable pixel portrait with live Cyan radar scanline
  - Choreographed 15s Space Shooter arcade loop with CRT scanline & live stepped score
  - True 3D Isometric Contribution City with staggered wave & pulsing rooftop beacons
"""

import base64
import io
import json
import math
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import deque
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

BG = "#07090D"
CARD = "#0D1117"
BORDER = "#1C222D"
RED_4, RED_3, RED_2, RED_1 = "#FB7185", "#F43F5E", "#BE123C", "#5C0A1E"
GRN_4, GRN_3, GRN_2, GRN_1 = "#56D364", "#39D353", "#26A641", "#0E4429"
CYN_4, CYN_3, CYN_2, CYN_1 = "#7DD3FC", "#38BDF8", "#0284C7", "#0C2D48"
EMPTY_SQ = "#0E121A"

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
    top = max(0, int((h - side) * 0.12))
    im = im.crop((left, top, left + side, top + side)).resize((620, 620), Image.Resampling.LANCZOS)
    gray = ImageOps.grayscale(im)
    gray = ImageEnhance.Contrast(gray).enhance(1.40)
    gray = ImageEnhance.Brightness(gray).enhance(1.05)
    tinted = ImageOps.colorize(gray, black="#07090D", mid="#707B8C", white="#F8FAFC")
    buf = io.BytesIO()
    tinted.save(buf, format="JPEG", quality=84, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def render_full_github_avatar_matrix(avatar_path: Path, grid_n: int = 48) -> tuple[str, list[tuple[int, int, str]]]:
    """
    Renders Mohammed's EXACT live GitHub Profile Avatar in 100% FULL composition
    (cap, face, beard, full checkered shirt, shoulders, foliage & sky — ZERO missing parts!)
    as a razor-sharp 48x48 HD rounded-square LED Pixel Matrix (480x480 PNG with 8x8px LED tiles
    and 2px obsidian #07090D grid trenches). Keeps natural recognizable color fidelity with
    crisp editorial sharpening and subtle edge-corner blending into the dark HUD bezel.
    """
    im = Image.open(avatar_path).convert("RGB")
    w, h = im.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    # Keep 100% FULL square framing of his GitHub avatar — zero cropping out body/shirt/cap!
    full_sq = im.crop((left, top, left + side, top + side))
    hi = full_sq.resize((grid_n * 4, grid_n * 4), Image.Resampling.LANCZOS)
    hi = hi.filter(ImageFilter.UnsharpMask(radius=1.2, percent=135, threshold=2))
    hi = ImageEnhance.Contrast(hi).enhance(1.12)
    hi = ImageEnhance.Color(hi).enhance(1.06)
    small = hi.resize((grid_n, grid_n), Image.Resampling.LANCZOS)
    px = small.load()

    pitch = 10
    size = grid_n * pitch
    canvas = Image.new("RGB", (size, size), (7, 9, 13))
    draw = ImageDraw.Draw(canvas)

    for y in range(grid_n):
        for x in range(grid_n):
            r, g, b = px[x, y]
            # Subtle extreme-corner vignette (only ~18% on outer bezel corners) so full photo integrates smoothly
            nx = (x - (grid_n - 1) / 2.0) / (grid_n / 2.0)
            ny = (y - (grid_n - 1) / 2.0) / (grid_n / 2.0)
            rad = math.sqrt(nx * nx + ny * ny)
            vig = 1.0 - max(0.0, (rad - 0.92) * 0.42)
            col = (
                max(10, min(255, int(r * vig))),
                max(13, min(255, int(g * vig))),
                max(19, min(255, int(b * vig))),
            )
            x0, y0 = x * pitch + 1, y * pitch + 1
            x1, y1 = x0 + 7, y0 + 7
            draw.rounded_rectangle([x0, y0, x1, y1], radius=1.5, fill=col)

    # Corner-perimeter HUD micro-accent coordinates for subtle twinkling vector pixels
    twinkles = [
        (1, 3, GRN_3), (1, 5, GRN_4), (3, 1, GRN_3),
        (1, grid_n - 4, RED_3), (1, grid_n - 6, RED_4), (3, grid_n - 2, RED_3),
        (grid_n - 2, 3, CYN_3), (grid_n - 4, 1, CYN_4),
        (grid_n - 2, grid_n - 4, RED_3), (grid_n - 4, grid_n - 2, CYN_3),
    ]

    buf = io.BytesIO()
    canvas.save(buf, format="PNG", optimize=True)
    uri = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
    return uri, twinkles


# ---------------------------------------------------------------------------
# 01. EDITORIAL B&W PORTRAIT HERO + SMIL SHIMMER + INFINITE MARQUEE
# ---------------------------------------------------------------------------
def build_hero_editorial_portrait(portrait_path: Path) -> str:
    portrait_uri = load_portrait_bw_data_uri(portrait_path)
    ticker = (
        "SELF-HOSTED N8N  ✦  AI AGENTS  ✦  MCP SERVERS  ✦  PYTHON OOP &amp; APIS  ✦  "
        "HTML5 / CSS3  ✦  COOLIFY VPS  ✦  CLOUDFLARE EDGE  ✦  BITBONDIT.COM (ABU DHABI)  ✦  "
        "DUBAI / ABU DHABI UAE 2027  ✦  "
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="540" viewBox="0 0 1200 540" role="img" aria-label="Mohammed Jabir — AI-Native Builder Editorial Portrait Hero">
  <defs>
    <linearGradient id="portraitFadeL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#07090D" stop-opacity="1"/>
      <stop offset="46%" stop-color="#07090D" stop-opacity="0.96"/>
      <stop offset="68%" stop-color="#07090D" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="0.06"/>
    </linearGradient>
    <linearGradient id="portraitFadeB" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#07090D" stop-opacity="0.22"/>
      <stop offset="68%" stop-color="#07090D" stop-opacity="0"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="0.96"/>
    </linearGradient>
    <linearGradient id="marqueeBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#E11D48"/>
      <stop offset="48%" stop-color="#16A34A"/>
      <stop offset="100%" stop-color="#0284C7"/>
    </linearGradient>
    <linearGradient id="outlineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#39D353"/>
      <stop offset="50%" stop-color="#F43F5E"/>
      <stop offset="100%" stop-color="#38BDF8"/>
      <animate attributeName="x1" values="-100%;100%" dur="5s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;200%" dur="5s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="glassSweep" x1="-60%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
      <animate attributeName="x1" values="-60%;140%" dur="6.5s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;200%" dur="6.5s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="topBeam" x1="-30%" y1="0%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#E11D48" stop-opacity="0.35"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.35"/>
      <animate attributeName="x1" values="-30%;110%" dur="4.2s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;140%" dur="4.2s" repeatCount="indefinite"/>
    </linearGradient>
    <clipPath id="heroClip"><rect width="1200" height="540" rx="16"/></clipPath>
    <clipPath id="marqueeClip"><rect x="0" y="486" width="1200" height="54"/></clipPath>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12px; letter-spacing: 0.16em; }}
      .name {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", sans-serif; font-size: 92px; font-weight: 800; letter-spacing: -0.03em; fill: #F8FAFC; }}
      .outline-role {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", sans-serif; font-size: 62px; font-weight: 700; letter-spacing: 0.03em; fill: none; stroke: url(#outlineGrad); stroke-width: 1.85; }}
      .marquee-txt {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 14px; font-weight: 700; letter-spacing: 0.14em; fill: #07090D; }}
      @keyframes marqueeScroll {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(-1480px); }} }}
      @keyframes bounceY {{ 0%, 100% {{ transform: translateY(0px); opacity: 0.65; }} 50% {{ transform: translateY(6px); opacity: 1; }} }}
      @keyframes pulseDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      @keyframes nameSlide {{ 0% {{ opacity: 0; transform: translateY(14px); }} 100% {{ opacity: 1; transform: translateY(0); }} }}
      .track {{ animation: marqueeScroll 22s linear infinite; }}
      .scroll-arrow {{ animation: bounceY 1.5s ease-in-out infinite; }}
      .p1 {{ animation: pulseDot 1.8s ease-in-out 0s infinite; }}
      .p2 {{ animation: pulseDot 1.8s ease-in-out 0.6s infinite; }}
      .p3 {{ animation: pulseDot 1.8s ease-in-out 1.2s infinite; }}
      .n1 {{ animation: nameSlide 0.8s cubic-bezier(0.22, 1, 0.36, 1) 0.1s both; }}
      .n2 {{ animation: nameSlide 0.8s cubic-bezier(0.22, 1, 0.36, 1) 0.25s both; }}
      @keyframes borderRun {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      .b-comet {{ stroke-dasharray: 0.14 0.86; animation: borderRun 7.5s linear infinite; }}
    </style>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect width="1200" height="540" fill="#07090D"/>
    <image href="{portrait_uri}" x="560" y="0" width="640" height="540" preserveAspectRatio="xMidYMin slice"/>
    <rect width="1200" height="540" fill="url(#portraitFadeL)"/>
    <rect width="1200" height="540" fill="url(#portraitFadeB)"/>
    <!-- Sweeping SMIL Glass Reflection -->
    <rect width="1200" height="486" fill="url(#glassSweep)"/>

    <!-- Top Spectrum Accent + Traveling Light Beam -->
    <rect x="0" y="0" width="480" height="3" fill="#E11D48"/>
    <rect x="480" y="0" width="480" height="3" fill="#39D353"/>
    <rect x="960" y="0" width="240" height="3" fill="#38BDF8"/>
    <rect x="0" y="0" width="1200" height="3" fill="url(#topBeam)"/>

    <!-- Header Metadata -->
    <text x="46" y="42" class="mono" fill="#E2E8F0">@MOHAMMEDJABIR18</text>
    <text x="530" y="42" class="mono" fill="#64748B">(PORTFOLIO)</text>
    <text x="698" y="42" class="mono" fill="#CBD5E1">KERALA, INDIA → DUBAI / ABU DHABI, UAE</text>
    <line x1="46" y1="60" x2="1154" y2="60" stroke="#1E2532" stroke-width="1"/>

    <!-- Pulsing 40G / 40R / 20C Status Triad -->
    <rect x="46" y="102" width="14" height="14" rx="2.5" fill="#39D353" class="p1"/>
    <rect x="65" y="102" width="14" height="14" rx="2.5" fill="#F43F5E" class="p2"/>
    <rect x="84" y="105" width="9" height="9" rx="2" fill="#38BDF8" class="p3"/>
    <text x="106" y="114" class="mono" fill="#F8FAFC" font-weight="600">HI, I&apos;M  ·  AVAILABLE IMMEDIATELY (UAE / REMOTE)</text>

    <!-- Oversized Animated Display Name -->
    <text x="42" y="214" class="name n1">MOHAMMED</text>
    <text x="42" y="302" class="name n2">JABIR</text>
    <rect x="314" y="286" width="16" height="16" rx="2.5" fill="#39D353" class="p1"/>
    <rect x="335" y="286" width="16" height="16" rx="2.5" fill="#F43F5E" class="p2"/>

    <!-- Animated Gradient-Flow Outlined Role -->
    <text x="46" y="370" class="outline-role">AI-NATIVE</text>
    <text x="46" y="428" class="outline-role">BUILDER</text>

    <!-- Animated Scroll Cue -->
    <text x="46" y="466" class="mono" fill="#64748B">(SCROLL)</text>
    <g class="scroll-arrow"><text x="148" y="467" class="mono" fill="#38BDF8" font-size="16">↓</text></g>
    <text x="188" y="466" class="mono" fill="#94A3B8">WORKFLOW AUTOMATION SPECIALIST  ·  MOHAMMEDJABIR.ME</text>

    <!-- Infinite Looping Marquee Ticker Ribbon -->
    <rect x="0" y="486" width="1200" height="54" fill="url(#marqueeBg)"/>
    <g clip-path="url(#marqueeClip)">
      <g class="track"><text x="0" y="519" class="marquee-txt">{ticker}{ticker}</text></g>
    </g>
  </g>
  <rect x="0.75" y="0.75" width="1198.5" height="538.5" rx="15.5" fill="none" stroke="#1E2532" stroke-width="1.2"/>
  <rect pathLength="1" x="0.75" y="0.75" width="1198.5" height="538.5" rx="15.5" fill="none" stroke="url(#outlineGrad)" stroke-width="2" class="b-comet"/>
</svg>'''


# ---------------------------------------------------------------------------
# 02. FULL LIVE GITHUB AVATAR 48x48 HD LED PIXEL MATRIX + SMOOTH LOAD + HUD
# ---------------------------------------------------------------------------
def build_pixel_identity_hero(avatar_path: Path, m: dict) -> str:
    grid_n = 48
    portrait_uri, twinkles = render_full_github_avatar_matrix(avatar_path, grid_n)

    # Map live twinkling SVG micro-squares onto exact 44x44 grid coordinates inside 220x220 box
    px0, py0, box_sz = 27.0, 21.0, 220.0
    step_p = box_sz / grid_n  # 5.0px per LED square
    twinkle_svg = []
    for idx_t, (r, c, col) in enumerate(twinkles):
        tx = px0 + c * step_p + 0.5
        ty = py0 + r * step_p + 0.5
        twinkle_svg.append(
            f'<rect x="{tx:.1f}" y="{ty:.1f}" width="{step_p - 1.0:.1f}" height="{step_p - 1.0:.1f}" '
            f'rx="0.9" fill="{col}" class="twk" style="animation-delay:{idx_t * 0.22:.2f}s"/>'
        )

    # Kinetic pixel wordmark: MOHAMMED (Green) + JABIR (Signal Red) with wave + SMIL glint
    wm_rects = []
    wx, wy = 286.0, 74.0
    sq, sgap = 6.5, 2.0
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
                    if not is_second:
                        fill = GRN_4 if r <= 1 else (GRN_3 if r <= 4 else GRN_2)
                    else:
                        fill = RED_4 if r <= 1 else (RED_3 if r <= 4 else RED_2)
                    delay = (idx_ch * 0.08 + r * 0.04)
                    wm_rects.append(
                        f'<rect x="{x:.1f}" y="{y:.1f}" width="{sq}" height="{sq}" rx="1.4" '
                        f'fill="{fill}" class="wsq" style="animation-delay:{delay:.2f}s"/>'
                    )
        wx += (w_cols + 1) * step_w

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="264" viewBox="0 0 1200 264" role="img" aria-label="Mohammed Jabir 44x44 HD LED Pixel Portrait Identity Banner">
  <defs>
    <linearGradient id="scanBar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/>
      <stop offset="48%" stop-color="#38BDF8" stop-opacity="0.34"/>
      <stop offset="52%" stop-color="#E0F2FE" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="cardSheen" x1="-40%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
      <animate attributeName="x1" values="-40%;140%" dur="6.2s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;180%" dur="6.2s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="idComet" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{GRN_3}"/>
      <stop offset="50%" stop-color="{CYN_3}"/>
      <stop offset="100%" stop-color="{RED_3}"/>
    </linearGradient>
    <clipPath id="portClip"><rect x="27" y="21" width="220" height="220" rx="10"/></clipPath>
    <clipPath id="idCardClip"><rect width="1200" height="264" rx="14"/></clipPath>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12.5px; }}
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 19px; font-weight: 600; fill: #F8FAFC; }}
      .meta {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12px; fill: #94A3B8; }}
      @keyframes waveSq {{
        0%, 100% {{ opacity: 1; transform: translateY(0px); }}
        50% {{ opacity: 0.52; transform: translateY(-1.8px); }}
      }}
      @keyframes scanDown {{
        0% {{ transform: translateY(-18px); }}
        100% {{ transform: translateY(236px); }}
      }}
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.15; }}
        50% {{ opacity: 0.95; }}
      }}
      @keyframes hudPulse {{
        0%, 100% {{ opacity: 0.95; }}
        50% {{ opacity: 0.35; }}
      }}
      @keyframes borderRun {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes smoothIn {{ 0% {{ opacity: 0; transform: translateY(12px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      @keyframes avatarBoot {{ 0% {{ opacity: 0; transform: scale(0.94); }} 100% {{ opacity: 1; transform: scale(1); }} }}
      .wsq {{ animation: waveSq 3.4s ease-in-out infinite; }}
      .scanner {{ animation: scanDown 4.6s linear infinite; }}
      .twk {{ animation: twinkle 2.4s ease-in-out infinite; }}
      .hud {{ animation: hudPulse 2.8s ease-in-out infinite; }}
      .b-comet {{ stroke-dasharray: 0.15 0.85; animation: borderRun 8s linear infinite; }}
      .cursor {{ animation: blink 1.0s steps(1) infinite; }}
      .boot-card {{ animation: smoothIn 0.85s cubic-bezier(0.16, 1, 0.3, 1) 0.12s both; }}
      .boot-av {{ transform-box: fill-box; transform-origin: center; animation: avatarBoot 0.9s cubic-bezier(0.16, 1, 0.3, 1) 0.25s both; }}
      .boot-meta {{ animation: smoothIn 0.75s cubic-bezier(0.16, 1, 0.3, 1) 0.45s both; }}
    </style>
  </defs>

  <g class="boot-card">
  <g clip-path="url(#idCardClip)">
    <rect width="1200" height="264" fill="{CARD}"/>
    <rect width="1200" height="264" fill="url(#cardSheen)"/>
  </g>
  <rect x="0.75" y="0.75" width="1198.5" height="262.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
  <rect pathLength="1" x="0.75" y="0.75" width="1198.5" height="262.5" rx="13.5" fill="none" stroke="url(#idComet)" stroke-width="1.6" stroke-opacity="0.75" class="b-comet"/>

  <!-- Left 48x48 FULL Live GitHub Avatar LED Pixel Matrix + HUD Scanline -->
  <g class="boot-av">
    <rect x="24" y="18" width="226" height="226" rx="11" fill="{BG}" stroke="#1D2634" stroke-width="1.2"/>
    <g clip-path="url(#portClip)">
      <image href="{portrait_uri}" x="27" y="21" width="220" height="220" image-rendering="pixelated"/>
      {''.join(twinkle_svg)}
      <rect x="27" y="21" width="220" height="16" fill="url(#scanBar)" class="scanner"/>
    </g>
    <!-- Pulsing HUD Corner Targeting Brackets -->
    <path d="M 32 42 L 32 26 L 48 26" fill="none" stroke="{GRN_3}" stroke-width="2" stroke-linecap="round" class="hud"/>
    <path d="M 226 26 L 242 26 L 242 42" fill="none" stroke="{RED_3}" stroke-width="2" stroke-linecap="round" class="hud"/>
    <path d="M 32 220 L 32 236 L 48 236" fill="none" stroke="{CYN_3}" stroke-width="2" stroke-linecap="round" class="hud"/>
    <path d="M 226 236 L 242 236 L 242 220" fill="none" stroke="{RED_3}" stroke-width="2" stroke-linecap="round" class="hud"/>
  </g>

  <!-- Terminal Prompt -->
  <text x="286" y="50" class="mono" fill="{CYN_3}">~/mohammedjabir18</text>
  <text x="428" y="50" class="mono" fill="{GRN_3}">$ whoami</text>
  <rect x="502" y="38" width="8" height="14" rx="1" fill="{RED_3}" class="cursor"/>

  <!-- Animated Wave Wordmark -->
  {''.join(wm_rects)}

  <!-- Builder Subtitle & Telemetry -->
  <g class="boot-meta">
    <text x="286" y="170" class="sub">AI-Native Builder &amp; Workflow Automation Specialist</text>
    <text x="286" y="196" class="meta">Independent · Self-Hosted n8n · AI Agents · MCP · Python &amp; HTML/CSS · Coolify &amp; Cloudflare</text>
    <circle cx="292" cy="220" r="4" fill="{GRN_3}" class="cursor"/>
    <text x="304" y="224" class="meta" fill="#CBD5E1">Kerala, India → Dubai / Abu Dhabi, UAE  ·  {m["total_year"]} contributions (12m)  ·  {m["repos"]} public repos</text>

    <!-- Right Palette Legend -->
    <rect x="960" y="212" width="10" height="10" rx="2" fill="{RED_3}"/>
    <rect x="975" y="212" width="10" height="10" rx="2" fill="{RED_4}"/>
    <rect x="990" y="212" width="10" height="10" rx="2" fill="{GRN_3}"/>
    <rect x="1005" y="212" width="10" height="10" rx="2" fill="{GRN_4}"/>
    <rect x="1020" y="212" width="10" height="10" rx="2" fill="{CYN_3}"/>
    <text x="1040" y="221" class="meta" fill="#64748B">48×48 FULL AVATAR</text>
  </g>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 03. ANIMATED `about git log --graph` WITH SMIL TRAVELING COMMIT PACKET
# ---------------------------------------------------------------------------
def build_about_gitlog(m: dict) -> str:
    commits = [
        ("a1e086d", "(HEAD -> main)", "AI-Native Builder & Workflow Automation Specialist | n8n, AI Agents, MCP", "now", GRN_3, GRN_4),
        ("9bd2c18", "(uae-client)", "shipped live web platform & Project Estimator for BitBond IT (bitbondit.com)", "Abu Dhabi", RED_3, RED_4),
        ("6d219dc", "(coolify-vps)", "deployed self-hosted n8n + PostgreSQL + Instance-Level MCP behind Cloudflare SSL", "live", CYN_3, CYN_4),
        ("5ce00f7", "(open-source)", "published tabby-mcp-server (MIT) for UAE/GCC BNPL 4-installment AI workflows", "MIT", GRN_3, GRN_4),
        ("1b5991b", "(metrics)", f'made {m["total_year"]} contributions · {m["longest_streak"]}-day longest streak · peak {m["best_count"]}/day ({m["best_label"]})', "12 months", RED_3, RED_4),
        ("83e0be1", "(init)", "Python & HTML/CSS foundations · Available Immediately (Remote / UAE Relocation)", "UAE 2027", CYN_3, CYN_4),
    ]
    rows = []
    for i, (sha, tag, msg, when, dot_col, tag_col) in enumerate(commits):
        y = 104 + i * 31
        delay = i * 1.1
        rows.append(
            f'<g class="row-hi" style="animation-delay:{delay:.2f}s">'
            f'<rect x="64" y="{y - 16}" width="1102" height="24" rx="5" fill="{dot_col}" class="row-bg" style="animation-delay:{delay:.2f}s"/>'
            f'<circle cx="48" cy="{y - 4}" r="4.5" fill="{dot_col}" stroke="{CARD}" stroke-width="2" class="dot-pulse" style="animation-delay:{delay:.2f}s"/>'
            f'<text x="70" y="{y}" class="mono" fill="{dot_col}">{sha}</text>'
            f'<text x="142" y="{y}" class="mono" fill="{tag_col}" font-weight="600">{escape(tag)}</text>'
            f'<text x="276" y="{y}" class="msg">{escape(msg)}</text>'
            f'<text x="1156" y="{y}" text-anchor="end" class="mono" fill="#64748B">{escape(when)}</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="292" viewBox="0 0 1200 292" role="img" aria-label="About Mohammed Jabir Animated Git Log Graph">
  <defs>
    <linearGradient id="branchLine" gradientUnits="userSpaceOnUse" x1="48" y1="98" x2="48" y2="258">
      <stop offset="0%" stop-color="{GRN_3}"/>
      <stop offset="50%" stop-color="{RED_3}"/>
      <stop offset="100%" stop-color="{CYN_3}"/>
    </linearGradient>
    <filter id="orbG" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12.5px; }}
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 14px; font-weight: 700; fill: #F8FAFC; }}
      .msg {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12.5px; fill: #E2E8F0; }}
      @keyframes rowSpotlight {{
        0%, 100% {{ fill-opacity: 0; }}
        10%, 18% {{ fill-opacity: 0.08; }}
        28% {{ fill-opacity: 0; }}
      }}
      @keyframes dotPulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.45; }}
      }}
      @keyframes rowEnter {{
        0% {{ opacity: 0; transform: translateX(-14px); }}
        100% {{ opacity: 1; transform: translateX(0px); }}
      }}
      @keyframes lineGrow {{
        0% {{ stroke-dashoffset: 1; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      .row-hi {{ animation: rowEnter 0.65s cubic-bezier(0.16, 1, 0.3, 1) both; }}
      .row-bg {{ fill-opacity: 0; animation: rowSpotlight 6.6s ease-in-out infinite; }}
      .dot-pulse {{ animation: dotPulse 2.4s ease-in-out infinite; }}
      .line-draw {{ stroke-dasharray: 1; stroke-dashoffset: 1; animation: lineGrow 1.1s cubic-bezier(0.16, 1, 0.3, 1) 0.15s forwards; }}
    </style>
  </defs>

  <rect width="1200" height="292" rx="14" fill="{CARD}"/>
  <rect x="0.75" y="0.75" width="1198.5" height="290.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>

  <rect x="34" y="24" width="10" height="10" rx="2" fill="{RED_3}"/>
  <rect x="48" y="24" width="10" height="10" rx="2" fill="{GRN_3}"/>
  <rect x="62" y="24" width="10" height="10" rx="2" fill="{CYN_3}"/>
  <text x="84" y="34" class="title">about</text>
  <text x="138" y="34" class="mono" fill="#64748B">git log --graph</text>
  <line x1="34" y1="48" x2="1166" y2="48" stroke="#181D27" stroke-width="1"/>
  <text x="34" y="72" class="mono" fill="#64748B">$ git log --graph --oneline --decorate</text>
  <rect x="330" y="61" width="7" height="13" rx="1" fill="{CYN_3}" class="dot-pulse"/>

  <!-- Vertical Branch Path (Smooth Draw-In) + SMIL Traveling Signal Packet -->
  <path id="gitTrack" pathLength="1" d="M 48 98 L 48 258" stroke="url(#branchLine)" stroke-width="2.2" fill="none" class="line-draw"/>
  <circle r="3.8" fill="#FFFFFF" filter="url(#orbG)">
    <animateMotion dur="6.6s" repeatCount="indefinite"><mpath href="#gitTrack"/></animateMotion>
  </circle>

  {''.join(rows)}
</svg>'''


# ---------------------------------------------------------------------------
# 03B. POWERS · TECH STACK (Iridescent Gradient Border + Smooth Loading Bars)
# ---------------------------------------------------------------------------
def build_powers_tech_stack() -> str:
    # 6 Honest Production Powers matching uploaded POWERS card layout in 40% Red / 40% Green / 20% Cyan
    powers = [
        ("n8n & AI Agents", 92, GRN_3, "#15803D", "N8N"),
        ("MCP & Webhooks", 88, RED_3, "#BE123C", "MCP"),
        ("Coolify & Cloudflare", 86, CYN_3, "#0369A1", "OPS"),
        ("HTML5 / CSS3 & UI", 84, RED_4, "#E11D48", "WEB"),
        ("AI-Assisted JS / TS", 82, GRN_4, "#16A34A", "TS"),
        ("Python (OOP & APIs)", 78, CYN_4, "#0284C7", "PY"),
    ]

    bar_x = 342.0
    bar_max_w = 720.0
    rows_svg = []
    icon_map = {
        "N8N": lambda ix, iy: (
            f'<circle cx="{ix + 7}" cy="{iy + 14}" r="3.2" fill="#07090D"/>'
            f'<circle cx="{ix + 21}" cy="{iy + 8}" r="3.2" fill="#07090D"/>'
            f'<circle cx="{ix + 21}" cy="{iy + 20}" r="3.2" fill="#07090D"/>'
            f'<path d="M {ix + 10} {iy + 14} C {ix + 14} {iy + 14}, {ix + 14} {iy + 8}, {ix + 18} {iy + 8} '
            f'M {ix + 10} {iy + 14} C {ix + 14} {iy + 14}, {ix + 14} {iy + 20}, {ix + 18} {iy + 20}" '
            f'fill="none" stroke="#07090D" stroke-width="2" stroke-linecap="round"/>'
        ),
        "MCP": lambda ix, iy: (
            f'<circle cx="{ix + 14}" cy="{iy + 14}" r="4.2" fill="none" stroke="#07090D" stroke-width="2.2"/>'
            f'<path d="M {ix + 5} {iy + 14} L {ix + 9.5} {iy + 14} M {ix + 18.5} {iy + 14} L {ix + 23} {iy + 14} '
            f'M {ix + 14} {iy + 5} L {ix + 14} {iy + 9.5} M {ix + 14} {iy + 18.5} L {ix + 14} {iy + 23}" '
            f'stroke="#07090D" stroke-width="2.1" stroke-linecap="round"/>'
        ),
        "OPS": lambda ix, iy: (
            f'<path d="M {ix + 7} {iy + 19} L {ix + 21} {iy + 19} A 4 4 0 0 0 21 11 A 5.5 5.5 0 0 0 10.5 9.5 A 4.5 4.5 0 0 0 7 19 Z" '
            f'fill="none" stroke="#07090D" stroke-width="2.1" stroke-linejoin="round" transform="translate({ix - 1}, {iy - 1}) scale(0.95)"/>'
            f'<rect x="{ix + 6}" y="{iy + 10}" width="16" height="5" rx="1.5" fill="#07090D"/>'
            f'<rect x="{ix + 6}" y="{iy + 17}" width="16" height="4" rx="1.5" fill="#07090D"/>'
            f'<circle cx="{ix + 9.5}" cy="{iy + 12.5}" r="1.2" fill="{CYN_3}"/>'
            f'<circle cx="{ix + 9.5}" cy="{iy + 19}" r="1.1" fill="{GRN_3}"/>'
        ),
        "WEB": lambda ix, iy: (
            f'<path d="M {ix + 10} {iy + 9} L {ix + 5.5} {iy + 14} L {ix + 10} {iy + 19} '
            f'M {ix + 18} {iy + 9} L {ix + 22.5} {iy + 14} L {ix + 18} {iy + 19} '
            f'M {ix + 15.5} {iy + 8} L {ix + 12.5} {iy + 20}" '
            f'fill="none" stroke="#07090D" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
        "TS": lambda ix, iy: (
            f'<text x="{ix + 14}" y="{iy + 19}" text-anchor="middle" font-family="ui-monospace,monospace" '
            f'font-size="13" font-weight="900" fill="#07090D">TS</text>'
        ),
        "PY": lambda ix, iy: (
            f'<text x="{ix + 14}" y="{iy + 19}" text-anchor="middle" font-family="ui-monospace,monospace" '
            f'font-size="13" font-weight="900" fill="#07090D">PY</text>'
        ),
    }

    for i, (name, pct, hi_col, lo_col, code) in enumerate(powers):
        ry = 104 + i * 46
        fill_w = bar_max_w * (pct / 100.0)
        delay = 0.18 + i * 0.14
        clip_id = f"pBarClip{i}"
        grad_id = f"pBarGrad{i}"
        shimmer_id = f"pBarShim{i}"
        # Render crisp server/ops icon cleanly without overlapping paths
        if code == "OPS":
            icon_inner = (
                f'<rect x="52" y="{ry - 9}" width="16" height="5.5" rx="1.5" fill="#07090D"/>'
                f'<rect x="52" y="{ry - 1.5}" width="16" height="5.5" rx="1.5" fill="#07090D"/>'
                f'<circle cx="55.5" cy="{ry - 6.2}" r="1.2" fill="{CYN_4}"/>'
                f'<circle cx="55.5" cy="{ry + 1.2}" r="1.2" fill="{GRN_3}"/>'
            )
        else:
            icon_inner = icon_map[code](46, ry - 15)

        rows_svg.append(
            f'<defs>'
            f'  <linearGradient id="{grad_id}" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'    <stop offset="0%" stop-color="{lo_col}"/>'
            f'    <stop offset="100%" stop-color="{hi_col}"/>'
            f'  </linearGradient>'
            f'  <linearGradient id="{shimmer_id}" x1="-40%" y1="0%" x2="0%" y2="0%">'
            f'    <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>'
            f'    <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.42"/>'
            f'    <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>'
            f'    <animate attributeName="x1" values="-40%;140%" dur="{3.2 + i * 0.35:.2f}s" repeatCount="indefinite"/>'
            f'    <animate attributeName="x2" values="0%;180%" dur="{3.2 + i * 0.35:.2f}s" repeatCount="indefinite"/>'
            f'  </linearGradient>'
            f'  <clipPath id="{clip_id}"><rect x="{bar_x}" y="{ry - 8}" width="{fill_w:.1f}" height="15" rx="7.5"/></clipPath>'
            f'</defs>'
            f'<g class="prow" style="animation-delay:{delay:.2f}s">'
            f'  <rect x="46" y="{ry - 15}" width="28" height="28" rx="7" fill="{hi_col}"/>'
            f'  {icon_inner}'
            f'  <text x="90" y="{ry + 4}" class="skill">{escape(name)}</text>'
            f'  <rect x="{bar_x}" y="{ry - 8}" width="{bar_max_w:.0f}" height="15" rx="7.5" fill="#131926"/>'
            f'  <g class="pbar" style="transform-origin:{bar_x}px {ry}px;animation-delay:{delay + 0.12:.2f}s">'
            f'    <rect x="{bar_x}" y="{ry - 8}" width="{fill_w:.1f}" height="15" rx="7.5" fill="url(#{grad_id})"/>'
            f'    <g clip-path="url(#{clip_id})">'
            f'      <rect x="{bar_x}" y="{ry - 8}" width="{fill_w:.1f}" height="15" fill="url(#{shimmer_id})"/>'
            f'    </g>'
            f'    <circle cx="{bar_x + fill_w - 6:.1f}" cy="{ry - 0.5:.1f}" r="3.2" fill="#FFFFFF" fill-opacity="0.88" class="tip-glow"/>'
            f'  </g>'
            f'  <text x="1152" y="{ry + 5}" text-anchor="end" class="pct" style="fill:{hi_col}">{pct}%</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="394" viewBox="0 0 1200 394" role="img" aria-label="Powers — Mohammed Jabir Tech Stack Telemetry">
  <defs>
    <linearGradient id="powersBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{RED_3}"/>
      <stop offset="35%" stop-color="{CYN_3}"/>
      <stop offset="70%" stop-color="{GRN_3}"/>
      <stop offset="100%" stop-color="{RED_4}"/>
      <animate attributeName="x1" values="0%;100%;0%" dur="8s" repeatCount="indefinite"/>
      <animate attributeName="y2" values="100%;0%;100%" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <radialGradient id="powersAura" cx="18%" cy="12%" r="65%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.08"/>
      <stop offset="55%" stop-color="#39D353" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="0"/>
    </radialGradient>
    <style>
      .eyebrow {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 13px; font-weight: 700; letter-spacing: 0.22em; fill: {CYN_3}; }}
      .meta {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; letter-spacing: 0.12em; fill: #64748B; }}
      .skill {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 16.5px; font-weight: 700; fill: #F8FAFC; }}
      .pct {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 15.5px; font-weight: 700; }}
      @keyframes rowFade {{ 0% {{ opacity: 0; transform: translateY(10px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      @keyframes barLoad {{ 0% {{ transform: scaleX(0); }} 100% {{ transform: scaleX(1); }} }}
      @keyframes tipPulse {{ 0%, 100% {{ opacity: 0.95; }} 50% {{ opacity: 0.35; }} }}
      .prow {{ animation: rowFade 0.7s cubic-bezier(0.16, 1, 0.3, 1) both; }}
      .pbar {{ animation: barLoad 1.15s cubic-bezier(0.16, 1, 0.3, 1) both; }}
      .tip-glow {{ animation: tipPulse 2.2s ease-in-out infinite; }}
    </style>
  </defs>

  <rect width="1200" height="394" rx="18" fill="#080B12"/>
  <rect width="1200" height="394" rx="18" fill="url(#powersAura)"/>
  <rect x="1.5" y="1.5" width="1197" height="391" rx="16.5" fill="none" stroke="url(#powersBorder)" stroke-width="2.2"/>

  <!-- Eyebrow Header -->
  <text x="46" y="48" class="eyebrow">POWERS</text>
  <text x="148" y="48" class="meta">·  TECH STACK &amp; AUTOMATION DEPTH</text>
  <circle cx="944" cy="43" r="3.8" fill="{GRN_3}" class="tip-glow"/>
  <text x="1152" y="48" text-anchor="end" class="meta" fill="#94A3B8">LIVE PRODUCTION STACK</text>
  <line x1="46" y1="66" x2="1152" y2="66" stroke="#161D2B" stroke-width="1"/>

  {''.join(rows_svg)}
</svg>'''


# ---------------------------------------------------------------------------
# 04. ANIMATED STATS BARS (RISING TELEMETRY WAVE) + 10x10 WAFFLE SHIMMER
# ---------------------------------------------------------------------------
def build_stats_and_waffle(m: dict) -> str:
    bars = [
        ("Commits", m["commits"], 10, GRN_3, GRN_2),
        ("90d Output", m["last90_total"], 11, RED_3, RED_2),
        ("Peak Day", m["best_count"], 7, CYN_3, CYN_2),
        ("Streak", m["longest_streak"], 6, GRN_3, GRN_2),
        ("Repos", m["repos"], 4, RED_3, RED_2),
    ]
    bar_svg = []
    for bi, (label, val, rows_h, hi_col, lo_col) in enumerate(bars):
        bx = 58 + bi * 102
        base_y = 248
        top_y = base_y - rows_h * 14 - 10
        bar_svg.append(f'<text x="{bx + 24}" y="{top_y}" text-anchor="middle" class="val" fill="{hi_col}">{val}</text>')
        for r in range(rows_h):
            sy = base_y - (r + 1) * 14
            fill = hi_col if r >= rows_h - 3 else lo_col
            for col in range(3):
                sx = bx + col * 16
                delay = bi * 0.25 + r * 0.09
                bar_svg.append(
                    f'<rect x="{sx}" y="{sy}" width="12" height="10" rx="2" fill="{fill}" class="bsq" style="animation-delay:{delay:.2f}s"/>'
                )
        bar_svg.append(f'<text x="{bx + 24}" y="272" text-anchor="middle" class="mono-xs" fill="#94A3B8">{label}</text>')

    slices = [
        ("n8n & AI Agents", 26, GRN_3),
        ("MCP & Webhooks", 24, RED_3),
        ("Python (OOP & APIs)", 20, CYN_3),
        ("HTML5 / CSS3 & Web", 16, RED_2),
        ("Coolify & Cloudflare", 14, GRN_2),
    ]
    cell_colors = []
    for _, count, col in slices:
        cell_colors.extend([col] * count)

    waffle_rects = []
    wx0, wy0 = 642, 86
    for i, col in enumerate(cell_colors):
        r, c = divmod(i, 10)
        delay = (r + c) * 0.11
        waffle_rects.append(
            f'<rect x="{wx0 + c * 18}" y="{wy0 + r * 18}" width="14" height="14" rx="2.5" '
            f'fill="{col}" class="wfl" style="animation-delay:{delay:.2f}s"/>'
        )

    legend_svg = []
    for si, (name, pct, col) in enumerate(slices):
        ly = 106 + si * 32
        legend_svg.append(
            f'<rect x="850" y="{ly - 10}" width="11" height="11" rx="2.5" fill="{col}"/>'
            f'<text x="872" y="{ly}" class="leg">{escape(name)}</text>'
            f'<text x="1156" y="{ly}" text-anchor="end" class="mono-xs" fill="#94A3B8">{pct}%</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="316" viewBox="0 0 1200 316" role="img" aria-label="Mohammed Jabir Animated Stats and Core Stack Matrix">
  <defs>
    <linearGradient id="headGlint" x1="-40%" y1="0%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#39D353" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#F43F5E" stop-opacity="0"/>
      <animate attributeName="x1" values="-40%;120%" dur="5s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;160%" dur="5s" repeatCount="indefinite"/>
    </linearGradient>
    <style>
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 14px; font-weight: 700; fill: #F8FAFC; }}
      .mono-xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; }}
      .val {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 15px; font-weight: 700; }}
      .leg {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12.5px; fill: #E2E8F0; }}
      @keyframes eqWave {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.42; transform: scale(0.92); }}
      }}
      @keyframes panelSlide {{
        0% {{ opacity: 0; transform: translateY(14px); }}
        100% {{ opacity: 1; transform: translateY(0px); }}
      }}
      .bsq {{ transform-box: fill-box; transform-origin: center; animation: eqWave 2.8s ease-in-out infinite; }}
      .wfl {{ transform-box: fill-box; transform-origin: center; animation: eqWave 3.6s ease-in-out infinite; }}
      .p-left {{ animation: panelSlide 0.78s cubic-bezier(0.16, 1, 0.3, 1) 0.10s both; }}
      .p-right {{ animation: panelSlide 0.78s cubic-bezier(0.16, 1, 0.3, 1) 0.28s both; }}
    </style>
  </defs>

  <g class="p-left">
  <rect x="0" y="0" width="588" height="316" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="28" y="49" width="532" height="1.5" fill="url(#headGlint)"/>
  <rect x="28" y="24" width="10" height="10" rx="2" fill="{RED_3}"/>
  <rect x="42" y="24" width="10" height="10" rx="2" fill="{GRN_3}"/>
  <text x="64" y="34" class="title">stats</text>
  <text x="112" y="34" class="mono-xs" fill="#64748B">last 12 months · log scale</text>
  {''.join(bar_svg)}
  <text x="294" y="298" text-anchor="middle" class="mono-xs" fill="#475569">40% red · 40% green · 20% cyan telemetry</text>
  </g>

  <g class="p-right">
  <rect x="612" y="0" width="588" height="316" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="642" y="49" width="530" height="1.5" fill="url(#headGlint)"/>
  <rect x="642" y="24" width="10" height="10" rx="2" fill="{GRN_3}"/>
  <rect x="656" y="24" width="10" height="10" rx="2" fill="{CYN_3}"/>
  <text x="678" y="34" class="title">core stack</text>
  <text x="764" y="34" class="mono-xs" fill="#64748B">10×10 builder matrix</text>
  {''.join(waffle_rects)}
  {''.join(legend_svg)}
  <text x="642" y="294" class="mono-xs" fill="#64748B">1 square = 1% focus · Python &amp; HTML/CSS + AI-native automation</text>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 05. CLEAN CYAN ACTIVITY SPLINE (NO DUPLICATE HEATMAP!) + SMIL ORB + RADAR
# ---------------------------------------------------------------------------
def build_activity_cyan_panel(m: dict) -> str:
    last90 = m["last90"]
    max_v = max(d["contributionCount"] for d in last90) or 10
    y_ceil = int(math.ceil(max_v / 20.0) * 20)
    x0, x1 = 74.0, 1148.0
    y0, y1 = 158.0, 314.0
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
            f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="#142233" stroke-width="1" stroke-dasharray="3 5"/>'
            f'<text x="{x0 - 14}" y="{gy + 3.5:.1f}" text-anchor="end" class="mono-xs" fill="#475569">{gv}</text>'
        )

    m_ticks = []
    seen_m = set()
    for px, _, dt, _ in pts:
        ym = dt[:7]
        if ym not in seen_m and int(dt[8:10]) <= 5:
            seen_m.add(ym)
            m_ticks.append(f'<text x="{px:.1f}" y="{y1 + 22}" text-anchor="middle" class="mono-xs" fill="#64748B">{MONTHS_SHORT[int(dt[5:7])]}</text>')

    pill_x = peak[0] + 18 if peak[0] < 930 else peak[0] - 208
    pill_y = max(peak[1] - 15, 140)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="370" viewBox="0 0 1200 370" role="img" aria-label="Mohammed Jabir 90-Day Cyan Activity Telemetry">
  <defs>
    <radialGradient id="cyanAura" cx="72%" cy="18%" r="60%">
      <stop offset="0%" stop-color="#0EA5E9" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="cyanArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.34"/>
      <stop offset="70%" stop-color="#0284C7" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="radarGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/>
      <stop offset="85%" stop-color="#38BDF8" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#7DD3FC" stop-opacity="0.55"/>
    </linearGradient>
    <filter id="cyanGlow" x="-6%" y="-30%" width="112%" height="160%">
      <feGaussianBlur stdDeviation="3.4" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="plotClip"><rect x="{x0}" y="{y0 - 16}" width="{pw}" height="{ph + 20}"/></clipPath>
    <style>
      .mono-xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; letter-spacing: 0.08em; }}
      .kpi {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 32px; font-weight: 700; fill: #F8FAFC; }}
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 13px; fill: #64748B; }}
      @keyframes sonar {{ 0% {{ r: 6; opacity: 0.85; }} 100% {{ r: 22; opacity: 0; }} }}
      @keyframes radarSweep {{ 0% {{ transform: translateX(-80px); }} 100% {{ transform: translateX({pw + 80:.0f}px); }} }}
      @keyframes traceDraw {{ 0% {{ stroke-dashoffset: 1; }} 22%, 88% {{ stroke-dashoffset: 0; }} 100% {{ stroke-dashoffset: -1; }} }}
      @keyframes actLoad {{ 0% {{ opacity: 0; transform: translateY(12px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .sonar1 {{ animation: sonar 2.4s ease-out 0s infinite; }}
      .sonar2 {{ animation: sonar 2.4s ease-out 1.2s infinite; }}
      .radar {{ animation: radarSweep 7s linear infinite; }}
      .trace {{ stroke-dasharray: 1; stroke-dashoffset: 1; animation: traceDraw 8s cubic-bezier(0.4, 0, 0.2, 1) infinite; }}
      .aload {{ animation: actLoad 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.12s both; }}
    </style>
  </defs>

  <g class="aload">
  <rect width="1200" height="370" rx="16" fill="#070C14"/>
  <rect width="1200" height="370" rx="16" fill="url(#cyanAura)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="368.5" rx="15.5" fill="none" stroke="#16293D" stroke-width="1.2"/>

  <!-- Header -->
  <text x="42" y="38" class="mono-xs" fill="#64748B">CONTRIBUTION ACTIVITY  ·  @MOHAMMEDJABIR18  ·  90-DAY LIVE VELOCITY</text>
  <circle cx="944" cy="34" r="3.5" fill="{GRN_3}">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="1156" y="38" text-anchor="end" class="mono-xs" fill="{CYN_3}">{m["total_year"]} / YEAR · LIVE TELEMETRY</text>

  <!-- 4 Colored KPIs -->
  <text x="42" y="88" class="kpi" style="fill:{CYN_3}">{m["last90_total"]}</text>
  <text x="42" y="109" class="sub">contributions · last 90 days</text>

  <text x="342" y="88" class="kpi">{m["last90_active"]}</text>
  <text x="342" y="109" class="sub">active days (90d)</text>

  <text x="614" y="88" class="kpi" style="fill:{RED_4}">{m["best_count"]}</text>
  <text x="614" y="109" class="sub">best day · {m["best_label"]}</text>

  <text x="886" y="88" class="kpi" style="fill:{GRN_3}">{m["longest_streak"]}d</text>
  <text x="886" y="109" class="sub">longest streak ({m["longest_range"]})</text>

  <!-- Gridlines + Sweeping Radar Band -->
  {''.join(glines)}
  <g clip-path="url(#plotClip)">
    <rect x="{x0}" y="{y0 - 16}" width="72" height="{ph + 20}" fill="url(#radarGrad)" class="radar"/>
  </g>

  <!-- Area + Base Spline + Animated pathLength=1 Trace + SMIL Riding Telemetry Orb -->
  <path d="{area_d}" fill="url(#cyanArea)"/>
  <path id="activityCurve" d="{line_d}" fill="none" stroke="{CYN_2}" stroke-opacity="0.45" stroke-width="2" stroke-linecap="round"/>
  <path pathLength="1" d="{line_d}" fill="none" stroke="{CYN_3}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" filter="url(#cyanGlow)" class="trace"/>
  <circle r="5" fill="#FFFFFF" stroke="{CYN_3}" stroke-width="2" filter="url(#cyanGlow)">
    <animateMotion dur="7s" repeatCount="indefinite"><mpath href="#activityCurve"/></animateMotion>
  </circle>

  <!-- Dual Sonar Rings + Peak Pill -->
  <circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="6" fill="none" stroke="{CYN_3}" stroke-width="2" class="sonar1"/>
  <circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="6" fill="none" stroke="{RED_4}" stroke-width="1.5" class="sonar2"/>
  <circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="5.5" fill="#070C14" stroke="{CYN_4}" stroke-width="2.5"/>
  <rect x="{pill_x:.1f}" y="{pill_y:.1f}" width="190" height="30" rx="15" fill="#0A1929" stroke="#22577A" stroke-width="1.2"/>
  <text x="{pill_x + 95:.1f}" y="{pill_y + 19:.1f}" text-anchor="middle" class="mono-xs" fill="#E2E8F0">Peak · {m["best_label"]} · {m["best_count"]}</text>

  {''.join(m_ticks)}
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 06. 3D ISOMETRIC CONTRIBUTION CITY + SKYLINE DRONE ORB + PULSING BEACONS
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
            base_polys.append(f'<polygon points="{pts_str}" fill="#0A141A" stroke="#142C36" stroke-width="0.7"/>')
            if cnt > 0:
                h = 9.0 + math.pow(cnt, 0.72) * 7.2
                if cnt >= 25:
                    top_c, left_c, right_c, beacon = "#FB7185", "#E11D48", "#881337", True
                elif cnt >= 10:
                    if (wi + di) % 2 == 0:
                        top_c, left_c, right_c, beacon = "#F43F5E", "#BE123C", "#7F1D1D", False
                    else:
                        top_c, left_c, right_c, beacon = "#56D364", "#26A641", "#0E4429", False
                elif cnt >= 4:
                    top_c, left_c, right_c, beacon = "#39D353", "#1F883D", "#0E4429", False
                else:
                    top_c, left_c, right_c, beacon = "#38BDF8", "#0284C7", "#0C4A6E", False

                pad = 0.10
                b0, b1, b2, b3 = iso(wi + pad, di + pad, 0), iso(wi + 1 - pad, di + pad, 0), iso(wi + 1 - pad, di + 1 - pad, 0), iso(wi + pad, di + 1 - pad, 0)
                t0, t1, t2, t3 = iso(wi + pad, di + pad, h), iso(wi + 1 - pad, di + pad, h), iso(wi + 1 - pad, di + 1 - pad, h), iso(wi + pad, di + 1 - pad, h)

                top_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (t0, t1, t2, t3))
                left_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (t3, t2, b2, b3))
                right_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (t2, t1, b1, b2))

                cx_top, cy_top = (t0[0] + t2[0]) / 2.0, (t0[1] + t2[1]) / 2.0
                beacon_svg = (
                    f'<circle cx="{cx_top:.1f}" cy="{cy_top:.1f}" r="3.2" fill="#7DD3FC" class="beacon"/>'
                    f'<circle cx="{cx_top:.1f}" cy="{cy_top:.1f}" r="6" fill="none" stroke="#38BDF8" stroke-width="1.2" class="b-ring"/>'
                    if beacon else ""
                )
                delay = (wi * 0.05 + di * 0.06)
                rise_d = min(1.4, wi * 0.022 + di * 0.03)
                towers.append((
                    wi + di,
                    f'<g class="tower-rise" style="animation-delay:{rise_d:.2f}s">'
                    f'<g class="tower" style="animation-delay:{delay:.2f}s">'
                    f'<polygon points="{left_pts}" fill="{left_c}"/>'
                    f'<polygon points="{right_pts}" fill="{right_c}"/>'
                    f'<polygon points="{top_pts}" fill="{top_c}"/>'
                    f'{beacon_svg}'
                    f'<title>{d["date"]}: {cnt} contributions</title></g></g>'
                ))

    towers.sort(key=lambda item: item[0])
    s0, s1 = iso(0, 0, 82), iso(52, 6, 82)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="476" viewBox="0 0 1200 476" role="img" aria-label="The City I Built This Year — 3D Isometric Contribution City">
  <defs>
    <radialGradient id="cityGlow" cx="68%" cy="48%" r="58%">
      <stop offset="0%" stop-color="#0E4429" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="#082F49" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="1"/>
    </radialGradient>
    <filter id="droneG" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .eyebrow {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11.5px; letter-spacing: 0.16em; fill: #38BDF8; }}
      .big {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 48px; font-weight: 800; fill: #F8FAFC; }}
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 14px; fill: #94A3B8; }}
      .stat {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 13px; fill: #CBD5E1; }}
      @keyframes beaconPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.2; }} }}
      @keyframes ringOut {{ 0% {{ r: 3; opacity: 0.9; }} 100% {{ r: 12; opacity: 0; }} }}
      @keyframes cityWave {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
      @keyframes towerRise {{ 0% {{ opacity: 0; transform: translateY(22px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .beacon {{ animation: beaconPulse 1.6s ease-in-out infinite; }}
      .b-ring {{ animation: ringOut 2.2s ease-out infinite; }}
      .tower {{ animation: cityWave 4.8s ease-in-out infinite; }}
      .tower-rise {{ animation: towerRise 0.85s cubic-bezier(0.16, 1, 0.3, 1) both; }}
    </style>
  </defs>

  <rect width="1200" height="476" rx="16" fill="#07090D"/>
  <rect width="1200" height="476" rx="16" fill="url(#cityGlow)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="474.5" rx="15.5" fill="none" stroke="#163038" stroke-width="1.2"/>

  <text x="46" y="54" class="eyebrow">CONTRIBUTION CITY · THE CITY I BUILT THIS YEAR</text>
  <text x="46" y="114" class="big">{m["total_year"]}</text>
  <text x="46" y="140" class="sub">contributions in the last year</text>

  <rect x="46" y="168" width="10" height="10" rx="2" fill="{GRN_3}"/>
  <text x="64" y="177" class="stat">{m["active_year"]} active days</text>
  <rect x="46" y="196" width="10" height="10" rx="2" fill="{RED_3}"/>
  <text x="64" y="205" class="stat">Busiest day: {m["best_count"]} ({m["best_label"]})</text>
  <rect x="46" y="224" width="10" height="10" rx="2" fill="{CYN_3}"/>
  <text x="64" y="233" class="stat">Longest streak: {m["longest_streak"]} days</text>

  {''.join(base_polys)}
  {''.join(t[1] for t in towers)}

  <!-- SMIL Atmospheric Dual Skyline Drone Orbs (Cyan + Counter-Patrol Signal Red) -->
  <path id="skyTrack" d="M {s0[0]:.1f} {s0[1]:.1f} Q 680 118 {s1[0]:.1f} {s1[1]:.1f}" fill="none" stroke="#38BDF8" stroke-opacity="0.18" stroke-width="1.2" stroke-dasharray="4 6"/>
  <path id="skyTrackRev" d="M {s1[0]:.1f} {s1[1] + 24:.1f} Q 640 215 {s0[0]:.1f} {s0[1] + 28:.1f}" fill="none" stroke="#F43F5E" stroke-opacity="0.14" stroke-width="1.1" stroke-dasharray="3 7"/>
  <circle r="4.5" fill="#7DD3FC" filter="url(#droneG)">
    <animateMotion dur="8.5s" repeatCount="indefinite"><mpath href="#skyTrack"/></animateMotion>
  </circle>
  <circle r="3.8" fill="#FB7185" filter="url(#droneG)">
    <animateMotion dur="11s" repeatCount="indefinite"><mpath href="#skyTrackRev"/></animateMotion>
  </circle>

  <text x="46" y="438" class="stat" fill="#39D353">@mohammedjabir18</text>
  <text x="46" y="456" class="eyebrow" fill="#475569" font-size="10">3D ISOMETRIC ENGINE · 40% RED / 40% GREEN / 20% CYAN</text>
</svg>'''


# ---------------------------------------------------------------------------
# 07. SPACE SHOOTER ARCADE + CRT SCANLINE OVERLAY (Video 3 Style!)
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
                fill = "#121620"
            elif cnt <= 3:
                fill = GRN_1 if wi % 2 == 0 else RED_1
            elif cnt <= 10:
                fill = GRN_2 if wi % 2 == 0 else RED_2
            elif cnt <= 24:
                fill = GRN_3 if wi % 2 == 0 else RED_3
            else:
                fill = RED_4
            extra_cls = f' class="hit-{target_map[(wi, di)]}"' if (wi, di) in target_map else ""
            grid_rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{fill}"{extra_cls}/>')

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
        l_col = RED_4 if idx % 2 == 0 else CYN_3
        laser_css.append(
            f"@keyframes laser{idx} {{ 0%, {max(0, fp - 2)}% {{ opacity: 0; }} {fp}% {{ opacity: 1; }} {min(99, fp + 4)}% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}"
            f".lz-{idx} {{ opacity: 0; animation: laser{idx} 15s linear infinite; }}"
        )
        hit_css.append(
            f"@keyframes hit{idx} {{ 0%, {fp}% {{ fill-opacity: 1; }} {min(99, fp + 2)}% {{ fill: #FFFFFF; fill-opacity: 1; }} {min(99, fp + 6)}% {{ fill: #38BDF8; fill-opacity: 0.25; }} 98% {{ fill-opacity: 0.25; }} 100% {{ fill-opacity: 1; }} }}"
            f".hit-{idx} {{ animation: hit{idx} 15s linear infinite; }}"
        )
        laser_els.append(
            f'<g class="lz-{idx}">'
            f'<line x1="{tx:.1f}" y1="228" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{l_col}" stroke-width="3" stroke-dasharray="6 4" stroke-linecap="round"/>'
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="11" fill="none" stroke="{RED_4}" stroke-width="2"/>'
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="4.5" fill="#FFFFFF"/>'
            f'</g>'
        )

    tot = m["total_year"]
    scores = [27, 145, 289, 462, 644, tot]
    windows = [(0, 24), (24, 42), (42, 60), (60, 78), (78, 93), (93, 100)]
    score_css, score_els = [], []
    for idx, (sc, (a, b)) in enumerate(zip(scores, windows)):
        score_css.append(
            f"@keyframes sc{idx} {{ 0%, {max(0, a - 0.1):.1f}% {{ opacity: 0; }} {a:.1f}%, {b - 0.2:.1f}% {{ opacity: 1; }} {b:.1f}%, 100% {{ opacity: 0; }} }}"
            f".sc-{idx} {{ opacity: 0; animation: sc{idx} 15s steps(1) infinite; }}"
        )
        score_els.append(f'<text x="980" y="294" text-anchor="end" class="score sc-{idx}">SCORE {sc:03d}</text>')

    leg_cols = ["#121620", GRN_2, GRN_3, RED_3, RED_4]
    leg_svg = "".join(f'<rect x="{1042 + i * 16}" y="283" width="11" height="11" rx="2" fill="{c}"/>' for i, c in enumerate(leg_cols))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="318" viewBox="0 0 1200 318" role="img" aria-label="Space Shooter Live Contribution Arcade">
  <defs>
    <linearGradient id="crtBar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="arcadeClip"><rect x="1" y="49" width="1198" height="220"/></clipPath>
    <style>
      .mono-xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; letter-spacing: 0.12em; }}
      .score {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12px; font-weight: 700; letter-spacing: 0.1em; fill: #F8FAFC; }}
      @keyframes shipMove {{ {ship_kf} }}
      @keyframes thruster {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      @keyframes crtMove {{ 0% {{ transform: translateY(-20px); }} 100% {{ transform: translateY(240px); }} }}
      .ship {{ animation: shipMove 15s ease-in-out infinite; }}
      .thruster {{ animation: thruster 0.3s linear infinite; }}
      .crt {{ animation: crtMove 6s linear infinite; }}
      {''.join(laser_css)}
      {''.join(hit_css)}
      {''.join(score_css)}
    </style>
  </defs>

  <rect width="1200" height="318" rx="14" fill="#07090D"/>
  <rect x="0.75" y="0.75" width="1198.5" height="316.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>

  <circle cx="34" cy="30" r="4.5" fill="{RED_3}"/>
  <circle cx="50" cy="30" r="4.5" fill="{GRN_3}"/>
  <circle cx="66" cy="30" r="4.5" fill="{CYN_3}"/>
  <text x="88" y="34" class="mono-xs" fill="#F8FAFC" font-weight="700">SPACE SHOOTER  //  CONTRIBUTION ARCADE</text>
  <text x="1164" y="34" text-anchor="end" class="mono-xs" fill="#64748B">@MOHAMMEDJABIR18 · LIVE SVG</text>
  <line x1="26" y1="48" x2="1174" y2="48" stroke="#161C26" stroke-width="1"/>

  <text x="30" y="102" class="mono-xs" fill="#475569">MON</text>
  <text x="30" y="142" class="mono-xs" fill="#475569">WED</text>
  <text x="30" y="182" class="mono-xs" fill="#475569">FRI</text>

  {''.join(grid_rects)}
  {''.join(laser_els)}

  <g class="ship">
    <rect x="-4" y="226" width="8" height="6" rx="1" fill="#F8FAFC"/>
    <rect x="-12" y="232" width="24" height="8" rx="1.5" fill="#E2E8F0"/>
    <rect x="-20" y="240" width="40" height="9" rx="2" fill="#CBD5E1"/>
    <rect x="-20" y="236" width="6" height="10" rx="1" fill="{RED_3}"/>
    <rect x="14" y="236" width="6" height="10" rx="1" fill="{RED_3}"/>
    <rect x="-5" y="238" width="10" height="6" rx="1.5" fill="{CYN_3}"/>
    <rect x="-12" y="250" width="5" height="7" rx="1" fill="{GRN_3}" class="thruster"/>
    <rect x="7" y="250" width="5" height="7" rx="1" fill="{CYN_3}" class="thruster"/>
  </g>

  <g clip-path="url(#arcadeClip)">
    <rect x="1" y="49" width="1198" height="18" fill="url(#crtBar)" class="crt"/>
  </g>

  <line x1="26" y1="270" x2="1174" y2="270" stroke="#161C26" stroke-width="1"/>
  <rect x="30" y="283" width="10" height="10" rx="2" fill="{RED_3}"/>
  <text x="48" y="293" class="mono-xs" fill="#64748B">GITHUB GRAPHQL  ·  OP-SHIP 2027  ·  6 LIVE TARGETS</text>
  {''.join(score_els)}
  <text x="1002" y="293" class="mono-xs" fill="#64748B">LESS</text>
  {leg_svg}
  <text x="1130" y="293" class="mono-xs" fill="#94A3B8">MORE</text>
</svg>'''


# ---------------------------------------------------------------------------
# 08. 6 CLICKABLE PROJECT CARDS WITH SMIL GLASS SHIMMER + ARROW NUDGE
# ---------------------------------------------------------------------------
def build_project_card(idx: int, title: str, subtitle: str, desc1: str, desc2: str, tags: list[str], accent: str, badge: str) -> str:
    tag_svg = []
    tx = 24
    for tg in tags:
        tw = len(tg) * 7.2 + 18
        tag_svg.append(
            f'<rect x="{tx}" y="138" width="{tw:.0f}" height="22" rx="4" fill="#131924" stroke="#222B3B" stroke-width="1"/>'
            f'<text x="{tx + tw / 2:.1f}" y="153" text-anchor="middle" class="tag">{escape(tg)}</text>'
        )
        tx += tw + 8
    dur = 5.5 + idx * 0.6

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="182" viewBox="0 0 584 182" role="img" aria-label="{escape(title)}">
  <defs>
    <linearGradient id="cShim{idx}" x1="-60%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{accent}" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
      <animate attributeName="x1" values="-60%;150%" dur="{dur:.1f}s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;210%" dur="{dur:.1f}s" repeatCount="indefinite"/>
    </linearGradient>
    <clipPath id="cc{idx}"><rect width="584" height="182" rx="12"/></clipPath>
    <style>
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 17px; font-weight: 700; fill: #F8FAFC; }}
      .sub {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; fill: #64748B; }}
      .desc {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 12.8px; fill: #CBD5E1; }}
      .tag {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 10.5px; fill: #94A3B8; }}
      .arrow {{ font-family: ui-monospace, SFMono-Regular, monospace; font-size: 16px; fill: {accent}; }}
      @keyframes liveDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.28; }} }}
      @keyframes nudge {{ 0%, 100% {{ transform: translate(0px, 0px); }} 50% {{ transform: translate(3px, -3px); }} }}
      @keyframes edgeOrbit {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      @keyframes cardLoad {{ 0% {{ opacity: 0; transform: translateY(14px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .ld {{ animation: liveDot 2.2s ease-in-out infinite; }}
      .arr {{ animation: nudge 2.4s ease-in-out infinite; }}
      .orbit {{ stroke-dasharray: 0.16 0.84; animation: edgeOrbit {dur + 1.2:.1f}s linear infinite; }}
      .cload {{ animation: cardLoad 0.75s cubic-bezier(0.16, 1, 0.3, 1) {idx * 0.12:.2f}s both; }}
    </style>
  </defs>
  <g class="cload">
  <g clip-path="url(#cc{idx})">
    <rect width="584" height="182" fill="{CARD}"/>
    <rect width="584" height="182" fill="url(#cShim{idx})"/>
  </g>
  <rect x="0.75" y="0.75" width="582.5" height="180.5" rx="11.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
  <rect pathLength="1" x="0.75" y="0.75" width="582.5" height="180.5" rx="11.5" fill="none" stroke="{accent}" stroke-width="1.8" stroke-opacity="0.82" class="orbit"/>
  <rect x="24" y="1" width="120" height="2.5" rx="1" fill="{accent}"/>

  <rect x="24" y="24" width="12" height="12" rx="2.5" fill="{accent}" class="ld"/>
  <text x="46" y="35" class="title">{escape(title)}</text>
  <rect x="466" y="19" width="94" height="22" rx="11" fill="#121822" stroke="{accent}" stroke-opacity="0.45" stroke-width="1"/>
  <text x="513" y="34" text-anchor="middle" class="sub" style="fill:{accent}">{escape(badge)}</text>

  <text x="24" y="58" class="sub">{escape(subtitle)}</text>
  <text x="24" y="90" class="desc">{escape(desc1)}</text>
  <text x="24" y="110" class="desc">{escape(desc2)}</text>

  {''.join(tag_svg)}
  <g class="arr"><text x="554" y="154" text-anchor="end" class="arrow">↗</text></g>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 09. 4 CLICKABLE CTA BUTTONS WITH CYCLING PIXEL CORNERS + SHIMMER
# ---------------------------------------------------------------------------
def build_cta_button(idx: int, label: str, handle: str, accent: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="284" height="68" viewBox="0 0 284 68" role="img" aria-label="{escape(label)}">
  <defs>
    <linearGradient id="bShim{idx}" x1="-60%" y1="0%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{accent}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
      <animate attributeName="x1" values="-60%;150%" dur="{4.2 + idx * 0.5:.1f}s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;210%" dur="{4.2 + idx * 0.5:.1f}s" repeatCount="indefinite"/>
    </linearGradient>
    <clipPath id="bc{idx}"><rect width="284" height="68" rx="12"/></clipPath>
    <style>
      .lbl {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 16px; font-weight: 700; fill: #F8FAFC; }}
      .sub {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; fill: #94A3B8; }}
      @keyframes cyc {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
      @keyframes nudge {{ 0%, 100% {{ transform: translate(0, 0); }} 50% {{ transform: translate(3px, -2px); }} }}
      @keyframes btnOrbit {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      @keyframes btnLoad {{ 0% {{ opacity: 0; transform: translateY(10px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .s1 {{ animation: cyc 2.0s ease-in-out 0.0s infinite; }}
      .s2 {{ animation: cyc 2.0s ease-in-out 0.5s infinite; }}
      .s3 {{ animation: cyc 2.0s ease-in-out 1.0s infinite; }}
      .s4 {{ animation: cyc 2.0s ease-in-out 1.5s infinite; }}
      .arr {{ animation: nudge 2.2s ease-in-out infinite; }}
      .borb {{ stroke-dasharray: 0.20 0.80; animation: btnOrbit {4.6 + idx * 0.6:.1f}s linear infinite; }}
      .bload {{ animation: btnLoad 0.68s cubic-bezier(0.16, 1, 0.3, 1) {idx * 0.12:.2f}s both; }}
    </style>
  </defs>
  <g class="bload">
  <g clip-path="url(#bc{idx})">
    <rect width="284" height="68" fill="{CARD}"/>
    <rect width="284" height="68" fill="url(#bShim{idx})"/>
  </g>
  <rect x="0.75" y="0.75" width="282.5" height="66.5" rx="11.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
  <rect pathLength="1" x="0.75" y="0.75" width="282.5" height="66.5" rx="11.5" fill="none" stroke="{accent}" stroke-width="1.7" stroke-opacity="0.78" class="borb"/>
  <rect x="18" y="18" width="12" height="12" rx="2.5" fill="{accent}" class="s1"/>
  <rect x="33" y="18" width="12" height="12" rx="2.5" fill="{accent}" class="s2"/>
  <rect x="33" y="33" width="12" height="12" rx="2.5" fill="{accent}" class="s3"/>
  <rect x="18" y="33" width="12" height="12" rx="2.5" fill="{accent}" class="s4"/>
  <text x="60" y="32" class="lbl">{escape(label)}</text>
  <text x="60" y="50" class="sub">{escape(handle)}</text>
  <g class="arr"><text x="256" y="40" text-anchor="end" font-family="monospace" font-size="18" fill="{accent}">↗</text></g>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 10. ANIMATED `git push origin main` TERMINAL FOOTER
# ---------------------------------------------------------------------------
def build_git_push_footer(m: dict) -> str:
    squares = []
    for i in range(52):
        x = 34 + i * 16.4
        col = (RED_3 if i % 2 == 0 else RED_4) if i < 21 else ((GRN_3 if i % 2 == 0 else GRN_4) if i < 42 else CYN_3)
        delay = i * 0.045
        squares.append(
            f'<rect x="{x:.1f}" y="72" width="11.5" height="11.5" rx="2.5" fill="{col}" class="psq" style="animation-delay:{delay:.2f}s"/>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="132" viewBox="0 0 1200 132" role="img" aria-label="git push origin main — Everything up-to-date">
  <defs>
    <filter id="pktG" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 13px; }}
      .xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; fill: #64748B; }}
      @keyframes wave {{ 0%, 100% {{ opacity: 1; transform: scale(1); }} 50% {{ opacity: 0.25; transform: scale(0.85); }} }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      .psq {{ transform-box: fill-box; transform-origin: center; animation: wave 2.6s ease-in-out infinite; }}
      .cur {{ animation: blink 1s steps(1) infinite; }}
    </style>
  </defs>
  <rect width="1200" height="132" rx="14" fill="{CARD}"/>
  <rect x="0.75" y="0.75" width="1198.5" height="130.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>

  <text x="34" y="34" class="mono" fill="{CYN_3}">$</text>
  <text x="50" y="34" class="mono" fill="#F8FAFC" font-weight="600">git push origin main</text>
  <rect x="218" y="22" width="7" height="14" rx="1" fill="{GRN_3}" class="cur"/>
  <text x="34" y="56" class="xs">Writing objects: 100% ({m["total_year"]}/{m["total_year"]}), done.  ·  Zero daily bot spam</text>

  {''.join(squares)}
  <path id="pushTrack" d="M 38 77.7 L 882 77.7" fill="none"/>
  <circle r="4.2" fill="#FFFFFF" filter="url(#pktG)">
    <animateMotion dur="3.4s" repeatCount="indefinite"><mpath href="#pushTrack"/></animateMotion>
  </circle>
  <text x="1164" y="82" text-anchor="end" class="mono" fill="{GRN_3}">Everything up-to-date</text>

  <text x="34" y="112" class="xs" fill="#94A3B8">MOHAMMEDJABIR.ME  ·  OPEN IMMEDIATELY (REMOTE / UAE RELOCATION)  ·  DUBAI / ABU DHABI</text>
  <text x="1164" y="112" text-anchor="end" class="xs">github.com/MohammedJabir18</text>
</svg>'''


# ---------------------------------------------------------------------------
# 11. ULTRA-CREATIVE THEME-MATCHED FOOTER BUTTONS (PROFILE TELEMETRY & SUPPORT OSS)
# ---------------------------------------------------------------------------
def build_footer_profile_views_btn(m: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="92" viewBox="0 0 584 92" role="img" aria-label="Live Profile Telemetry — MohammedJabir18">
  <defs>
    <linearGradient id="fvGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{RED_3}"/>
      <stop offset="55%" stop-color="{CYN_3}"/>
      <stop offset="100%" stop-color="{GRN_3}"/>
    </linearGradient>
    <linearGradient id="fvShim" x1="-50%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{RED_3}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{CYN_3}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{RED_3}" stop-opacity="0"/>
      <animate attributeName="x1" values="-50%;150%" dur="5.2s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;200%" dur="5.2s" repeatCount="indefinite"/>
    </linearGradient>
    <filter id="fvGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="2.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="fvClip"><rect width="584" height="92" rx="14"/></clipPath>
    <style>
      .t {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 16.5px; font-weight: 700; fill: #F8FAFC; }}
      .s {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; fill: #94A3B8; }}
      .pill {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11.5px; font-weight: 700; letter-spacing: 0.08em; fill: {RED_4}; }}
      @keyframes radarOut {{ 0% {{ r: 6; opacity: 0.9; }} 100% {{ r: 22; opacity: 0; }} }}
      @keyframes blinkDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
      @keyframes orbit {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      @keyframes enterUp {{ 0% {{ opacity: 0; transform: translateY(12px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .r1 {{ animation: radarOut 2.4s ease-out 0s infinite; }}
      .r2 {{ animation: radarOut 2.4s ease-out 1.2s infinite; }}
      .bd {{ animation: blinkDot 1.6s ease-in-out infinite; }}
      .orb {{ stroke-dasharray: 0.18 0.82; animation: orbit 6.2s linear infinite; }}
      .boot {{ animation: enterUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.15s both; }}
    </style>
  </defs>
  <g class="boot">
    <g clip-path="url(#fvClip)">
      <rect width="584" height="92" fill="{CARD}"/>
      <rect width="584" height="92" fill="url(#fvShim)"/>
    </g>
    <rect x="0.75" y="0.75" width="582.5" height="90.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
    <rect pathLength="1" x="0.75" y="0.75" width="582.5" height="90.5" rx="13.5" fill="none" stroke="url(#fvGrad)" stroke-width="1.9" stroke-opacity="0.88" class="orb"/>

    <!-- Left Animated Radar Telemetry Eye -->
    <rect x="18" y="18" width="56" height="56" rx="12" fill="#0A1019" stroke="#1E2B3E" stroke-width="1.2"/>
    <circle cx="46" cy="46" r="6" fill="none" stroke="{CYN_3}" stroke-width="1.5" class="r1"/>
    <circle cx="46" cy="46" r="6" fill="none" stroke="{RED_3}" stroke-width="1.5" class="r2"/>
    <path d="M 28 46 Q 46 31 64 46 Q 46 61 28 46 Z" fill="none" stroke="{CYN_3}" stroke-width="1.8"/>
    <circle cx="46" cy="46" r="5" fill="{RED_3}" class="bd"/>
    <circle cx="46" cy="46" r="2" fill="#FFFFFF"/>

    <!-- Title & Live Metrics -->
    <text x="90" y="39" class="t">Profile Views &amp; Telemetry</text>
    <text x="90" y="61" class="s">{m["total_year"]} contributions · {m["repos"]} repos · {m["longest_streak"]}d streak</text>

    <!-- Live Mini ECG Heartbeat Sparkline + SMIL Orb -->
    <path id="ecgPath" d="M 350 46 L 368 46 L 375 32 L 384 60 L 392 28 L 401 54 L 408 46 L 426 46" fill="none" stroke="url(#fvGrad)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
    <circle r="3.2" fill="#FFFFFF" filter="url(#fvGlow)">
      <animateMotion dur="2.6s" repeatCount="indefinite"><mpath href="#ecgPath"/></animateMotion>
    </circle>

    <!-- Right Glowing LIVE Pill Badge -->
    <rect x="440" y="29" width="126" height="34" rx="17" fill="#170B12" stroke="{RED_3}" stroke-opacity="0.65" stroke-width="1.2"/>
    <circle cx="458" cy="46" r="4" fill="{RED_3}" class="bd"/>
    <text x="510" y="50" text-anchor="middle" class="pill">LIVE · 300+</text>
  </g>
</svg>'''


def build_footer_support_oss_btn() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="92" viewBox="0 0 584 92" role="img" aria-label="Support Open Source — Buy Me a Coffee">
  <defs>
    <linearGradient id="soGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{GRN_3}"/>
      <stop offset="55%" stop-color="{RED_3}"/>
      <stop offset="100%" stop-color="{CYN_3}"/>
    </linearGradient>
    <linearGradient id="soShim" x1="-50%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{GRN_3}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{GRN_3}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{GRN_3}" stop-opacity="0"/>
      <animate attributeName="x1" values="-50%;150%" dur="5.6s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;200%" dur="5.6s" repeatCount="indefinite"/>
    </linearGradient>
    <clipPath id="soClip"><rect width="584" height="92" rx="14"/></clipPath>
    <style>
      .t {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 16.5px; font-weight: 700; fill: #F8FAFC; }}
      .s {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; fill: #94A3B8; }}
      .pill {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; font-weight: 700; letter-spacing: 0.08em; fill: #07090D; }}
      @keyframes steam {{ 0% {{ transform: translateY(3px); opacity: 0; }} 50% {{ opacity: 0.95; }} 100% {{ transform: translateY(-6px); opacity: 0; }} }}
      @keyframes heartBeat {{ 0%, 100% {{ transform: scale(1); }} 50% {{ transform: scale(1.22); }} }}
      @keyframes orbit {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      @keyframes nudge {{ 0%, 100% {{ transform: translate(0, 0); }} 50% {{ transform: translate(3px, -2px); }} }}
      @keyframes enterUp {{ 0% {{ opacity: 0; transform: translateY(12px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .st1 {{ animation: steam 2.2s ease-in-out 0.0s infinite; }}
      .st2 {{ animation: steam 2.2s ease-in-out 0.7s infinite; }}
      .st3 {{ animation: steam 2.2s ease-in-out 1.4s infinite; }}
      .hb {{ transform-box: fill-box; transform-origin: center; animation: heartBeat 1.5s ease-in-out infinite; }}
      .orb {{ stroke-dasharray: 0.18 0.82; animation: orbit 6.6s linear infinite; }}
      .arr {{ animation: nudge 2.2s ease-in-out infinite; }}
      .boot {{ animation: enterUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.28s both; }}
    </style>
  </defs>
  <g class="boot">
    <g clip-path="url(#soClip)">
      <rect width="584" height="92" fill="{CARD}"/>
      <rect width="584" height="92" fill="url(#soShim)"/>
    </g>
    <rect x="0.75" y="0.75" width="582.5" height="90.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
    <rect pathLength="1" x="0.75" y="0.75" width="582.5" height="90.5" rx="13.5" fill="none" stroke="url(#soGrad)" stroke-width="1.9" stroke-opacity="0.88" class="orb"/>

    <!-- Left Animated Steaming Pixel-Coffee Cup -->
    <rect x="18" y="18" width="56" height="56" rx="12" fill="#0A1410" stroke="#183424" stroke-width="1.2"/>
    <path d="M 38 34 Q 36 29 39 25" fill="none" stroke="{CYN_3}" stroke-width="1.8" stroke-linecap="round" class="st1"/>
    <path d="M 45 33 Q 43 28 46 23" fill="none" stroke="{GRN_3}" stroke-width="1.8" stroke-linecap="round" class="st2"/>
    <path d="M 52 34 Q 50 29 53 25" fill="none" stroke="{RED_4}" stroke-width="1.8" stroke-linecap="round" class="st3"/>
    <path d="M 33 38 L 55 38 L 52 60 Q 51.5 63 48 63 L 40 63 Q 36.5 63 36 60 Z" fill="#132219" stroke="{GRN_3}" stroke-width="1.8" stroke-linejoin="round"/>
    <path d="M 55 42 C 62 42, 62 54, 53.5 54" fill="none" stroke="{GRN_3}" stroke-width="1.8" stroke-linecap="round"/>
    <rect x="41.5" y="47" width="5" height="5" rx="1" fill="{RED_3}" class="hb"/>

    <!-- Title & Subtitle -->
    <text x="90" y="39" class="t">Support Open Source</text>
    <text x="90" y="61" class="s">buymeacoffee.com/mohammedjabir · fuel UAE/OSS</text>

    <!-- Right Glowing Action Pill -->
    <rect x="424" y="29" width="140" height="34" rx="17" fill="{GRN_3}"/>
    <text x="486" y="50" text-anchor="middle" class="pill">BUY A COFFEE</text>
    <g class="arr"><text x="550" y="51" text-anchor="end" font-family="monospace" font-size="14" font-weight="900" fill="#07090D">↗</text></g>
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
        "proj-bitbond.svg": build_project_card(
            0, "BitBond IT LLC", "bitbondit.com · Abu Dhabi, UAE",
            "Live commercial web platform & interactive CCTV, cabling & rack",
            "Project Estimator wired to Google Sheets + instant SMTP lead alerts.",
            ["live-client", "abu-dhabi", "next.js", "cloudflare"], GRN_3, "LIVE CLIENT"
        ),
        "proj-tabby.svg": build_project_card(
            1, "tabby-mcp-server", "MohammedJabir18/tabby-mcp-server",
            "Open-source zero-dependency MCP server for UAE/GCC Tabby BNPL",
            "4-installment plans (AED, SAR, KWD, BHD, USD) with offline sandbox.",
            ["mcp", "uae-fintech", "typescript", "mit"], RED_3, "OPEN SOURCE"
        ),
        "proj-casestudies.svg": build_project_card(
            2, "engineering-case-studies", "MohammedJabir18/engineering-case-studies",
            "Code-free architecture showcase of 6 AI-assisted builds: CUBIX ERP",
            "(UAE PINT-AE), Greenara Field PWA, NexApply, BitBond, Lintel & BillZen.",
            ["uae-pint-ae", "architecture", "ai-native", "archify"], CYN_3, "6 SYSTEMS"
        ),
        "proj-billzen.svg": build_project_card(
            3, "BillZen", "MohammedJabir18/BillZen",
            "Offline-first company cashbook for India & 6 GCC markets (AED/SAR/",
            "KWD/BHD/OMR, EN/ML/AR RTL) with Cloudflare Edge sync.",
            ["gcc", "arabic-rtl", "cloudflare", "open-source"], GRN_3, "OPEN SOURCE"
        ),
        "proj-spendly.svg": build_project_card(
            4, "Spendly", "MohammedJabir18/Spendly-distribution",
            "Offline-first Android cashbook built via AI-assisted engineering",
            "supporting 6 GCC currencies (3-decimal safe) with signed APK releases.",
            ["android", "gcc-currencies", "rtl", "releases"], RED_3, "APK RELEASES"
        ),
        "proj-villasol.svg": build_project_card(
            5, "villa-sol-3d", "MohammedJabir18/villa-sol-3d",
            "Interactive WebGL2 + Blender MCP R&D lab experiment optimizing",
            "an architectural 3D villa scene (11 -> 60 FPS) on Cloudflare Pages.",
            ["blender-mcp", "webgl2", "r&d-lab", "60-fps"], CYN_3, "LIVE 3D DEMO"
        ),
        "cta-portfolio.svg": build_cta_button(0, "Portfolio", "mohammedjabir.me", RED_3),
        "cta-linkedin.svg": build_cta_button(1, "LinkedIn", "in/mohammed--jabir", CYN_3),
        "cta-x.svg": build_cta_button(2, "X / Twitter", "@mohammedjabir__", GRN_3),
        "cta-email.svg": build_cta_button(3, "Hire / Email", "jabirahmedz111@gmail.com", RED_3),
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
