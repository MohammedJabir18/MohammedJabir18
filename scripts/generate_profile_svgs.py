#!/usr/bin/env python3
"""
v4.0 — Zero-AI-Slop D3Motion Architectural SVG Suite for MohammedJabir18 GitHub Profile README.

Design Philosophy (Synthesized from D3Motion Pro, D3motion Updated & Reference Dashboards):
  - Neutral Matte Surfaces (Zero Blue Tint): #09090B canvas, #111114 cards, #18181B tiles, #222227 1px hairlines
  - Concentric Radii: outer rx=20 / inner rx=10-12 / icon tiles rx=9 / circular action cues
  - Crisp Typography: Inter / SF Pro display (-0.03em tracking) + tabular-nums on every metric
  - Semantic 40% Signal Red / 40% Matrix Green / 20% Electric Cyan ONLY on meaningful data —
    ZERO neon blur halos, ZERO racing perimeter comets, ZERO glass glare sweeps, ZERO competing strobe loops
  - Calm D3Motion Spring Settles: ONE physical cubic-bezier(.22, .8, .2, 1) entrance per panel; serene at rest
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

SPRING = "cubic-bezier(0.22, 0.8, 0.2, 1)"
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
    # Neutral warm-charcoal monochrome — zero blue tint!
    tinted = ImageOps.colorize(gray, black="#09090B", mid="#6E6E76", white="#F4F4F5")
    buf = io.BytesIO()
    tinted.save(buf, format="JPEG", quality=85, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def render_full_github_avatar_matrix(avatar_path: Path, grid_n: int = 48) -> str:
    """
    Renders Mohammed's EXACT live GitHub profile avatar in 100% full frame as a crisp
    48x48 matte pixel-tile mosaic (zero laser scanlines, zero cropped parts, clean dark matte grid).
    """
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
            x1, y1 = x0 + 7, y0 + 7
            draw.rounded_rectangle([x0, y0, x1, y1], radius=1.6, fill=(r, g, b))

    buf = io.BytesIO()
    canvas.save(buf, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


# ---------------------------------------------------------------------------
# 01. EDITORIAL PORTRAIT HERO (Calm Swiss-Dark Neutral Surface + Quiet Ticker)
# ---------------------------------------------------------------------------
def build_hero_editorial_portrait(portrait_path: Path) -> str:
    portrait_uri = load_portrait_bw_data_uri(portrait_path)
    ticker = (
        "SELF-HOSTED N8N   ·   AI AGENTS   ·   MCP SERVERS   ·   PYTHON OOP &amp; APIS   ·   "
        "HTML5 / CSS3   ·   COOLIFY VPS   ·   CLOUDFLARE EDGE   ·   BITBONDIT.COM (ABU DHABI)   ·   "
        "DUBAI / ABU DHABI UAE 2027   ·   "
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
    <clipPath id="heroClip"><rect width="1200" height="520" rx="20"/></clipPath>
    <clipPath id="tickClip"><rect x="0" y="468" width="1200" height="52"/></clipPath>
    <style>
      .mono {{ font-family: {MONO}; font-size: 11.5px; letter-spacing: 0.14em; }}
      .name {{ font-family: {SANS}; font-size: 86px; font-weight: 800; letter-spacing: -0.035em; fill: {TXT_PRI}; }}
      .role {{ font-family: {SANS}; font-size: 28px; font-weight: 500; letter-spacing: -0.015em; fill: #D4D4D8; }}
      .pill-t {{ font-family: {SANS}; font-size: 12.5px; font-weight: 500; fill: {TXT_PRI}; }}
      .tick {{ font-family: {MONO}; font-size: 12px; font-weight: 500; letter-spacing: 0.14em; fill: {TXT_SEC}; }}
      @keyframes settle {{ 0% {{ opacity: 0; transform: translateY(10px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      @keyframes softPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.42; }} }}
      @keyframes glide {{ 0% {{ transform: translateX(0px); }} 100% {{ transform: translateX(-1420px); }} }}
      .s1 {{ animation: settle 0.65s {SPRING} 0.05s both; }}
      .s2 {{ animation: settle 0.65s {SPRING} 0.14s both; }}
      .s3 {{ animation: settle 0.65s {SPRING} 0.24s both; }}
      .live-dot {{ animation: softPulse 3.2s ease-in-out infinite; }}
      .track {{ animation: glide 36s linear infinite; }}
    </style>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect width="1200" height="520" fill="#0F0F12"/>
    <image href="{portrait_uri}" x="560" y="0" width="640" height="476" preserveAspectRatio="xMidYMin slice"/>
    <rect width="1200" height="476" fill="url(#fadeL)"/>
    <rect width="1200" height="476" fill="url(#fadeB)"/>

    <!-- Quiet Top Metadata Bar -->
    <text x="48" y="42" class="mono" fill="{TXT_SEC}">@MOHAMMEDJABIR18</text>
    <text x="530" y="42" class="mono" fill="{TXT_MUT}">PORTFOLIO · 2027</text>
    <text x="1152" y="42" text-anchor="end" class="mono" fill="{TXT_SEC}">KERALA, INDIA → DUBAI / ABU DHABI</text>
    <line x1="48" y1="62" x2="1152" y2="62" stroke="{BORDER_SUB}" stroke-width="1"/>

    <!-- Restrained Availability Pill (Single Calm Live Dot) -->
    <g class="s1">
      <rect x="48" y="96" width="326" height="32" rx="16" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="68" cy="112" r="4" fill="{GRN_MD}" class="live-dot"/>
      <text x="82" y="116" class="pill-t">Available Immediately · Remote &amp; UAE</text>
    </g>

    <!-- Editorial Display Name (Tight Tracking, High Contrast) -->
    <g class="s2">
      <text x="44" y="220" class="name">Mohammed</text>
      <text x="44" y="304" class="name">Jabir</text>
      <circle cx="268" cy="296" r="7" fill="{RED_MD}"/>
    </g>

    <!-- Clean Role & Semantic Metric Strip -->
    <g class="s3">
      <text x="48" y="356" class="role">AI-Native Builder &amp; Workflow Automation Specialist</text>
      <rect x="48" y="384" width="160" height="34" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="64" cy="401" r="3.5" fill="{GRN_MD}"/>
      <text x="76" y="405" class="pill-t">mohammedjabir.me</text>

      <rect x="220" y="384" width="152" height="34" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="236" cy="401" r="3.5" fill="{RED_MD}"/>
      <text x="248" y="405" class="pill-t">bitbondit.com</text>

      <rect x="384" y="384" width="174" height="34" rx="10" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="400" cy="401" r="3.5" fill="{CYN_MD}"/>
      <text x="412" y="405" class="pill-t">n8n · MCP · Coolify</text>
    </g>

    <!-- Quiet Architectural Bottom Ticker Bar (Neutral Matte Surface — Zero Neon Strip) -->
    <rect x="0" y="468" width="1200" height="52" fill="{BG_CARD}"/>
    <line x1="0" y1="468" x2="1200" y2="468" stroke="{BORDER}" stroke-width="1"/>
    <!-- Subtle 40/40/20 hairline signature on bottom edge only (2px) -->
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
# 02. FULL GITHUB AVATAR BENTO IDENTITY (Zero Scanlines / Concentric Radii)
# ---------------------------------------------------------------------------
def build_pixel_identity_hero(avatar_path: Path, m: dict) -> str:
    avatar_uri = render_full_github_avatar_matrix(avatar_path, grid_n=48)

    # Crisp static pixel-tile wordmark: MOHAMMED (Green) + JABIR (Signal Red) — zero bouncing!
    wm_rects = []
    wx, wy = 282.0, 62.0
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

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="264" viewBox="0 0 1200 264" role="img" aria-label="Mohammed Jabir — Full GitHub Avatar Pixel Identity Bento">
  <defs>
    <clipPath id="avClip"><rect x="22" y="22" width="220" height="220" rx="12"/></clipPath>
    <style>
      .mono {{ font-family: {MONO}; font-size: 11.5px; }}
      .sub {{ font-family: {SANS}; font-size: 17px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .meta {{ font-family: {SANS}; font-size: 13px; fill: {TXT_SEC}; }}
      .kpi-v {{ font-family: {SANS}; font-size: 20px; font-weight: 700; font-variant-numeric: tabular-nums; fill: {TXT_PRI}; }}
      .kpi-l {{ font-family: {SANS}; font-size: 11.5px; fill: {TXT_MUT}; }}
      @keyframes settle {{ 0% {{ opacity: 0; transform: translateY(10px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .b1 {{ animation: settle 0.6s {SPRING} 0.06s both; }}
      .b2 {{ animation: settle 0.6s {SPRING} 0.16s both; }}
    </style>
  </defs>

  <rect width="1200" height="264" rx="20" fill="{BG_CARD}"/>
  <rect x="0.5" y="0.5" width="1199" height="263" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

  <!-- Left: Full GitHub Profile Avatar in Crisp 48x48 Pixel Mosaic (Concentric rx=12, Zero Laser Clutter) -->
  <g class="b1">
    <rect x="21" y="21" width="222" height="222" rx="13" fill="{BG_APP}" stroke="{BORDER}" stroke-width="1"/>
    <g clip-path="url(#avClip)">
      <image href="{avatar_uri}" x="22" y="22" width="220" height="220" image-rendering="pixelated"/>
    </g>
  </g>

  <!-- Right: Clean Header, Crisp Pixel Wordmark & 3 Concentric Bento KPI Tiles -->
  <g class="b2">
    <text x="282" y="42" class="mono" fill="{CYN_MD}">~/mohammedjabir18</text>
    <text x="424" y="42" class="mono" fill="{TXT_MUT}">·  48×48 full avatar matrix</text>

    {''.join(wm_rects)}

    <text x="282" y="144" class="sub">AI-Native Builder &amp; Workflow Automation Specialist</text>
    <text x="282" y="166" class="meta">Self-Hosted n8n · AI Agents · MCP · Python &amp; HTML/CSS · Coolify VPS &amp; Cloudflare</text>

    <!-- 3 Aman-Singh Inspired Concentric Metric Sub-Tiles (rx=10 inside rx=20 card) -->
    <rect x="282" y="186" width="278" height="56" rx="10" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>
    <rect x="296" y="200" width="28" height="28" rx="8" fill="{GRN_MD}" fill-opacity="0.14"/>
    <circle cx="310" cy="214" r="4.5" fill="{GRN_MD}"/>
    <text x="336" y="213" class="kpi-v">{m["total_year"]}</text>
    <text x="386" y="213" class="kpi-l">contributions · 12m</text>
    <text x="336" y="230" class="kpi-l">Live GitHub GraphQL</text>

    <rect x="576" y="186" width="278" height="56" rx="10" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>
    <rect x="590" y="200" width="28" height="28" rx="8" fill="{RED_MD}" fill-opacity="0.14"/>
    <circle cx="604" cy="214" r="4.5" fill="{RED_MD}"/>
    <text x="630" y="213" class="kpi-v">{m["repos"]}</text>
    <text x="664" y="213" class="kpi-l">public repositories</text>
    <text x="630" y="230" class="kpi-l">6 pinned crown jewels</text>

    <rect x="870" y="186" width="306" height="56" rx="10" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>
    <rect x="884" y="200" width="28" height="28" rx="8" fill="{CYN_MD}" fill-opacity="0.14"/>
    <circle cx="898" cy="214" r="4.5" fill="{CYN_MD}"/>
    <text x="924" y="213" class="kpi-v">{m["longest_streak"]}d</text>
    <text x="970" y="213" class="kpi-l">longest streak</text>
    <text x="924" y="230" class="kpi-l">Peak {m["best_count"]}/day ({m["best_label"]})</text>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 03. CLEAN `about · git log --graph` (Calm Linear Timeline — Zero Fireballs)
# ---------------------------------------------------------------------------
def build_about_gitlog(m: dict) -> str:
    commits = [
        ("a1e086d", "HEAD → main", "AI-Native Builder & Workflow Automation Specialist · n8n, AI Agents, MCP", "now", GRN_MD, True),
        ("9bd2c18", "uae-client", "Shipped commercial web platform & Project Estimator for BitBond IT (bitbondit.com)", "Abu Dhabi", RED_MD, False),
        ("6d219dc", "coolify-vps", "Deployed self-hosted n8n + PostgreSQL + Instance-Level MCP behind Cloudflare SSL", "live", CYN_MD, False),
        ("5ce00f7", "open-source", "Published tabby-mcp-server (MIT) for UAE/GCC BNPL 4-installment AI workflows", "MIT", GRN_MD, False),
        ("1b5991b", "telemetry", f'{m["total_year"]} contributions · {m["longest_streak"]}-day streak · peak {m["best_count"]}/day ({m["best_label"]})', "12 months", RED_MD, False),
        ("83e0be1", "init", "Python OOP & HTML/CSS foundations · Available immediately (Remote / UAE)", "UAE 2027", CYN_MD, False),
    ]
    rows = []
    for i, (sha, tag, msg, when, col, active) in enumerate(commits):
        y = 104 + i * 32
        delay = 0.10 + i * 0.07
        bg = f'<rect x="66" y="{y - 18}" width="1104" height="28" rx="8" fill="{BG_TILE}" stroke="{BORDER_SUB}" stroke-width="1"/>' if active else ""
        rows.append(
            f'<g class="row" style="animation-delay:{delay:.2f}s">'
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
    <style>
      .title {{ font-family: {SANS}; font-size: 15px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .mono {{ font-family: {MONO}; font-size: 12px; font-variant-numeric: tabular-nums; }}
      .tag {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; }}
      .msg {{ font-family: {SANS}; font-size: 13px; fill: #E4E4E7; }}
      @keyframes rowIn {{ 0% {{ opacity: 0; transform: translateY(6px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      @keyframes railDraw {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      .row {{ animation: rowIn 0.55s {SPRING} both; }}
      .rail {{ stroke-dasharray: 1; stroke-dashoffset: 1; animation: railDraw 0.75s {SPRING} 0.08s forwards; }}
    </style>
  </defs>

  <rect width="1200" height="298" rx="20" fill="{BG_CARD}"/>
  <rect x="0.5" y="0.5" width="1199" height="297" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

  <!-- Minimal Header -->
  <text x="34" y="38" class="title">About</text>
  <text x="88" y="38" class="mono" fill="{TXT_MUT}">git log --graph --oneline</text>
  <text x="1156" y="38" text-anchor="end" class="mono" fill="{TXT_MUT}">6 milestones</text>
  <line x1="34" y1="56" x2="1166" y2="56" stroke="{BORDER_SUB}" stroke-width="1"/>

  <!-- Quiet Neutral Hairline Branch Rail -->
  <path pathLength="1" d="M 46 98 L 46 264" stroke="#2E2E35" stroke-width="1.6" fill="none" class="rail"/>
  {''.join(rows)}
</svg>'''


# ---------------------------------------------------------------------------
# 04. POWERS · TECH STACK (Yash Learnly / Aman Singh Dark-Mode Precision)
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
    bar_max_w = 684.0
    rows_svg = []
    for i, (name, sub, pct, col, code) in enumerate(powers):
        ry = 104 + i * 50
        fill_w = bar_max_w * (pct / 100.0)
        delay = 0.08 + i * 0.07

        # Clean Lucide-style 1.8px stroke icons inside soft 12%-tinted concentric square (rx=9)
        ix, iy = 36, ry - 17
        if code == "N8N":
            ico = (
                f'<circle cx="{ix + 10}" cy="{iy + 17}" r="2.8" fill="none" stroke="{col}" stroke-width="1.8"/>'
                f'<circle cx="{ix + 24}" cy="{iy + 11}" r="2.8" fill="none" stroke="{col}" stroke-width="1.8"/>'
                f'<circle cx="{ix + 24}" cy="{iy + 23}" r="2.8" fill="none" stroke="{col}" stroke-width="1.8"/>'
                f'<path d="M {ix + 13} {iy + 17} C {ix + 17} {iy + 17}, {ix + 17} {iy + 11}, {ix + 21} {iy + 11} '
                f'M {ix + 13} {iy + 17} C {ix + 17} {iy + 17}, {ix + 17} {iy + 23}, {ix + 21} {iy + 23}" '
                f'fill="none" stroke="{col}" stroke-width="1.7" stroke-linecap="round"/>'
            )
        elif code == "MCP":
            ico = (
                f'<circle cx="{ix + 17}" cy="{iy + 17}" r="4.5" fill="none" stroke="{col}" stroke-width="1.8"/>'
                f'<path d="M {ix + 8} {iy + 17} L {ix + 12} {iy + 17} M {ix + 22} {iy + 17} L {ix + 26} {iy + 17} '
                f'M {ix + 17} {iy + 8} L {ix + 17} {iy + 12} M {ix + 17} {iy + 22} L {ix + 17} {iy + 26}" '
                f'stroke="{col}" stroke-width="1.8" stroke-linecap="round"/>'
            )
        elif code == "OPS":
            ico = (
                f'<rect x="{ix + 9}" y="{iy + 10}" width="16" height="5.5" rx="2" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<rect x="{ix + 9}" y="{iy + 18.5}" width="16" height="5.5" rx="2" fill="none" stroke="{col}" stroke-width="1.7"/>'
                f'<circle cx="{ix + 12.5}" cy="{iy + 12.8}" r="1" fill="{col}"/>'
                f'<circle cx="{ix + 12.5}" cy="{iy + 21.2}" r="1" fill="{col}"/>'
            )
        elif code == "WEB":
            ico = (
                f'<path d="M {ix + 13} {iy + 12} L {ix + 8.5} {iy + 17} L {ix + 13} {iy + 22} '
                f'M {ix + 21} {iy + 12} L {ix + 25.5} {iy + 17} L {ix + 21} {iy + 22} '
                f'M {ix + 18.5} {iy + 11} L {ix + 15.5} {iy + 23}" '
                f'fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        else:
            ico = (
                f'<text x="{ix + 17}" y="{iy + 21.5}" text-anchor="middle" font-family="{MONO}" '
                f'font-size="12" font-weight="700" fill="{col}">{code}</text>'
            )

        rows_svg.append(
            f'<g class="prow" style="animation-delay:{delay:.2f}s">'
            f'  <rect x="{ix}" y="{iy}" width="34" height="34" rx="9" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-opacity="0.24" stroke-width="1"/>'
            f'  {ico}'
            f'  <text x="84" y="{ry - 1}" class="skill">{escape(name)}</text>'
            f'  <text x="84" y="{ry + 14}" class="sub">{escape(sub)}</text>'
            f'  <rect x="{bar_x}" y="{ry - 5}" width="{bar_max_w:.0f}" height="10" rx="5" fill="{BG_TRACK}"/>'
            f'  <g class="pbar" style="transform-origin:{bar_x}px {ry}px;animation-delay:{delay + 0.08:.2f}s">'
            f'    <rect x="{bar_x}" y="{ry - 5}" width="{fill_w:.1f}" height="10" rx="5" fill="{col}"/>'
            f'  </g>'
            f'  <text x="1156" y="{ry + 4}" text-anchor="end" class="pct">{pct}%</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="408" viewBox="0 0 1200 408" role="img" aria-label="Powers — Mohammed Jabir Core Tech Stack">
  <defs>
    <style>
      .eyebrow {{ font-family: {MONO}; font-size: 11.5px; font-weight: 600; letter-spacing: 0.16em; fill: {TXT_SEC}; }}
      .meta {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_MUT}; }}
      .skill {{ font-family: {SANS}; font-size: 14.5px; font-weight: 600; fill: {TXT_PRI}; }}
      .sub {{ font-family: {SANS}; font-size: 11.5px; fill: {TXT_MUT}; }}
      .pct {{ font-family: {SANS}; font-size: 14px; font-weight: 600; font-variant-numeric: tabular-nums; fill: #E4E4E7; }}
      @keyframes rowIn {{ 0% {{ opacity: 0; transform: translateY(8px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      @keyframes barSettle {{ 0% {{ transform: scaleX(0); }} 100% {{ transform: scaleX(1); }} }}
      .prow {{ animation: rowIn 0.55s {SPRING} both; }}
      .pbar {{ animation: barSettle 0.72s {SPRING} both; }}
    </style>
  </defs>

  <!-- Calm Matte Card with Clean Hairline Border (Zero Neon Rainbow Frame) -->
  <rect width="1200" height="408" rx="20" fill="{BG_CARD}"/>
  <rect x="0.5" y="0.5" width="1199" height="407" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

  <text x="36" y="42" class="eyebrow">POWERS · TECH STACK</text>
  <text x="1156" y="42" text-anchor="end" class="meta">Production &amp; automation capability</text>
  <line x1="36" y1="62" x2="1164" y2="62" stroke="{BORDER_SUB}" stroke-width="1"/>

  {''.join(rows_svg)}
</svg>'''


# ---------------------------------------------------------------------------
# 05. STATS PILL BARS (Aman Singh Sleep-Chart Style) + CLEAN 10x10 WAFFLE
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
    base_y, max_h = 248.0, 144.0
    for bi, (label, val, frac, col) in enumerate(bars):
        bx = 64 + bi * 102
        bh = max_h * frac
        by = base_y - bh
        delay = 0.10 + bi * 0.08
        bar_svg.append(
            f'<rect x="{bx}" y="{base_y - max_h:.0f}" width="36" height="{max_h:.0f}" rx="10" fill="{BG_TILE}"/>'
            f'<g class="bar-rise" style="transform-origin:{bx + 18}px {base_y}px;animation-delay:{delay:.2f}s">'
            f'  <rect x="{bx}" y="{by:.1f}" width="36" height="{bh:.1f}" rx="10" fill="{col}"/>'
            f'</g>'
            f'<text x="{bx + 18}" y="{by - 10:.1f}" text-anchor="middle" class="val">{val}</text>'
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
        waffle_rects.append(
            f'<rect x="{wx0 + c * 18}" y="{wy0 + r * 18}" width="13.5" height="13.5" rx="3" fill="{col}"/>'
        )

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
    <style>
      .title {{ font-family: {SANS}; font-size: 15px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .meta {{ font-family: {SANS}; font-size: 12px; fill: {TXT_MUT}; }}
      .val {{ font-family: {SANS}; font-size: 14px; font-weight: 700; font-variant-numeric: tabular-nums; fill: {TXT_PRI}; }}
      .lbl {{ font-family: {SANS}; font-size: 11.5px; fill: {TXT_SEC}; }}
      .leg {{ font-family: {SANS}; font-size: 13px; fill: #E4E4E7; }}
      .pct {{ font-family: {SANS}; font-size: 12.5px; font-weight: 600; font-variant-numeric: tabular-nums; fill: {TXT_SEC}; }}
      @keyframes settle {{ 0% {{ opacity: 0; transform: translateY(10px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      @keyframes barUp {{ 0% {{ transform: scaleY(0); }} 100% {{ transform: scaleY(1); }} }}
      .cardL {{ animation: settle 0.6s {SPRING} 0.05s both; }}
      .cardR {{ animation: settle 0.6s {SPRING} 0.14s both; }}
      .bar-rise {{ animation: barUp 0.7s {SPRING} both; }}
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
# 06. ACTIVITY 90-DAY CURVE (Aman Singh / Yash Clean Chart — Zero Radar Fog)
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

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="370" viewBox="0 0 1200 370" role="img" aria-label="Mohammed Jabir — 90-Day Contribution Activity">
  <defs>
    <linearGradient id="cleanArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CYN_MD}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{CYN_MD}" stop-opacity="0"/>
    </linearGradient>
    <style>
      .eyebrow {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0.14em; fill: {TXT_MUT}; }}
      .kpi {{ font-family: {SANS}; font-size: 32px; font-weight: 700; letter-spacing: -0.025em; font-variant-numeric: tabular-nums; fill: {TXT_PRI}; }}
      .sub {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_MUT}; }}
      .axis {{ font-family: {MONO}; font-size: 11px; font-variant-numeric: tabular-nums; fill: {TXT_MUT}; }}
      .pill {{ font-family: {SANS}; font-size: 12px; font-weight: 600; font-variant-numeric: tabular-nums; fill: {TXT_PRI}; }}
      @keyframes curveDraw {{ 0% {{ stroke-dashoffset: 1; }} 100% {{ stroke-dashoffset: 0; }} }}
      @keyframes areaIn {{ 0% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
      @keyframes tipIn {{ 0% {{ opacity: 0; transform: translateY(5px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .curve {{ stroke-dasharray: 1; stroke-dashoffset: 1; animation: curveDraw 1.05s {SPRING} 0.10s forwards; }}
      .area {{ opacity: 0; animation: areaIn 0.8s ease 0.45s forwards; }}
      .tip {{ animation: tipIn 0.45s {SPRING} 0.72s both; }}
    </style>
  </defs>

  <rect width="1200" height="370" rx="20" fill="{BG_CARD}"/>
  <rect x="0.5" y="0.5" width="1199" height="369" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

  <text x="38" y="38" class="eyebrow">CONTRIBUTION ACTIVITY · LAST 90 DAYS</text>
  <rect x="1032" y="21" width="128" height="26" rx="13" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
  <text x="1096" y="38" text-anchor="middle" class="axis" style="fill:{TXT_SEC}">{m["total_year"]} / year</text>

  <!-- 4 Calm Tabular KPIs -->
  <text x="38" y="88" class="kpi" style="fill:{CYN_MD}">{m["last90_total"]}</text>
  <text x="38" y="109" class="sub">contributions · 90d</text>

  <text x="328" y="88" class="kpi">{m["last90_active"]}</text>
  <text x="328" y="109" class="sub">active days</text>

  <text x="604" y="88" class="kpi" style="fill:{RED_HI}">{m["best_count"]}</text>
  <text x="604" y="109" class="sub">best day · {m["best_label"]}</text>

  <text x="876" y="88" class="kpi" style="fill:{GRN_MD}">{m["longest_streak"]}d</text>
  <text x="876" y="109" class="sub">longest streak ({m["longest_range"]})</text>

  {''.join(glines)}

  <!-- Subtle Hairline Peak Reference Drop-Line (Yash Learnly Chart Style) -->
  <line x1="{peak[0]:.1f}" y1="{peak[1]:.1f}" x2="{peak[0]:.1f}" y2="{y1:.1f}" stroke="{CYN_MD}" stroke-opacity="0.35" stroke-width="1.2" stroke-dasharray="3 4"/>

  <!-- Clean Soft Area + Single Crisp Curve Draw-In (Zero Neon Blur / Zero Radar Wall) -->
  <path d="{area_d}" fill="url(#cleanArea)" class="area"/>
  <path pathLength="1" d="{line_d}" fill="none" stroke="{CYN_MD}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" class="curve"/>

  <!-- Crisp Peak Node & Dark Tooltip Pill -->
  <g class="tip">
    <circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="5.5" fill="{BG_CARD}" stroke="{CYN_MD}" stroke-width="2.4"/>
    <rect x="{pill_x:.1f}" y="{pill_y:.1f}" width="178" height="30" rx="9" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
    <circle cx="{pill_x + 16:.1f}" cy="{pill_y + 15:.1f}" r="3.5" fill="{CYN_MD}"/>
    <text x="{pill_x + 30:.1f}" y="{pill_y + 19.5:.1f}" class="pill">Peak · {m["best_label"]} · {m["best_count"]}</text>
  </g>

  {''.join(m_ticks)}
</svg>'''


# ---------------------------------------------------------------------------
# 07. 3D ISOMETRIC CONTRIBUTION CITY (Architectural Maquette — Zero Drones)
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
                rise_d = min(0.95, wi * 0.015 + di * 0.02)
                towers.append((
                    wi + di,
                    f'<g class="tower-rise" style="animation-delay:{rise_d:.2f}s">'
                    f'<polygon points="{left_pts}" fill="{left_c}"/>'
                    f'<polygon points="{right_pts}" fill="{right_c}"/>'
                    f'<polygon points="{top_pts}" fill="{top_c}"/>'
                    f'<title>{d["date"]}: {cnt} contributions</title></g>'
                ))

    towers.sort(key=lambda item: item[0])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="476" viewBox="0 0 1200 476" role="img" aria-label="The City I Built This Year — 3D Isometric Contribution Maquette">
  <defs>
    <style>
      .eyebrow {{ font-family: {MONO}; font-size: 11px; letter-spacing: 0.14em; fill: {TXT_MUT}; }}
      .big {{ font-family: {SANS}; font-size: 50px; font-weight: 800; letter-spacing: -0.03em; font-variant-numeric: tabular-nums; fill: {TXT_PRI}; }}
      .sub {{ font-family: {SANS}; font-size: 13.5px; fill: {TXT_SEC}; }}
      .stat {{ font-family: {SANS}; font-size: 13px; font-variant-numeric: tabular-nums; fill: #E4E4E7; }}
      @keyframes towerRise {{ 0% {{ opacity: 0; transform: translateY(14px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .tower-rise {{ animation: towerRise 0.65s {SPRING} both; }}
    </style>
  </defs>

  <rect width="1200" height="476" rx="20" fill="{BG_CARD}"/>
  <rect x="0.5" y="0.5" width="1199" height="475" rx="19.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

  <text x="44" y="48" class="eyebrow">CONTRIBUTION CITY · 365-DAY ISOMETRIC MODEL</text>
  <text x="44" y="108" class="big">{m["total_year"]}</text>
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
</svg>'''


# ---------------------------------------------------------------------------
# 08. SPACE SHOOTER ARCADE (Clean Teenage Engineering Hardware Restraint)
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
      @keyframes shipMove {{ {ship_kf} }}
      .ship {{ animation: shipMove 16s {SPRING} infinite; }}
      {''.join(laser_css)}
      {''.join(hit_css)}
      {''.join(score_css)}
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
</svg>'''


# ---------------------------------------------------------------------------
# 09. 6 CLICKABLE PROJECT CARDS (Aman Singh Dark-Mode Precision — Zero Orbit Comets!)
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

    # Clean Lucide-style 1.7px stroke icon inside concentric 36x36 tinted square (rx=10)
    icons = {
        "globe": f'<circle cx="42" cy="40" r="8" fill="none" stroke="{accent}" stroke-width="1.7"/><ellipse cx="42" cy="40" rx="3.8" ry="8" fill="none" stroke="{accent}" stroke-width="1.5"/><line x1="34" y1="40" x2="50" y2="40" stroke="{accent}" stroke-width="1.5"/>',
        "plug": f'<path d="M 38 35 L 38 39 M 46 35 L 46 39 M 36 39 L 48 39 L 48 42 A 6 6 0 0 1 36 42 Z M 42 48 L 42 45" fill="none" stroke="{accent}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
        "layers": f'<polygon points="42,32 50,36.5 42,41 34,36.5" fill="none" stroke="{accent}" stroke-width="1.7" stroke-linejoin="round"/><polyline points="34,40.5 42,45 50,40.5" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="34,44.5 42,49 50,44.5" fill="none" stroke="{accent}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
        "wallet": f'<rect x="34" y="34" width="16" height="12" rx="2.5" fill="none" stroke="{accent}" stroke-width="1.7"/><path d="M 45 40 L 50 40" stroke="{accent}" stroke-width="1.8" stroke-linecap="round"/>',
        "phone": f'<rect x="37" y="32" width="10" height="16" rx="2.2" fill="none" stroke="{accent}" stroke-width="1.7"/><circle cx="42" cy="45" r="1" fill="{accent}"/>',
        "cube": f'<polygon points="42,32 50,36.5 50,44.5 42,49 34,44.5 34,36.5" fill="none" stroke="{accent}" stroke-width="1.7" stroke-linejoin="round"/><path d="M 34 36.5 L 42 41 L 50 36.5 M 42 41 L 42 49" fill="none" stroke="{accent}" stroke-width="1.5"/>',
    }

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="186" viewBox="0 0 584 186" role="img" aria-label="{escape(title)}">
  <defs>
    <style>
      .title {{ font-family: {SANS}; font-size: 16.5px; font-weight: 600; letter-spacing: -0.015em; fill: {TXT_PRI}; }}
      .sub {{ font-family: {MONO}; font-size: 11px; fill: {TXT_MUT}; }}
      .desc {{ font-family: {SANS}; font-size: 13px; fill: {TXT_SEC}; }}
      .tag {{ font-family: {MONO}; font-size: 10.5px; fill: {TXT_SEC}; }}
      .pill {{ font-family: {MONO}; font-size: 10px; font-weight: 600; letter-spacing: 0.06em; fill: {accent}; }}
      @keyframes cardIn {{ 0% {{ opacity: 0; transform: translateY(10px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .cin {{ animation: cardIn 0.58s {SPRING} {idx * 0.07:.2f}s both; }}
    </style>
  </defs>

  <g class="cin">
    <rect width="584" height="186" rx="18" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="583" height="185" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

    <!-- Concentric Tinted Icon Tile (rx=10) -->
    <rect x="24" y="22" width="36" height="36" rx="10" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.22" stroke-width="1"/>
    {icons[icon_kind]}

    <text x="74" y="38" class="title">{escape(title)}</text>
    <text x="74" y="55" class="sub">{escape(subtitle)}</text>

    <!-- Restrained Semantic Pill -->
    <rect x="466" y="24" width="94" height="24" rx="12" fill="{accent}" fill-opacity="0.12"/>
    <text x="513" y="39.5" text-anchor="middle" class="pill">{escape(badge)}</text>

    <!-- Clean 2-Line Description -->
    <text x="24" y="92" class="desc">{escape(desc1)}</text>
    <text x="24" y="112" class="desc">{escape(desc2)}</text>

    {''.join(tag_svg)}

    <!-- Aman-Singh Style Circular Action Affordance -->
    <circle cx="546" cy="150" r="14" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
    <text x="546" y="154.5" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{TXT_PRI}">↗</text>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 10. 4 CLEAN CLICKABLE CONNECT TILES (Zero Bouncing / Zero Orbit Comets)
# ---------------------------------------------------------------------------
def build_cta_button(idx: int, label: str, handle: str, accent: str, kind: str) -> str:
    ico_map = {
        "web": f'<circle cx="36" cy="36" r="7.5" fill="none" stroke="{accent}" stroke-width="1.7"/><ellipse cx="36" cy="36" rx="3.4" ry="7.5" fill="none" stroke="{accent}" stroke-width="1.4"/><line x1="28.5" y1="36" x2="43.5" y2="36" stroke="{accent}" stroke-width="1.4"/>',
        "in": f'<text x="36" y="41" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="800" fill="{accent}">in</text>',
        "x": f'<path d="M 30 30 L 42 42 M 42 30 L 30 42" stroke="{accent}" stroke-width="2" stroke-linecap="round"/>',
        "mail": f'<rect x="28" y="30" width="16" height="12" rx="2.2" fill="none" stroke="{accent}" stroke-width="1.7"/><polyline points="29,31.5 36,37 43,31.5" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
    }
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="284" height="72" viewBox="0 0 284 72" role="img" aria-label="{escape(label)}">
  <defs>
    <style>
      .lbl {{ font-family: {SANS}; font-size: 14.5px; font-weight: 600; fill: {TXT_PRI}; }}
      .sub {{ font-family: {MONO}; font-size: 11px; fill: {TXT_MUT}; }}
      @keyframes btnIn {{ 0% {{ opacity: 0; transform: translateY(8px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .bin {{ animation: btnIn 0.52s {SPRING} {idx * 0.06:.2f}s both; }}
    </style>
  </defs>
  <g class="bin">
    <rect width="284" height="72" rx="16" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="283" height="71" rx="15.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
    <rect x="18" y="18" width="36" height="36" rx="10" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.22" stroke-width="1"/>
    {ico_map[kind]}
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
      @keyframes fillBar {{ 0% {{ transform: scaleX(0); }} 100% {{ transform: scaleX(1); }} }}
      .bar {{ transform-origin: 34px 68px; animation: fillBar 0.85s {SPRING} 0.12s both; }}
    </style>
  </defs>
  <rect width="1200" height="122" rx="18" fill="{BG_CARD}"/>
  <rect x="0.5" y="0.5" width="1199" height="121" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

  <text x="34" y="36" class="mono" fill="{CYN_MD}">$</text>
  <text x="50" y="36" class="mono" fill="{TXT_PRI}" font-weight="600">git push origin main</text>
  <text x="234" y="36" class="xs">Writing objects: 100% ({m["total_year"]}/{m["total_year"]}), done.</text>
  <text x="1164" y="36" text-anchor="end" class="mono" fill="{GRN_MD}">Everything up-to-date</text>

  <!-- Clean 40% Red / 40% Green / 20% Cyan Single-Settle Progress Bar -->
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
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="90" viewBox="0 0 584 90" role="img" aria-label="Profile Telemetry — MohammedJabir18">
  <defs>
    <style>
      .t {{ font-family: {SANS}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .s {{ font-family: {SANS}; font-size: 12.5px; font-variant-numeric: tabular-nums; fill: {TXT_MUT}; }}
      .pill {{ font-family: {MONO}; font-size: 11px; font-weight: 600; font-variant-numeric: tabular-nums; fill: {RED_HI}; }}
      @keyframes enterUp {{ 0% {{ opacity: 0; transform: translateY(8px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      @keyframes softDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.38; }} }}
      .boot {{ animation: enterUp 0.58s {SPRING} 0.08s both; }}
      .dot {{ animation: softDot 3.0s ease-in-out infinite; }}
    </style>
  </defs>
  <g class="boot">
    <rect width="584" height="90" rx="18" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="583" height="89" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

    <!-- Concentric Tinted Telemetry Eye Icon (rx=11) -->
    <rect x="20" y="21" width="48" height="48" rx="12" fill="{CYN_MD}" fill-opacity="0.12" stroke="{CYN_MD}" stroke-opacity="0.22" stroke-width="1"/>
    <path d="M 31 45 Q 44 33 57 45 Q 44 57 31 45 Z" fill="none" stroke="{CYN_MD}" stroke-width="1.8" stroke-linejoin="round"/>
    <circle cx="44" cy="45" r="4" fill="{CYN_MD}"/>

    <text x="84" y="41" class="t">Profile Views &amp; Telemetry</text>
    <text x="84" y="61" class="s">{m["total_year"]} contributions · {m["repos"]} repos · {m["longest_streak"]}d streak</text>

    <!-- Calm Minimal Sparkline -->
    <polyline points="354,50 368,48 378,36 388,52 398,32 410,46 422,42" fill="none" stroke="{CYN_MD}" stroke-opacity="0.7" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>

    <!-- Clean Matte Status Pill -->
    <rect x="440" y="28" width="124" height="34" rx="17" fill="{BG_TILE}" stroke="{BORDER}" stroke-width="1"/>
    <circle cx="458" cy="45" r="3.8" fill="{RED_MD}" class="dot"/>
    <text x="510" y="49" text-anchor="middle" class="pill">LIVE · 300+</text>
  </g>
</svg>'''


def build_footer_support_oss_btn() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="90" viewBox="0 0 584 90" role="img" aria-label="Support Open Source — Buy Me a Coffee">
  <defs>
    <style>
      .t {{ font-family: {SANS}; font-size: 15.5px; font-weight: 600; letter-spacing: -0.01em; fill: {TXT_PRI}; }}
      .s {{ font-family: {SANS}; font-size: 12.5px; fill: {TXT_MUT}; }}
      .cta {{ font-family: {SANS}; font-size: 12.5px; font-weight: 700; fill: #09090B; }}
      @keyframes enterUp {{ 0% {{ opacity: 0; transform: translateY(8px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
      .boot {{ animation: enterUp 0.58s {SPRING} 0.16s both; }}
    </style>
  </defs>
  <g class="boot">
    <rect width="584" height="90" rx="18" fill="{BG_CARD}"/>
    <rect x="0.5" y="0.5" width="583" height="89" rx="17.5" fill="none" stroke="{BORDER}" stroke-width="1"/>

    <!-- Concentric Tinted Coffee Cup Icon (Clean Lucide Strokes — Zero Flashing) -->
    <rect x="20" y="21" width="48" height="48" rx="12" fill="{GRN_MD}" fill-opacity="0.12" stroke="{GRN_MD}" stroke-opacity="0.22" stroke-width="1"/>
    <path d="M 38 35 Q 37 32 39 30 M 44 34 Q 43 31 45 29 M 50 35 Q 49 32 51 30" fill="none" stroke="{GRN_HI}" stroke-width="1.5" stroke-linecap="round" opacity="0.7"/>
    <path d="M 34 39 L 52 39 L 50 56 Q 49.5 59 46.5 59 L 39.5 59 Q 36.5 59 36 56 Z" fill="none" stroke="{GRN_MD}" stroke-width="1.8" stroke-linejoin="round"/>
    <path d="M 52 42 C 57.5 42, 57.5 52, 50.8 52" fill="none" stroke="{GRN_MD}" stroke-width="1.8" stroke-linecap="round"/>

    <text x="84" y="41" class="t">Support Open Source</text>
    <text x="84" y="61" class="s">buymeacoffee.com/mohammedjabir · fuel UAE/OSS</text>

    <!-- Tactile Primary Action Pill (Aman Singh Dark-Mode Button Contrast) -->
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
        "proj-bitbond.svg": build_project_card(
            0, "BitBond IT LLC", "bitbondit.com · Abu Dhabi, UAE",
            "Live commercial web platform & interactive CCTV, cabling & rack",
            "Project Estimator wired to Google Sheets + instant SMTP lead alerts.",
            ["live-client", "abu-dhabi", "next.js", "cloudflare"], GRN_MD, "LIVE CLIENT", "globe"
        ),
        "proj-tabby.svg": build_project_card(
            1, "tabby-mcp-server", "MohammedJabir18/tabby-mcp-server",
            "Open-source zero-dependency MCP server for UAE/GCC Tabby BNPL",
            "4-installment plans (AED, SAR, KWD, BHD, USD) with offline sandbox.",
            ["mcp", "uae-fintech", "typescript", "mit"], RED_MD, "OPEN SOURCE", "plug"
        ),
        "proj-casestudies.svg": build_project_card(
            2, "engineering-case-studies", "MohammedJabir18/engineering-case-studies",
            "Code-free architecture showcase of 6 AI-assisted builds: CUBIX ERP",
            "(UAE PINT-AE), Greenara Field PWA, NexApply, BitBond, Lintel & BillZen.",
            ["uae-pint-ae", "architecture", "ai-native", "archify"], CYN_MD, "6 SYSTEMS", "layers"
        ),
        "proj-billzen.svg": build_project_card(
            3, "BillZen", "MohammedJabir18/BillZen",
            "Offline-first company cashbook for India & 6 GCC markets (AED/SAR/",
            "KWD/BHD/OMR, EN/ML/AR RTL) with Cloudflare Edge sync.",
            ["gcc", "arabic-rtl", "cloudflare", "open-source"], GRN_MD, "OPEN SOURCE", "wallet"
        ),
        "proj-spendly.svg": build_project_card(
            4, "Spendly", "MohammedJabir18/Spendly-distribution",
            "Offline-first Android cashbook built via AI-assisted engineering",
            "supporting 6 GCC currencies (3-decimal safe) with signed APK releases.",
            ["android", "gcc-currencies", "rtl", "releases"], RED_MD, "APK RELEASES", "phone"
        ),
        "proj-villasol.svg": build_project_card(
            5, "villa-sol-3d", "MohammedJabir18/villa-sol-3d",
            "Interactive WebGL2 + Blender MCP R&D lab experiment optimizing",
            "an architectural 3D villa scene (11 -> 60 FPS) on Cloudflare Pages.",
            ["blender-mcp", "webgl2", "r&d-lab", "60-fps"], CYN_MD, "LIVE 3D DEMO", "cube"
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
