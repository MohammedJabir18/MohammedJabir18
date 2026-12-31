#!/usr/bin/env python3
"""
Clean-room original animated SVG motion suite for MohammedJabir18 GitHub Profile README.
Locked Color System (Matte Deep Obsidian #07090D / #0D1117):
  - 40% Signal Red       (#F43F5E / #E11D48 / #9F1239 / #4C0519)
  - 40% Matrix Green     (#39D353 / #26A641 / #006D32 / #0E4429)
  - 20% Electric Cyan    (#38BDF8 / #0EA5E9 / #0284C7 / #082F49)

Generates 100% original, self-hosted, strictly XML-valid animated SVGs from live GitHub GraphQL:
  1. assets/hero-editorial-portrait.svg  — High-contrast B&W Studio Portrait Hero + Infinite Marquee
  2. assets/pixel-identity-hero.svg      — Dithered 14x14 Red/Green Pixel Portrait + Kinetic Wordmark
  3. assets/about-gitlog.svg             — Animated `git log --graph` Builder Timeline
  4. assets/stats-and-waffle.svg         — Segmented Square Stats (Log Scale) + 10x10 Stack Waffle Grid
  5. assets/activity-cyan-panel.svg      — 20% Cyan Activity Spline (90d) + Peak Halo + 53-Week Heatmap
  6. assets/contribution-city.svg        — True 3D Isometric Skyscraper Contribution City (371 Days)
  7. assets/space-shooter-contrib.svg    — Choreographed Live SVG Space Shooter on Real Commit Grid
  8. assets/proj-*.svg (x6)              — 6 Clickable Modular Project Cards (2x3 Grid)
  9. assets/cta-*.svg (x4)               — 4 Clickable Pixel-Icon Action Buttons
 10. assets/git-push-footer.svg          — Animated `git push origin main` Terminal Footer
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

from PIL import Image, ImageEnhance, ImageOps

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

# Color tokens — Locked 40% Red / 40% Green / 20% Cyan on Deep Obsidian
BG = "#07090D"
CARD = "#0D1117"
BORDER = "#1C222D"
RED_4, RED_3, RED_2, RED_1 = "#FB7185", "#F43F5E", "#BE123C", "#5C0A1E"
GRN_4, GRN_3, GRN_2, GRN_1 = "#56D364", "#39D353", "#26A641", "#0E4429"
CYN_4, CYN_3, CYN_2, CYN_1 = "#7DD3FC", "#38BDF8", "#0284C7", "#0C2D48"
EMPTY_SQ = "#131722"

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
          nodes {
            name stargazerCount
            languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
              edges { size node { name color } }
            }
          }
        }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          restrictedContributionsCount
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

    cur_streak = 0
    idx = len(days) - 1
    if days[idx]["contributionCount"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["contributionCount"] > 0:
        cur_streak += 1
        idx -= 1

    best = max(days, key=lambda d: d["contributionCount"])
    best_m = MONTHS_SHORT[int(best["date"][5:7])]
    best_d = int(best["date"][8:10])
    stars = sum(r["stargazerCount"] for r in user["repositories"]["nodes"])
    return {
        "total_year": cal["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "stars": stars,
        "repos": user["repositories"]["totalCount"],
        "active_year": sum(1 for d in days if d["contributionCount"] > 0),
        "last90_total": sum(d["contributionCount"] for d in last90),
        "last90_active": sum(1 for d in last90 if d["contributionCount"] > 0),
        "best_count": best["contributionCount"],
        "best_date": best["date"],
        "best_label": f"{best_m} {best_d}",
        "cur_streak": cur_streak,
        "longest_streak": longest,
        "longest_range": f"{MONTHS_SHORT[int(longest_start[5:7])]} {int(longest_start[8:10])} – {MONTHS_SHORT[int(longest_end[5:7])]} {int(longest_end[8:10])}" if longest_start else "",
        "weeks": weeks,
        "days": days,
        "last90": last90,
    }


def load_portrait_bw_data_uri(portrait_path: Path) -> str:
    im = Image.open(portrait_path).convert("RGB")
    # Center-crop nicely for right-side editorial framing
    w, h = im.size
    side = min(w, h)
    left = (w - side) // 2
    top = max(0, int((h - side) * 0.2))
    im = im.crop((left, top, left + side, top + side)).resize((620, 620), Image.Resampling.LANCZOS)
    # High-contrast Leica editorial monochrome B&W
    gray = ImageOps.grayscale(im)
    gray = ImageEnhance.Contrast(gray).enhance(1.38)
    gray = ImageEnhance.Brightness(gray).enhance(1.04)
    # Subtle silver-obsidian tint so it blends into matte dark background
    tinted = ImageOps.colorize(gray, black="#07090D", mid="#6E7887", white="#F1F5F9")
    buf = io.BytesIO()
    tinted.save(buf, format="JPEG", quality=84, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def sample_pixel_portrait(portrait_path: Path, grid_n: int = 14) -> list[list[float]]:
    im = Image.open(portrait_path).convert("RGB")
    w, h = im.size
    side = min(w, h)
    im = im.crop(((w - side) // 2, 0, (w + side) // 2, side))
    gray = ImageOps.grayscale(im)
    gray = ImageEnhance.Contrast(gray).enhance(1.55)
    small = gray.resize((grid_n, grid_n), Image.Resampling.BILINEAR)
    px = small.load()
    return [[px[x, y] / 255.0 for x in range(grid_n)] for y in range(grid_n)]


# ---------------------------------------------------------------------------
# 01. EDITORIAL B&W PORTRAIT HERO + INFINITE SCROLLING MARQUEE (Image 2 Style)
# ---------------------------------------------------------------------------
def build_hero_editorial_portrait(portrait_path: Path) -> str:
    portrait_uri = load_portrait_bw_data_uri(portrait_path)
    ticker_items = (
        "SELF-HOSTED N8N  ✦  AI AGENTS  ✦  MCP SERVERS  ✦  PYTHON OOP &amp; APIS  ✦  "
        "HTML5 / CSS3  ✦  COOLIFY VPS  ✦  CLOUDFLARE EDGE  ✦  BITBONDIT.COM (ABU DHABI)  ✦  "
        "DUBAI / ABU DHABI UAE 2027  ✦  "
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="540" viewBox="0 0 1200 540" role="img" aria-label="Mohammed Jabir — AI-Native Builder Editorial Portrait Hero">
  <defs>
    <linearGradient id="portraitFadeL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#07090D" stop-opacity="1"/>
      <stop offset="46%" stop-color="#07090D" stop-opacity="0.96"/>
      <stop offset="68%" stop-color="#07090D" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="0.06"/>
    </linearGradient>
    <linearGradient id="portraitFadeB" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#07090D" stop-opacity="0.22"/>
      <stop offset="68%" stop-color="#07090D" stop-opacity="0"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="0.96"/>
    </linearGradient>
    <linearGradient id="marqueeBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#E11D48"/>
      <stop offset="50%" stop-color="#16A34A"/>
      <stop offset="100%" stop-color="#0284C7"/>
    </linearGradient>
    <linearGradient id="outlineGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#39D353"/>
      <stop offset="52%" stop-color="#F43F5E"/>
      <stop offset="100%" stop-color="#38BDF8"/>
    </linearGradient>
    <clipPath id="heroClip">
      <rect width="1200" height="540" rx="16"/>
    </clipPath>
    <clipPath id="marqueeClip">
      <rect x="0" y="486" width="1200" height="54"/>
    </clipPath>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12px; letter-spacing: 0.16em; }}
      .name {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", sans-serif; font-size: 92px; font-weight: 800; letter-spacing: -0.03em; fill: #F8FAFC; }}
      .outline-role {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", sans-serif; font-size: 62px; font-weight: 700; letter-spacing: 0.03em; fill: none; stroke: url(#outlineGrad); stroke-width: 1.75; }}
      .marquee-txt {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 14px; font-weight: 700; letter-spacing: 0.14em; fill: #07090D; }}
      @keyframes marqueeScroll {{
        0% {{ transform: translateX(0px); }}
        100% {{ transform: translateX(-1480px); }}
      }}
      @keyframes bounceY {{
        0%, 100% {{ transform: translateY(0px); opacity: 0.7; }}
        50% {{ transform: translateY(5px); opacity: 1; }}
      }}
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
      @keyframes strokeFlow {{
        0%, 100% {{ stroke-opacity: 0.95; }}
        50% {{ stroke-opacity: 0.55; }}
      }}
      .track {{ animation: marqueeScroll 24s linear infinite; }}
      .scroll-arrow {{ animation: bounceY 1.8s ease-in-out infinite; }}
      .pulse {{ animation: pulseDot 2.2s ease-in-out infinite; }}
      .role-anim {{ animation: strokeFlow 3.4s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect width="1200" height="540" fill="#07090D"/>

    <!-- High-Contrast B&W Studio Portrait on Right -->
    <image href="{portrait_uri}" x="560" y="0" width="640" height="540" preserveAspectRatio="xMidYMin slice"/>
    <rect width="1200" height="540" fill="url(#portraitFadeL)"/>
    <rect width="1200" height="540" fill="url(#portraitFadeB)"/>

    <!-- Subtle Editorial Color Rim Glows (40% Red / 40% Green / 20% Cyan) -->
    <rect x="0" y="0" width="480" height="2.5" fill="#E11D48"/>
    <rect x="480" y="0" width="480" height="2.5" fill="#39D353"/>
    <rect x="960" y="0" width="240" height="2.5" fill="#38BDF8"/>

    <!-- Top Editorial Metadata Row -->
    <text x="46" y="42" class="mono" fill="#E2E8F0">@MOHAMMEDJABIR18</text>
    <text x="530" y="42" class="mono" fill="#64748B">(PORTFOLIO)</text>
    <text x="698" y="42" class="mono" fill="#CBD5E1">KERALA, INDIA → DUBAI / ABU DHABI, UAE</text>
    <line x1="46" y1="60" x2="1154" y2="60" stroke="#1E2532" stroke-width="1"/>

    <!-- HI, I'M Indicator -->
    <rect x="46" y="102" width="14" height="14" rx="2" fill="#39D353" class="pulse"/>
    <rect x="65" y="102" width="14" height="14" rx="2" fill="#F43F5E"/>
    <rect x="84" y="105" width="8" height="8" rx="1.5" fill="#38BDF8"/>
    <text x="106" y="114" class="mono" fill="#F8FAFC" font-weight="600">HI, I&apos;M  ·  AVAILABLE IMMEDIATELY (UAE / REMOTE)</text>

    <!-- Oversized Editorial Name -->
    <text x="42" y="214" class="name">MOHAMMED</text>
    <text x="42" y="302" class="name">JABIR</text>
    <!-- Signature Accent Square on the 'R' -->
    <rect x="314" y="286" width="16" height="16" rx="2.5" fill="#39D353"/>
    <rect x="335" y="286" width="16" height="16" rx="2.5" fill="#F43F5E"/>

    <!-- Outlined Editorial Role Title -->
    <text x="46" y="370" class="outline-role role-anim">AI-NATIVE</text>
    <text x="46" y="428" class="outline-role role-anim">BUILDER</text>

    <!-- Bottom Left Scroll Cue -->
    <text x="46" y="466" class="mono" fill="#64748B">(SCROLL)</text>
    <g class="scroll-arrow">
      <text x="148" y="467" class="mono" fill="#38BDF8" font-size="15">↓</text>
    </g>
    <text x="188" y="466" class="mono" fill="#94A3B8">WORKFLOW AUTOMATION SPECIALIST  ·  MOHAMMEDJABIR.ME</text>

    <!-- Infinite Looping Marquee Ticker Ribbon -->
    <rect x="0" y="486" width="1200" height="54" fill="url(#marqueeBg)"/>
    <g clip-path="url(#marqueeClip)">
      <g class="track">
        <text x="0" y="519" class="marquee-txt">{ticker_items}{ticker_items}</text>
      </g>
    </g>
  </g>
  <rect x="0.75" y="0.75" width="1198.5" height="538.5" rx="15.5" fill="none" stroke="#1E2532" stroke-width="1.2"/>
</svg>'''


# ---------------------------------------------------------------------------
# 02. PIXEL-SQUARE IDENTITY BANNER (Video 1 Green + Video 2 Red Blended!)
# ---------------------------------------------------------------------------
def build_pixel_identity_hero(portrait_path: Path, m: dict) -> str:
    grid = sample_pixel_portrait(portrait_path, 14)
    portrait_rects = []
    px0, py0, cell, gap = 36, 30, 12, 2.5
    for r in range(14):
        for c in range(14):
            lum = grid[r][c]
            # Split 40% Green (left/upper) & 40% Red (right/lower) with 20% Cyan sparkle on bright highlights
            diag = (c + r) / 26.0
            if lum < 0.16:
                fill = EMPTY_SQ
            elif lum > 0.86 and (r + c) % 4 == 0:
                fill = CYN_3
            elif diag < 0.50:
                fill = GRN_4 if lum > 0.65 else (GRN_3 if lum > 0.42 else (GRN_2 if lum > 0.25 else GRN_1))
            else:
                fill = RED_4 if lum > 0.65 else (RED_3 if lum > 0.42 else (RED_2 if lum > 0.25 else RED_1))
            delay = (r * 0.04 + c * 0.03)
            cls = "shimmer" if lum > 0.45 else "static"
            portrait_rects.append(
                f'<rect x="{px0 + c * (cell + gap):.1f}" y="{py0 + r * (cell + gap):.1f}" '
                f'width="{cell}" height="{cell}" rx="2.5" fill="{fill}" class="{cls}" style="animation-delay:{delay:.2f}s"/>'
            )

    # Pixel wordmark "MOHAMMED JABIR" — MOHAMMED in Green, JABIR in Signal Red!
    wm_rects = []
    wx = 282
    wy = 72
    sq, sgap = 6.5, 2.0
    step = sq + sgap
    text = "MOHAMMED JABIR"
    for idx_ch, ch in enumerate(text):
        glyph = FONT_5X7[ch]
        w_cols = len(glyph[0])
        is_second = idx_ch >= 9
        for r, row in enumerate(glyph):
            for c, bit in enumerate(row):
                if bit == "1":
                    x = wx + c * step
                    y = wy + r * step
                    if not is_second:
                        fill = GRN_4 if r <= 1 else (GRN_3 if r <= 4 else GRN_2)
                    else:
                        fill = RED_4 if r <= 1 else (RED_3 if r <= 4 else RED_2)
                    delay = (idx_ch * 0.06 + r * 0.03)
                    wm_rects.append(
                        f'<rect x="{x:.1f}" y="{y:.1f}" width="{sq}" height="{sq}" rx="1.4" '
                        f'fill="{fill}" class="wsq" style="animation-delay:{delay:.2f}s"/>'
                    )
        wx += (w_cols + 1) * step

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="260" viewBox="0 0 1200 260" role="img" aria-label="Mohammed Jabir Pixel Contribution Identity Banner">
  <defs>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12.5px; }}
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 19px; font-weight: 600; fill: #F8FAFC; }}
      .meta {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12px; fill: #94A3B8; }}
      @keyframes pulseSq {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.58; }}
      }}
      @keyframes blink {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      .shimmer {{ animation: pulseSq 3.6s ease-in-out infinite; }}
      .wsq {{ animation: pulseSq 4.2s ease-in-out infinite; }}
      .cursor {{ animation: blink 1.1s steps(1) infinite; }}
    </style>
  </defs>

  <rect width="1200" height="260" rx="14" fill="{CARD}"/>
  <rect x="0.75" y="0.75" width="1198.5" height="258.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- Left 14x14 Pixel-Square Portrait -->
  <rect x="26" y="20" width="222" height="220" rx="10" fill="{BG}" stroke="#19202B" stroke-width="1"/>
  {''.join(portrait_rects)}

  <!-- Terminal Prompt -->
  <text x="282" y="50" class="mono" fill="{CYN_3}">~/mohammedjabir18</text>
  <text x="424" y="50" class="mono" fill="{GRN_3}">$ whoami</text>
  <rect x="498" y="38" width="8" height="14" rx="1" fill="{RED_3}" class="cursor"/>

  <!-- Animated Green + Red Pixel Wordmark -->
  {''.join(wm_rects)}

  <!-- Honest Builder Subtitle & UAE Telemetry -->
  <text x="282" y="168" class="sub">AI-Native Builder &amp; Workflow Automation Specialist</text>
  <text x="282" y="194" class="meta">Independent · Self-Hosted n8n · AI Agents · MCP · Python &amp; HTML/CSS · Coolify &amp; Cloudflare</text>
  <circle cx="288" cy="218" r="4" fill="{GRN_3}" class="shimmer"/>
  <text x="300" y="222" class="meta" fill="#CBD5E1">Kerala, India → Dubai / Abu Dhabi, UAE  ·  {m["total_year"]} contributions (12m)  ·  {m["repos"]} public repos</text>

  <!-- Right Palette Legend Chips -->
  <rect x="984" y="210" width="10" height="10" rx="2" fill="{RED_3}"/>
  <rect x="999" y="210" width="10" height="10" rx="2" fill="{RED_4}"/>
  <rect x="1014" y="210" width="10" height="10" rx="2" fill="{GRN_3}"/>
  <rect x="1029" y="210" width="10" height="10" rx="2" fill="{GRN_4}"/>
  <rect x="1044" y="210" width="10" height="10" rx="2" fill="{CYN_3}"/>
  <text x="1064" y="219" class="meta" fill="#64748B">LIVE SVG</text>
</svg>'''


# ---------------------------------------------------------------------------
# 03. ANIMATED `about git log --graph` CARD (Video 1 & Video 2 Style)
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
        delay = i * 0.25
        rows.append(
            f'<g class="row" style="animation-delay:{delay:.2f}s">'
            f'<circle cx="48" cy="{y - 4}" r="4.5" fill="{dot_col}" stroke="{CARD}" stroke-width="2" class="dot-pulse" style="animation-delay:{delay:.2f}s"/>'
            f'<text x="70" y="{y}" class="mono" fill="{dot_col}">{sha}</text>'
            f'<text x="142" y="{y}" class="mono" fill="{tag_col}" font-weight="600">{escape(tag)}</text>'
            f'<text x="276" y="{y}" class="msg">{escape(msg)}</text>'
            f'<text x="1156" y="{y}" text-anchor="end" class="mono" fill="#64748B">{escape(when)}</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="290" viewBox="0 0 1200 290" role="img" aria-label="About Mohammed Jabir Git Log Graph">
  <defs>
    <linearGradient id="branchLine" gradientUnits="userSpaceOnUse" x1="48" y1="98" x2="48" y2="258">
      <stop offset="0%" stop-color="{GRN_3}"/>
      <stop offset="50%" stop-color="{RED_3}"/>
      <stop offset="100%" stop-color="{CYN_3}"/>
    </linearGradient>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12.5px; }}
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 14px; font-weight: 700; fill: #F8FAFC; }}
      .msg {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12.5px; fill: #E2E8F0; }}
      @keyframes dotPulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.45; }}
      }}
      @keyframes lineGlow {{
        0%, 100% {{ stroke-opacity: 0.9; }}
        50% {{ stroke-opacity: 0.4; }}
      }}
      .dot-pulse {{ animation: dotPulse 3s ease-in-out infinite; }}
      .branch {{ animation: lineGlow 3.2s ease-in-out infinite; }}
    </style>
  </defs>

  <rect width="1200" height="290" rx="14" fill="{CARD}"/>
  <rect x="0.75" y="0.75" width="1198.5" height="288.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- Header -->
  <rect x="34" y="24" width="10" height="10" rx="2" fill="{RED_3}"/>
  <rect x="48" y="24" width="10" height="10" rx="2" fill="{GRN_3}"/>
  <rect x="62" y="24" width="10" height="10" rx="2" fill="{CYN_3}"/>
  <text x="84" y="34" class="title">about</text>
  <text x="138" y="34" class="mono" fill="#64748B">git log --graph</text>
  <line x1="34" y1="48" x2="1166" y2="48" stroke="#181D27" stroke-width="1"/>
  <text x="34" y="72" class="mono" fill="#64748B">$ git log --graph --oneline --decorate</text>

  <!-- Vertical Gradient Branch Line -->
  <line x1="48" y1="98" x2="48" y2="258" stroke="url(#branchLine)" stroke-width="2" class="branch"/>
  {''.join(rows)}
</svg>'''


# ---------------------------------------------------------------------------
# 04. SEGMENTED STATS BAR CHART + 10x10 WAFFLE STACK GRID (Video 1 & 2 Style)
# ---------------------------------------------------------------------------
def build_stats_and_waffle(m: dict) -> str:
    # Left: 5 segmented square vertical columns (log-scaled visually, crisp stacked squares)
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
        # Value label above column
        top_y = base_y - rows_h * 14 - 10
        bar_svg.append(f'<text x="{bx + 24}" y="{top_y}" text-anchor="middle" class="val" fill="{hi_col}">{val}</text>')
        for r in range(rows_h):
            sy = base_y - (r + 1) * 14
            fill = hi_col if r >= rows_h - 3 else lo_col
            for col in range(3):
                sx = bx + col * 16
                delay = bi * 0.14 + r * 0.05
                bar_svg.append(
                    f'<rect x="{sx}" y="{sy}" width="12" height="10" rx="2" fill="{fill}" class="bsq" style="animation-delay:{delay:.2f}s"/>'
                )
        bar_svg.append(f'<text x="{bx + 24}" y="272" text-anchor="middle" class="mono-xs" fill="#94A3B8">{label}</text>')

    # Right: 10x10 = 100 square Waffle Grid (40% Green, 40% Red, 20% Cyan — exact ratio!)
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
        delay = (r + c) * 0.08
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

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="316" viewBox="0 0 1200 316" role="img" aria-label="Mohammed Jabir Stats and Stack Waffle Matrix">
  <defs>
    <style>
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 14px; font-weight: 700; fill: #F8FAFC; }}
      .mono-xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; }}
      .val {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 15px; font-weight: 700; }}
      .leg {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12.5px; fill: #E2E8F0; }}
      @keyframes sqBreathe {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.62; }}
      }}
      .bsq {{ animation: sqBreathe 3.2s ease-in-out infinite; }}
      .wfl {{ animation: sqBreathe 3.8s ease-in-out infinite; }}
    </style>
  </defs>

  <!-- Left Card: Stats -->
  <rect x="0" y="0" width="588" height="316" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="28" y="24" width="10" height="10" rx="2" fill="{RED_3}"/>
  <rect x="42" y="24" width="10" height="10" rx="2" fill="{GRN_3}"/>
  <text x="64" y="34" class="title">stats</text>
  <text x="112" y="34" class="mono-xs" fill="#64748B">last 12 months · log scale</text>
  <line x1="28" y1="50" x2="560" y2="50" stroke="#181D27" stroke-width="1"/>
  {''.join(bar_svg)}
  <text x="294" y="298" text-anchor="middle" class="mono-xs" fill="#475569">40% red · 40% green · 20% cyan telemetry</text>

  <!-- Right Card: 10x10 Waffle Stack -->
  <rect x="612" y="0" width="588" height="316" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="642" y="24" width="10" height="10" rx="2" fill="{GRN_3}"/>
  <rect x="656" y="24" width="10" height="10" rx="2" fill="{CYN_3}"/>
  <text x="678" y="34" class="title">core stack</text>
  <text x="764" y="34" class="mono-xs" fill="#64748B">10×10 builder matrix</text>
  <line x1="642" y1="50" x2="1172" y2="50" stroke="#181D27" stroke-width="1"/>
  {''.join(waffle_rects)}
  {''.join(legend_svg)}
  <text x="642" y="294" class="mono-xs" fill="#64748B">1 square = 1% focus · Python &amp; HTML/CSS + AI-native automation</text>
</svg>'''


# ---------------------------------------------------------------------------
# 05. CYAN ACTIVITY SPLINE + PEAK HALO + 53-WEEK HEATMAP (Image 1 Style — 20% Cyan!)
# ---------------------------------------------------------------------------
def build_activity_cyan_panel(m: dict) -> str:
    last90 = m["last90"]
    max_v = max(d["contributionCount"] for d in last90) or 10
    y_ceil = int(math.ceil(max_v / 20.0) * 20)
    x0, x1 = 74.0, 1148.0
    y0, y1 = 166.0, 316.0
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

    # Horizontal gridlines
    glines = []
    for k in range(5):
        frac = k / 4.0
        gy = y1 - frac * ph
        gv = int(round(y_ceil * frac))
        glines.append(
            f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="#142233" stroke-width="1" stroke-dasharray="3 5"/>'
            f'<text x="{x0 - 14}" y="{gy + 3.5:.1f}" text-anchor="end" class="mono-xs" fill="#475569">{gv}</text>'
        )

    # Month markers along 90d X axis
    m_ticks = []
    seen_m = set()
    for px, _, dt, _ in pts:
        ym = dt[:7]
        if ym not in seen_m and int(dt[8:10]) <= 5:
            seen_m.add(ym)
            m_ticks.append(f'<text x="{px:.1f}" y="{y1 + 20}" text-anchor="middle" class="mono-xs" fill="#64748B">{MONTHS_SHORT[int(dt[5:7])]}</text>')

    # Bottom 53-week cyan contribution heatmap
    def cyan_lvl(cnt: int) -> str:
        if cnt <= 0:
            return "#111827"
        if cnt <= 3:
            return "#0E3A54"
        if cnt <= 10:
            return "#0284C7"
        if cnt <= 24:
            return "#38BDF8"
        return "#7DD3FC"

    hm_rects = []
    hx0, hy0, hcell, hgap = 42.0, 386.0, 15.0, 5.4
    for wi, w in enumerate(m["weeks"]):
        for d in w["contributionDays"]:
            x = hx0 + wi * (hcell + hgap)
            y = hy0 + d["weekday"] * (hcell + hgap)
            fill = cyan_lvl(d["contributionCount"])
            hm_rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{hcell}" height="{hcell}" rx="3" fill="{fill}"/>')

    # Pill position next to peak
    pill_x = peak[0] + 18 if peak[0] < 930 else peak[0] - 208
    pill_y = max(peak[1] - 15, 146)

    leg_c = ["#111827", "#0E3A54", "#0284C7", "#38BDF8", "#7DD3FC"]
    leg_svg = "".join(f'<rect x="{1040 + i * 18}" y="534" width="12" height="12" rx="2.5" fill="{c}"/>' for i, c in enumerate(leg_c))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="568" viewBox="0 0 1200 568" role="img" aria-label="Mohammed Jabir Cyan Contribution Activity Panel">
  <defs>
    <radialGradient id="cyanAura" cx="72%" cy="15%" r="60%">
      <stop offset="0%" stop-color="#0EA5E9" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="cyanArea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.34"/>
      <stop offset="70%" stop-color="#0284C7" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="0"/>
    </linearGradient>
    <filter id="cyanGlow" x="-6%" y="-30%" width="112%" height="160%">
      <feGaussianBlur stdDeviation="3.4" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .mono-xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; letter-spacing: 0.08em; }}
      .kpi {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 32px; font-weight: 700; fill: #F8FAFC; }}
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 13px; fill: #64748B; }}
      @keyframes pulseRing {{
        0%, 100% {{ r: 9; opacity: 0.55; }}
        50% {{ r: 16; opacity: 0.12; }}
      }}
      @keyframes glowBreath {{
        0%, 100% {{ stroke-opacity: 1; }}
        50% {{ stroke-opacity: 0.65; }}
      }}
      .ring {{ animation: pulseRing 2.2s ease-in-out infinite; }}
      .spline {{ animation: glowBreath 3s ease-in-out infinite; }}
    </style>
  </defs>

  <rect width="1200" height="568" rx="16" fill="#070C14"/>
  <rect width="1200" height="568" rx="16" fill="url(#cyanAura)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="566.5" rx="15.5" fill="none" stroke="#16293D" stroke-width="1.2"/>

  <!-- Top Header -->
  <text x="42" y="38" class="mono-xs" fill="#64748B">CONTRIBUTION ACTIVITY  ·  @MOHAMMEDJABIR18</text>

  <!-- 4 Big KPIs -->
  <text x="42" y="88" class="kpi" style="fill:{CYN_3}">{m["last90_total"]}</text>
  <text x="42" y="109" class="sub">contributions · last 90 days</text>

  <text x="342" y="88" class="kpi">{m["last90_active"]}</text>
  <text x="342" y="109" class="sub">active days (90d)</text>

  <text x="614" y="88" class="kpi" style="fill:{RED_4}">{m["best_count"]}</text>
  <text x="614" y="109" class="sub">best day · {m["best_label"]}</text>

  <text x="886" y="88" class="kpi" style="fill:{GRN_3}">{m["longest_streak"]}d</text>
  <text x="886" y="109" class="sub">longest streak</text>

  <!-- Gridlines & Spline -->
  {''.join(glines)}
  <path d="{area_d}" fill="url(#cyanArea)"/>
  <path d="{line_d}" fill="none" stroke="{CYN_3}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" filter="url(#cyanGlow)" class="spline"/>

  <!-- Peak Halo & Callout Pill -->
  <circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="11" fill="{CYN_3}" class="ring"/>
  <circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="5.5" fill="#070C14" stroke="{CYN_4}" stroke-width="2.5"/>
  <rect x="{pill_x:.1f}" y="{pill_y:.1f}" width="190" height="30" rx="15" fill="#0A1929" stroke="#22577A" stroke-width="1.2"/>
  <text x="{pill_x + 95:.1f}" y="{pill_y + 19:.1f}" text-anchor="middle" class="mono-xs" fill="#E2E8F0">Peak · {m["best_label"]} · {m["best_count"]}</text>

  {''.join(m_ticks)}

  <!-- 53-Week Heatmap Header & Grid -->
  <text x="42" y="370" class="sub" fill="#E2E8F0"><tspan font-weight="700" fill="#F8FAFC">{m["total_year"]} contributions in the last year</tspan>  ·  longest streak {m["longest_streak"]} days ({m["longest_range"]})</text>
  {''.join(hm_rects)}

  <!-- Footer Legend -->
  <text x="42" y="544" class="mono-xs" fill="#475569">MOHAMMEDJABIR.ME  ·  20% ELECTRIC CYAN TELEMETRY</text>
  <text x="996" y="544" class="mono-xs" fill="#64748B">Less</text>
  {leg_svg}
  <text x="1136" y="544" class="mono-xs" fill="#94A3B8">More</text>
</svg>'''


# ---------------------------------------------------------------------------
# 06. 3D ISOMETRIC CONTRIBUTION CITY ("The city I built this year" — Image 3!)
# ---------------------------------------------------------------------------
def build_contribution_city(m: dict) -> str:
    weeks = m["weeks"]
    # True isometric projection: x moves along weeks (53), y moves along weekday (0..6)
    # Center the 53x7 diamond cleanly on the right-center canvas
    tile_w = 13.4
    tile_h = 6.7
    origin_x = 342.0
    origin_y = 148.0

    def iso(col: float, row: float, z: float = 0.0) -> tuple[float, float]:
        sx = origin_x + (col - row) * tile_w * 0.96
        sy = origin_y + (col + row) * tile_h * 0.72 - z
        return sx, sy

    # Base grid tiles first
    base_polys = []
    towers = []
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            di = d["weekday"]
            cnt = d["contributionCount"]
            p0 = iso(wi, di)
            p1 = iso(wi + 1, di)
            p2 = iso(wi + 1, di + 1)
            p3 = iso(wi, di + 1)
            pts_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in (p0, p1, p2, p3))
            base_polys.append(
                f'<polygon points="{pts_str}" fill="#0A141A" stroke="#142C36" stroke-width="0.7"/>'
            )
            if cnt > 0:
                # Non-linear architectural skyscraper height (clear dramatic Dubai skyline!)
                h = 9.0 + math.pow(cnt, 0.72) * 7.2
                # Locked 40% Green / 40% Red / 20% Cyan skyline coloring
                if cnt >= 25:
                    # Landmark peak towers: Signal Red skyscrapers + cyan roof beacon!
                    top_c, left_c, right_c, beacon = "#FB7185", "#E11D48", "#881337", True
                elif cnt >= 10:
                    # Mid-high towers: alternating Signal Red & Matrix Green
                    if (wi + di) % 2 == 0:
                        top_c, left_c, right_c, beacon = "#F43F5E", "#BE123C", "#7F1D1D", False
                    else:
                        top_c, left_c, right_c, beacon = "#56D364", "#26A641", "#0E4429", False
                elif cnt >= 4:
                    # Everyday active towers: Matrix Green
                    top_c, left_c, right_c, beacon = "#39D353", "#1F883D", "#0E4429", False
                else:
                    # Subtle low-rise cyan-tinted blocks (20% cyan accent!)
                    top_c, left_c, right_c, beacon = "#38BDF8", "#0284C7", "#0C4A6E", False

                # Shrink tower footprint slightly inside tile for crisp architectural gaps
                pad = 0.10
                b0 = iso(wi + pad, di + pad, 0)
                b1 = iso(wi + 1 - pad, di + pad, 0)
                b2 = iso(wi + 1 - pad, di + 1 - pad, 0)
                b3 = iso(wi + pad, di + 1 - pad, 0)
                t0 = iso(wi + pad, di + pad, h)
                t1 = iso(wi + 1 - pad, di + pad, h)
                t2 = iso(wi + 1 - pad, di + 1 - pad, h)
                t3 = iso(wi + pad, di + 1 - pad, h)

                top_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (t0, t1, t2, t3))
                left_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (t3, t2, b2, b3))
                right_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (t2, t1, b1, b2))

                cx_top = (t0[0] + t2[0]) / 2.0
                cy_top = (t0[1] + t2[1]) / 2.0
                beacon_svg = (
                    f'<circle cx="{cx_top:.1f}" cy="{cy_top:.1f}" r="3.2" fill="#7DD3FC" class="beacon"/>'
                    if beacon else ""
                )
                delay = (wi * 0.03 + di * 0.04)
                towers.append((
                    wi + di,  # Painter's algorithm depth key (back -> front!)
                    f'<g class="tower" style="animation-delay:{delay:.2f}s">'
                    f'<polygon points="{left_pts}" fill="{left_c}"/>'
                    f'<polygon points="{right_pts}" fill="{right_c}"/>'
                    f'<polygon points="{top_pts}" fill="{top_c}"/>'
                    f'{beacon_svg}'
                    f'<title>{d["date"]}: {cnt} contributions</title></g>'
                ))

    towers.sort(key=lambda item: item[0])
    tower_svg = "".join(t[1] for t in towers)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="476" viewBox="0 0 1200 476" role="img" aria-label="The City I Built This Year — 3D Isometric Contribution City">
  <defs>
    <radialGradient id="cityGlow" cx="68%" cy="48%" r="58%">
      <stop offset="0%" stop-color="#0E4429" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="#082F49" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#07090D" stop-opacity="1"/>
    </radialGradient>
    <style>
      .eyebrow {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11.5px; letter-spacing: 0.16em; fill: #38BDF8; }}
      .big {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 48px; font-weight: 800; fill: #F8FAFC; }}
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 14px; fill: #94A3B8; }}
      .stat {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 13px; fill: #CBD5E1; }}
      @keyframes beaconPulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.25; }}
      }}
      @keyframes towerBreath {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.88; }}
      }}
      .beacon {{ animation: beaconPulse 1.8s ease-in-out infinite; }}
      .tower {{ animation: towerBreath 5s ease-in-out infinite; }}
    </style>
  </defs>

  <rect width="1200" height="476" rx="16" fill="#07090D"/>
  <rect width="1200" height="476" rx="16" fill="url(#cityGlow)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="474.5" rx="15.5" fill="none" stroke="#163038" stroke-width="1.2"/>

  <!-- Left Architectural HUD -->
  <text x="46" y="54" class="eyebrow">CONTRIBUTION CITY · THE CITY I BUILT THIS YEAR</text>
  <text x="46" y="114" class="big">{m["total_year"]}</text>
  <text x="46" y="140" class="sub">contributions in the last year</text>

  <rect x="46" y="168" width="10" height="10" rx="2" fill="{GRN_3}"/>
  <text x="64" y="177" class="stat">{m["active_year"]} active days</text>

  <rect x="46" y="196" width="10" height="10" rx="2" fill="{RED_3}"/>
  <text x="64" y="205" class="stat">Busiest day: {m["best_count"]} ({m["best_label"]})</text>

  <rect x="46" y="224" width="10" height="10" rx="2" fill="{CYN_3}"/>
  <text x="64" y="233" class="stat">Longest streak: {m["longest_streak"]} days</text>

  <!-- 3D Isometric Skyline -->
  {''.join(base_polys)}
  {tower_svg}

  <!-- Bottom Attribution -->
  <text x="46" y="438" class="stat" fill="#39D353">@mohammedjabir18</text>
  <text x="46" y="456" class="eyebrow" fill="#475569" font-size="10">3D ISOMETRIC ENGINE · 40% RED / 40% GREEN / 20% CYAN</text>
</svg>'''


# ---------------------------------------------------------------------------
# 07. CHOREOGRAPHED LIVE SVG SPACE SHOOTER ON REAL CONTRIB GRID (Video 3 Style!)
# ---------------------------------------------------------------------------
def build_space_shooter_contrib(m: dict) -> str:
    weeks = m["weeks"]
    gx0, gy0, cell, gap = 74.0, 74.0, 15.0, 5.2
    step = cell + gap

    # Pick 6 real active columns spread cleanly across the 53 weeks for our choreographed laser sweep
    target_specs = []
    buckets = [(4, 12), (13, 22), (23, 32), (33, 41), (42, 48), (49, 52)]
    for lo, hi in buckets:
        best_col, best_day, best_cnt = lo, 3, -1
        for wi in range(lo, min(hi + 1, len(weeks))):
            for d in weeks[wi]["contributionDays"]:
                if d["contributionCount"] > best_cnt:
                    best_cnt = d["contributionCount"]
                    best_col = wi
                    best_day = d["weekday"]
        target_specs.append((best_col, best_day, max(1, best_cnt)))

    target_map = {(wi, di): idx for idx, (wi, di, _) in enumerate(target_specs)}

    grid_rects = []
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            di = d["weekday"]
            cnt = d["contributionCount"]
            x = gx0 + wi * step
            y = gy0 + di * step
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
            grid_rects.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{fill}"{extra_cls}/>'
            )

    # Ship X keyframes gliding cleanly under each of the 6 real target columns over a 15s loop!
    ship_xs = [gx0 + wi * step + cell / 2.0 for wi, _, _ in target_specs]
    ship_kf = (
        f"0% {{ transform: translateX({ship_xs[0]:.1f}px); }}\n"
        f"12% {{ transform: translateX({ship_xs[0]:.1f}px); }}\n"
        f"24% {{ transform: translateX({ship_xs[1]:.1f}px); }}\n"
        f"30% {{ transform: translateX({ship_xs[1]:.1f}px); }}\n"
        f"42% {{ transform: translateX({ship_xs[2]:.1f}px); }}\n"
        f"48% {{ transform: translateX({ship_xs[2]:.1f}px); }}\n"
        f"60% {{ transform: translateX({ship_xs[3]:.1f}px); }}\n"
        f"66% {{ transform: translateX({ship_xs[3]:.1f}px); }}\n"
        f"78% {{ transform: translateX({ship_xs[4]:.1f}px); }}\n"
        f"84% {{ transform: translateX({ship_xs[4]:.1f}px); }}\n"
        f"93% {{ transform: translateX({ship_xs[5]:.1f}px); }}\n"
        f"100% {{ transform: translateX({ship_xs[0]:.1f}px); }}"
    )

    # Laser shots & hit explosions synced to the 6 pause windows (6%, 26%, 44%, 62%, 80%, 95%)
    fire_pcts = [6, 26, 44, 62, 80, 95]
    laser_css = []
    laser_els = []
    hit_css = []
    for idx, ((wi, di, _), fp) in enumerate(zip(target_specs, fire_pcts)):
        tx = gx0 + wi * step + cell / 2.0
        ty = gy0 + di * step + cell / 2.0
        ship_top_y = 228.0
        l_col = RED_4 if idx % 2 == 0 else CYN_3
        laser_css.append(
            f"@keyframes laser{idx} {{"
            f"0%, {max(0, fp - 2)}% {{ opacity: 0; }}"
            f"{fp}% {{ opacity: 1; }}"
            f"{min(99, fp + 4)}% {{ opacity: 0; }}"
            f"100% {{ opacity: 0; }}}}"
            f".lz-{idx} {{ opacity: 0; animation: laser{idx} 15s linear infinite; }}"
        )
        hit_css.append(
            f"@keyframes hit{idx} {{"
            f"0%, {fp}% {{ fill-opacity: 1; }}"
            f"{min(99, fp + 2)}% {{ fill: #FFFFFF; fill-opacity: 1; }}"
            f"{min(99, fp + 6)}% {{ fill: #38BDF8; fill-opacity: 0.25; }}"
            f"98% {{ fill-opacity: 0.25; }} 100% {{ fill-opacity: 1; }}}}"
            f".hit-{idx} {{ animation: hit{idx} 15s linear infinite; }}"
        )
        laser_els.append(
            f'<g class="lz-{idx}">'
            f'<line x1="{tx:.1f}" y1="{ship_top_y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{l_col}" stroke-width="3" stroke-dasharray="6 4" stroke-linecap="round"/>'
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="10" fill="none" stroke="{RED_4}" stroke-width="2"/>'
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="4" fill="#FFFFFF"/>'
            f'</g>'
        )

    # Stepped live SCORE counter synced with each laser hit
    tot = m["total_year"]
    scores = [27, 145, 289, 462, 644, tot]
    score_css = []
    score_els = []
    windows = [(0, 24), (24, 42), (42, 60), (60, 78), (78, 93), (93, 100)]
    for idx, (sc, (a, b)) in enumerate(zip(scores, windows)):
        score_css.append(
            f"@keyframes sc{idx} {{"
            f"0%, {max(0, a - 0.1):.1f}% {{ opacity: 0; }}"
            f"{a:.1f}%, {b - 0.2:.1f}% {{ opacity: 1; }}"
            f"{b:.1f}%, 100% {{ opacity: 0; }}}}"
            f".sc-{idx} {{ opacity: 0; animation: sc{idx} 15s steps(1) infinite; }}"
        )
        score_els.append(f'<text x="980" y="294" text-anchor="end" class="score sc-{idx}">SCORE {sc:03d}</text>')

    leg_cols = ["#121620", GRN_2, GRN_3, RED_3, RED_4]
    leg_svg = "".join(f'<rect x="{1042 + i * 16}" y="283" width="11" height="11" rx="2" fill="{c}"/>' for i, c in enumerate(leg_cols))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="318" viewBox="0 0 1200 318" role="img" aria-label="Space Shooter Live Contribution Arcade">
  <defs>
    <style>
      .mono-xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; letter-spacing: 0.12em; }}
      .score {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 12px; font-weight: 700; letter-spacing: 0.1em; fill: #F8FAFC; }}
      @keyframes shipMove {{
        {ship_kf}
      }}
      @keyframes thruster {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
      .ship {{ animation: shipMove 15s ease-in-out infinite; }}
      .thruster {{ animation: thruster 0.35s linear infinite; }}
      {''.join(laser_css)}
      {''.join(hit_css)}
      {''.join(score_css)}
    </style>
  </defs>

  <rect width="1200" height="318" rx="14" fill="#07090D"/>
  <rect x="0.75" y="0.75" width="1198.5" height="316.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- Arcade Header Bar -->
  <circle cx="34" cy="30" r="4.5" fill="{RED_3}"/>
  <circle cx="50" cy="30" r="4.5" fill="{GRN_3}"/>
  <circle cx="66" cy="30" r="4.5" fill="{CYN_3}"/>
  <text x="88" y="34" class="mono-xs" fill="#F8FAFC" font-weight="700">SPACE SHOOTER  //  CONTRIBUTION ARCADE</text>
  <text x="1164" y="34" text-anchor="end" class="mono-xs" fill="#64748B">@MOHAMMEDJABIR18 · LIVE SVG</text>
  <line x1="26" y1="48" x2="1174" y2="48" stroke="#161C26" stroke-width="1"/>

  <!-- Weekday Labels -->
  <text x="30" y="102" class="mono-xs" fill="#475569">MON</text>
  <text x="30" y="142" class="mono-xs" fill="#475569">WED</text>
  <text x="30" y="182" class="mono-xs" fill="#475569">FRI</text>

  <!-- Real 53-Week Grid -->
  {''.join(grid_rects)}

  <!-- Laser Shots & Target Bursts -->
  {''.join(laser_els)}

  <!-- Animated Pixel Spaceship (Glides across X axis!) -->
  <g class="ship">
    <!-- Nose & Hull -->
    <rect x="-4" y="226" width="8" height="6" rx="1" fill="#F8FAFC"/>
    <rect x="-12" y="232" width="24" height="8" rx="1.5" fill="#E2E8F0"/>
    <rect x="-20" y="240" width="40" height="9" rx="2" fill="#CBD5E1"/>
    <!-- Red Cannon Pods & Cyan Cockpit -->
    <rect x="-20" y="236" width="6" height="10" rx="1" fill="{RED_3}"/>
    <rect x="14" y="236" width="6" height="10" rx="1" fill="{RED_3}"/>
    <rect x="-5" y="238" width="10" height="6" rx="1.5" fill="{CYN_3}"/>
    <!-- Animated Thrusters -->
    <rect x="-12" y="250" width="5" height="7" rx="1" fill="{GRN_3}" class="thruster"/>
    <rect x="7" y="250" width="5" height="7" rx="1" fill="{CYN_3}" class="thruster"/>
  </g>

  <!-- Footer HUD -->
  <line x1="26" y1="270" x2="1174" y2="270" stroke="#161C26" stroke-width="1"/>
  <rect x="30" y="283" width="10" height="10" rx="2" fill="{RED_3}"/>
  <text x="48" y="293" class="mono-xs" fill="#64748B">GITHUB GRAPHQL  ·  OP-SHIP 2027  ·  6 LIVE TARGETS</text>
  {''.join(score_els)}
  <text x="1002" y="293" class="mono-xs" fill="#64748B">LESS</text>
  {leg_svg}
  <text x="1130" y="293" class="mono-xs" fill="#94A3B8">MORE</text>
</svg>'''


# ---------------------------------------------------------------------------
# 08. 6 CLICKABLE PROJECT CARDS (2x3 Grid — Video 1 & 2 Project Style)
# ---------------------------------------------------------------------------
def build_project_card(slug: str, title: str, subtitle: str, desc1: str, desc2: str, tags: list[str], accent: str, badge: str) -> str:
    tag_svg = []
    tx = 24
    for tg in tags:
        tw = len(tg) * 7.2 + 18
        tag_svg.append(
            f'<rect x="{tx}" y="138" width="{tw:.0f}" height="22" rx="4" fill="#131924" stroke="#222B3B" stroke-width="1"/>'
            f'<text x="{tx + tw / 2:.1f}" y="153" text-anchor="middle" class="tag">{escape(tg)}</text>'
        )
        tx += tw + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="584" height="182" viewBox="0 0 584 182" role="img" aria-label="{escape(title)}">
  <defs>
    <style>
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 17px; font-weight: 700; fill: #F8FAFC; }}
      .sub {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; fill: #64748B; }}
      .desc {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 12.8px; fill: #CBD5E1; }}
      .tag {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 10.5px; fill: #94A3B8; }}
      .arrow {{ font-family: ui-monospace, SFMono-Regular, monospace; font-size: 16px; fill: {accent}; }}
      @keyframes liveDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      .ld {{ animation: liveDot 2.4s ease-in-out infinite; }}
    </style>
  </defs>
  <rect width="584" height="182" rx="12" fill="{CARD}"/>
  <rect x="0.75" y="0.75" width="582.5" height="180.5" rx="11.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="24" y="1" width="110" height="2.5" rx="1" fill="{accent}"/>

  <!-- Square Icon + Title + Live Badge -->
  <rect x="24" y="24" width="12" height="12" rx="2.5" fill="{accent}" class="ld"/>
  <text x="46" y="35" class="title">{escape(title)}</text>
  <rect x="466" y="19" width="94" height="22" rx="11" fill="#121822" stroke="{accent}" stroke-opacity="0.45" stroke-width="1"/>
  <text x="513" y="34" text-anchor="middle" class="sub" fill="{accent}">{escape(badge)}</text>

  <text x="24" y="58" class="sub">{escape(subtitle)}</text>
  <text x="24" y="90" class="desc">{escape(desc1)}</text>
  <text x="24" y="110" class="desc">{escape(desc2)}</text>

  {''.join(tag_svg)}
  <text x="554" y="154" text-anchor="end" class="arrow">↗</text>
</svg>'''


# ---------------------------------------------------------------------------
# 09. 4 CLICKABLE PIXEL-ICON CTA BUTTONS + ANIMATED `git push` FOOTER
# ---------------------------------------------------------------------------
def build_cta_button(label: str, handle: str, accent: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="284" height="68" viewBox="0 0 284 68" role="img" aria-label="{escape(label)}">
  <defs>
    <style>
      .lbl {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 16px; font-weight: 700; fill: #F8FAFC; }}
      .sub {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; fill: #94A3B8; }}
      @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.4; }} }}
      .sq {{ animation: p 2.6s ease-in-out infinite; }}
    </style>
  </defs>
  <rect width="284" height="68" rx="12" fill="{CARD}"/>
  <rect x="0.75" y="0.75" width="282.5" height="66.5" rx="11.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="18" y="18" width="12" height="12" rx="2.5" fill="{accent}" class="sq"/>
  <rect x="33" y="18" width="12" height="12" rx="2.5" fill="{accent}" fill-opacity="0.35"/>
  <rect x="18" y="33" width="12" height="12" rx="2.5" fill="{accent}" fill-opacity="0.35"/>
  <rect x="33" y="33" width="12" height="12" rx="2.5" fill="{accent}"/>
  <text x="60" y="32" class="lbl">{escape(label)}</text>
  <text x="60" y="50" class="sub">{escape(handle)}</text>
  <text x="256" y="40" text-anchor="end" font-family="monospace" font-size="18" fill="{accent}">↗</text>
</svg>'''


def build_git_push_footer(m: dict) -> str:
    # 52 animated progress squares cycling 40% Red -> 40% Green -> 20% Cyan!
    squares = []
    for i in range(52):
        x = 34 + i * 16.4
        if i < 21:
            col = RED_3 if i % 2 == 0 else RED_4
        elif i < 42:
            col = GRN_3 if i % 2 == 0 else GRN_4
        else:
            col = CYN_3
        delay = i * 0.045
        squares.append(
            f'<rect x="{x:.1f}" y="72" width="11.5" height="11.5" rx="2.5" fill="{col}" class="psq" style="animation-delay:{delay:.2f}s"/>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="132" viewBox="0 0 1200 132" role="img" aria-label="git push origin main — Everything up-to-date">
  <defs>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 13px; }}
      .xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11px; fill: #64748B; }}
      @keyframes wave {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.3; }}
      }}
      .psq {{ animation: wave 2.8s ease-in-out infinite; }}
    </style>
  </defs>
  <rect width="1200" height="132" rx="14" fill="{CARD}"/>
  <rect x="0.75" y="0.75" width="1198.5" height="130.5" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1.2"/>

  <text x="34" y="34" class="mono" fill="{CYN_3}">$</text>
  <text x="50" y="34" class="mono" fill="#F8FAFC" font-weight="600">git push origin main</text>
  <text x="34" y="56" class="xs">Writing objects: 100% ({m["total_year"]}/{m["total_year"]}), done.  ·  Zero daily bot spam</text>

  {''.join(squares)}
  <text x="1164" y="82" text-anchor="end" class="mono" fill="{GRN_3}">Everything up-to-date</text>

  <text x="34" y="112" class="xs" fill="#94A3B8">MOHAMMEDJABIR.ME  ·  OPEN IMMEDIATELY (REMOTE / UAE RELOCATION)  ·  DUBAI / ABU DHABI</text>
  <text x="1164" y="112" text-anchor="end" class="xs">github.com/MohammedJabir18</text>
</svg>'''


def main():
    json_arg = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    portrait_arg = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/home/jabir/.gemini/antigravity/brain/72544b68-a0b7-43b8-b200-dc9c931a1cb2/scratch/my_photo.png")
    if not portrait_arg.exists():
        portrait_arg = ROOT.parent / "Personal-Portfolio/public/images/avatar.webp"

    user = load_github_data(json_arg)
    m = compute_metrics(user)

    outputs = {
        "hero-editorial-portrait.svg": build_hero_editorial_portrait(portrait_arg),
        "pixel-identity-hero.svg": build_pixel_identity_hero(portrait_arg, m),
        "about-gitlog.svg": build_about_gitlog(m),
        "stats-and-waffle.svg": build_stats_and_waffle(m),
        "activity-cyan-panel.svg": build_activity_cyan_panel(m),
        "contribution-city.svg": build_contribution_city(m),
        "space-shooter-contrib.svg": build_space_shooter_contrib(m),
        "proj-bitbond.svg": build_project_card(
            "bitbond", "BitBond IT LLC", "bitbondit.com · Abu Dhabi, UAE",
            "Live commercial web platform & interactive CCTV, cabling & rack",
            "Project Estimator wired to Google Sheets + instant SMTP lead alerts.",
            ["live-client", "abu-dhabi", "next.js", "cloudflare"], GRN_3, "LIVE CLIENT"
        ),
        "proj-tabby.svg": build_project_card(
            "tabby", "tabby-mcp-server", "MohammedJabir18/tabby-mcp-server",
            "Open-source zero-dependency MCP server for UAE/GCC Tabby BNPL",
            "4-installment plans (AED, SAR, KWD, BHD, USD) with offline sandbox.",
            ["mcp", "uae-fintech", "typescript", "mit"], RED_3, "OPEN SOURCE"
        ),
        "proj-casestudies.svg": build_project_card(
            "casestudies", "engineering-case-studies", "MohammedJabir18/engineering-case-studies",
            "Code-free architecture showcase of 6 AI-assisted builds: CUBIX ERP",
            "(UAE PINT-AE), Greenara Field PWA, NexApply, BitBond, Lintel & BillZen.",
            ["uae-pint-ae", "architecture", "ai-native", "archify"], CYN_3, "6 SYSTEMS"
        ),
        "proj-billzen.svg": build_project_card(
            "billzen", "BillZen", "MohammedJabir18/BillZen",
            "Offline-first company cashbook for India & 6 GCC markets (AED/SAR/",
            "KWD/BHD/OMR, EN/ML/AR RTL) with Cloudflare Edge sync.",
            ["gcc", "arabic-rtl", "cloudflare", "open-source"], GRN_3, "OPEN SOURCE"
        ),
        "proj-spendly.svg": build_project_card(
            "spendly", "Spendly", "MohammedJabir18/Spendly-distribution",
            "Offline-first Android cashbook built via AI-assisted engineering",
            "supporting 6 GCC currencies (3-decimal safe) with signed APK releases.",
            ["android", "gcc-currencies", "rtl", "releases"], RED_3, "APK RELEASES"
        ),
        "proj-villasol.svg": build_project_card(
            "villasol", "villa-sol-3d", "MohammedJabir18/villa-sol-3d",
            "Interactive WebGL2 + Blender MCP R&D lab experiment optimizing",
            "an architectural 3D villa scene (11 -> 60 FPS) on Cloudflare Pages.",
            ["blender-mcp", "webgl2", "r&d-lab", "60-fps"], CYN_3, "LIVE 3D DEMO"
        ),
        "cta-portfolio.svg": build_cta_button("Portfolio", "mohammedjabir.me", RED_3),
        "cta-linkedin.svg": build_cta_button("LinkedIn", "in/mohammed--jabir", CYN_3),
        "cta-x.svg": build_cta_button("X / Twitter", "@mohammedjabir__", GRN_3),
        "cta-email.svg": build_cta_button("Hire / Email", "jabirahmedz111@gmail.com", RED_3),
        "git-push-footer.svg": build_git_push_footer(m),
    }

    for fname, svg in outputs.items():
        ET.fromstring(svg.encode("utf-8"))  # Strict XML validation!
        out_path = ASSETS / fname
        out_path.write_text(svg, encoding="utf-8")
        print(f"[VALID XML SVG] {fname:30s} {len(svg.encode('utf-8')):>7,} bytes")


if __name__ == "__main__":
    main()
