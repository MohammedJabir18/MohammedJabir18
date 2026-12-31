#!/usr/bin/env python3
"""
Clean-room original SVG generator for MohammedJabir18 GitHub Profile README.
Generates 3 self-contained, animated, MeiGen-inspired Swiss editorial SVGs
directly from Mohammed Jabir's real GitHub GraphQL contribution data:
  1. assets/red-squares-matrix.svg  — Kinetic Red-Squares Wordmark + Real 53-Week Matrix
  2. assets/commit-grid-cards.svg   — Modular 3-Card Commit Grid Bento Strip
  3. assets/activity-graph.svg      — Smooth Bezier Weekly Commit Activity Velocity Graph

Zero external API downtime. Zero proprietary code. 100% original SVG/CSS.
"""

import json
import math
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

# 5x7 crisp bitmap font for original Red Squares pixel wordmark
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
    " ": ["000", "000", "000", "000", "000", "000", "000"],
}


def load_github_data(json_path: Path | None = None) -> dict:
    if json_path and json_path.exists():
        raw = json.loads(json_path.read_text(encoding="utf-8"))
        return raw["data"]["user"]
    query = """
    {
      user(login: "MohammedJabir18") {
        name
        followers { totalCount }
        repositories(privacy: PUBLIC, isFork: false, first: 50) {
          totalCount
          nodes { name stargazerCount primaryLanguage { name color } }
        }
        contributionsCollection {
          totalCommitContributions
          restrictedContributionsCount
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays { date contributionCount weekday }
            }
          }
        }
      }
    }
    """
    out = subprocess.check_output(["gh", "api", "graphql", "-f", f"query={query}"], text=True)
    return json.loads(out)["data"]["user"]


def crimson_level(count: int) -> str:
    if count <= 0:
        return "#141720"
    if count <= 3:
        return "#5C0A1E"
    if count <= 10:
        return "#9F1239"
    if count <= 24:
        return "#E11D48"
    return "#FB7185"


def build_red_squares_matrix(user: dict) -> str:
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    total = cal["totalContributions"]
    days = [d for w in weeks for d in w["contributionDays"]]
    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    peak = max(days, key=lambda d: d["contributionCount"])

    # 1. Pixel wordmark "MOHAMMED JABIR" built from red squares
    text = "MOHAMMED JABIR"
    sq_size = 7
    sq_gap = 2
    step = sq_size + sq_gap
    wordmark_rects = []
    cx = 42
    cy_base = 66
    col_idx = 0
    for ch in text:
        glyph = FONT_5X7[ch]
        w_cols = len(glyph[0])
        for r, row in enumerate(glyph):
            for c, bit in enumerate(row):
                if bit == "1":
                    x = cx + c * step
                    y = cy_base + r * step
                    delay = min(1.4, (col_idx + c) * 0.016 + r * 0.025)
                    # Subtle top-to-bottom crimson luminance gradient across glyph rows
                    fill = "#FB7185" if r <= 1 else ("#F43F5E" if r <= 3 else ("#E11D48" if r <= 5 else "#BE123C"))
                    wordmark_rects.append(
                        f'<rect x="{x}" y="{y}" width="{sq_size}" height="{sq_size}" rx="1.5" '
                        f'fill="{fill}" class="wm" style="animation-delay:{delay:.2f}s"/>'
                    )
        cx += (w_cols + 1) * step
        col_idx += w_cols + 1

    # 2. Real 53-week contribution grid in Signal Crimson squares
    cell = 15
    gap = 5.4
    grid_x0 = 42
    grid_y0 = 196
    grid_rects = []
    month_labels = []
    last_month = ""
    last_mx = -999.0
    months_short = ["", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

    for wi, w in enumerate(weeks):
        first_day = w["contributionDays"][0]["date"]
        m_num = int(first_day[5:7])
        m_lbl = months_short[m_num]
        mx = grid_x0 + wi * (cell + gap)
        if m_lbl != last_month and wi < len(weeks) - 1 and (mx - last_mx) >= 44:
            month_labels.append(
                f'<text x="{mx:.1f}" y="{grid_y0 - 10}" class="mono-xs" fill="#64748B">{m_lbl}</text>'
            )
            last_month = m_lbl
            last_mx = mx
        for d in w["contributionDays"]:
            x = grid_x0 + wi * (cell + gap)
            y = grid_y0 + d["weekday"] * (cell + gap)
            cnt = d["contributionCount"]
            fill = crimson_level(cnt)
            delay = 0.25 + wi * 0.022
            glow = ' filter="url(#redGlow)"' if cnt >= 25 else ""
            grid_rects.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3" '
                f'fill="{fill}"{glow} class="sq" style="animation-delay:{delay:.2f}s">'
                f'<title>{d["date"]}: {cnt} contributions</title></rect>'
            )

    legend_colors = ["#141720", "#5C0A1E", "#9F1239", "#E11D48", "#FB7185"]
    legend_rects = "".join(
        f'<rect x="{1042 + i * 18}" y="352" width="12" height="12" rx="2.5" fill="{c}"/>'
        for i, c in enumerate(legend_colors)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="390" viewBox="0 0 1200 390" role="img" aria-label="Mohammed Jabir Red Squares Contribution Matrix">
  <defs>
    <filter id="redGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.2" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <linearGradient id="topAccent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#E11D48"/>
      <stop offset="45%" stop-color="#E11D48" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#E11D48" stop-opacity="0"/>
    </linearGradient>
    <style>
      .mono-xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 10px; letter-spacing: 0.12em; }}
      .mono-sm {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 11.5px; letter-spacing: 0.08em; }}
      .sans-sm {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif; font-size: 13px; fill: #CBD5E1; }}
      .stat-num {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 24px; font-weight: 700; fill: #F8FAFC; }}
      @keyframes sqPop {{
        0% {{ opacity: 0; transform: scale(0.5); }}
        100% {{ opacity: 1; transform: scale(1); }}
      }}
      .wm {{ opacity: 0; transform-box: fill-box; transform-origin: center; animation: sqPop 0.45s cubic-bezier(0.22, 1, 0.36, 1) forwards; }}
      .sq {{ opacity: 0; transform-box: fill-box; transform-origin: center; animation: sqPop 0.4s ease-out forwards; }}
    </style>
  </defs>

  <!-- Matte Obsidian Canvas & Swiss Frame -->
  <rect width="1200" height="390" rx="14" fill="#08090C"/>
  <rect x="0.75" y="0.75" width="1198.5" height="388.5" rx="13.5" fill="none" stroke="#1E2230" stroke-width="1.2"/>
  <rect x="42" y="1" width="380" height="2" fill="url(#topAccent)"/>

  <!-- Editorial Header Metadata -->
  <text x="42" y="34" class="mono-xs" fill="#64748B">01 / RED SQUARES · REAL 53-WEEK CONTRIBUTION MATRIX</text>
  <circle cx="964" cy="30" r="3.5" fill="#E11D48"/>
  <text x="976" y="34" class="mono-xs" fill="#94A3B8">LIVE GITHUB GRAPHQL · UAE 2027</text>
  <line x1="42" y1="46" x2="1158" y2="46" stroke="#161923" stroke-width="1"/>

  <!-- Kinetic Red Squares Wordmark -->
  {''.join(wordmark_rects)}

  <!-- Right Editorial Telemetry Panel -->
  <line x1="815" y1="64" x2="815" y2="146" stroke="#1B1F2C" stroke-width="1"/>
  <text x="842" y="80" class="mono-xs" fill="#FB7185">ANNUAL OUTPUT</text>
  <text x="842" y="108" class="stat-num">{total}</text>
  <text x="908" y="108" class="mono-xs" fill="#64748B">COMMITS</text>
  <text x="842" y="136" class="mono-xs" fill="#94A3B8">{active_days} ACTIVE DAYS · PEAK {peak["contributionCount"]} ({peak["date"]})</text>

  <text x="42" y="150" class="sans-sm">AI-Native Builder &amp; Workflow Automation Specialist  ·  Self-Hosted n8n  ·  MCP  ·  Coolify &amp; Cloudflare</text>
  <line x1="42" y1="166" x2="1158" y2="166" stroke="#161923" stroke-width="1"/>

  <!-- 53-Week Red Squares Contribution Heatmap -->
  {''.join(month_labels)}
  {''.join(grid_rects)}

  <!-- Footer Legend & Signature -->
  <text x="42" y="362" class="mono-xs" fill="#64748B">MOHAMMEDJABIR.ME  ·  AVAILABLE IMMEDIATELY (REMOTE / UAE RELOCATION)  ·  DUBAI MAR 2027</text>
  <text x="998" y="362" class="mono-xs" fill="#64748B">LESS</text>
  {legend_rects}
  <text x="1136" y="362" class="mono-xs" fill="#94A3B8">MORE</text>
</svg>'''


def build_commit_grid_cards(user: dict) -> str:
    cal = user["contributionsCollection"]["contributionCalendar"]
    total = cal["totalContributions"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    peak = max(days, key=lambda d: d["contributionCount"])["contributionCount"]
    repo_count = user["repositories"]["totalCount"]
    recent_12w = cal["weeks"][-12:]

    # Mini 12-week commit square strip inside Card 1
    mini_squares = []
    for wi, w in enumerate(recent_12w):
        for d in w["contributionDays"]:
            x = 42 + wi * 11
            y = 136 + d["weekday"] * 10
            fill = crimson_level(d["contributionCount"])
            mini_squares.append(
                f'<rect x="{x}" y="{y}" width="8" height="8" rx="1.8" fill="{fill}"/>'
            )

    # Card 3 skill matrix bars rendered as geometric commit squares (10 squares per row)
    skills = [
        ("n8n + AI Agents", 9, "#E11D48"),
        ("MCP & Webhooks", 9, "#FB7185"),
        ("Python (OOP/APIs)", 7, "#F43F5E"),
        ("HTML5 / CSS3", 8, "#E11D48"),
        ("Coolify & Cloudflare", 9, "#10B981"),
    ]
    skill_svg = []
    for idx, (label, filled, col) in enumerate(skills):
        sy = 78 + idx * 27
        skill_svg.append(f'<text x="844" y="{sy + 9}" class="mono-xs" fill="#CBD5E1">{escape(label)}</text>')
        for b in range(10):
            bx = 1018 + b * 13
            bfill = col if b < filled else "#181C27"
            skill_svg.append(f'<rect x="{bx}" y="{sy}" width="9" height="9" rx="2" fill="{bfill}"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="236" viewBox="0 0 1200 236" role="img" aria-label="Mohammed Jabir Commit Grid Modular Cards">
  <defs>
    <style>
      .mono-xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 10px; letter-spacing: 0.1em; }}
      .card-title {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 14px; font-weight: 600; fill: #F8FAFC; }}
      .kpi {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 28px; font-weight: 700; fill: #F8FAFC; }}
      .body {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 12px; fill: #94A3B8; }}
      .hi {{ fill: #E2E8F0; font-weight: 600; }}
      @keyframes cardIn {{
        0% {{ opacity: 0; transform: translateY(10px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
      }}
      .c1 {{ animation: cardIn 0.55s ease-out 0.05s both; }}
      .c2 {{ animation: cardIn 0.55s ease-out 0.20s both; }}
      .c3 {{ animation: cardIn 0.55s ease-out 0.35s both; }}
    </style>
  </defs>

  <rect width="1200" height="236" rx="14" fill="#08090C"/>

  <!-- CARD 01: COMMIT GRID VELOCITY -->
  <g class="c1">
    <rect x="16" y="14" width="376" height="208" rx="11" fill="#0D1017" stroke="#1E2230" stroke-width="1.2"/>
    <rect x="16" y="14" width="96" height="2.5" rx="1" fill="#E11D48"/>
    <text x="42" y="42" class="mono-xs" fill="#FB7185">01 / COMMIT GRID</text>
    <text x="42" y="64" class="card-title">Build Cadence &amp; Real Output</text>

    <text x="42" y="106" class="kpi">{total}</text>
    <text x="112" y="96" class="mono-xs" fill="#64748B">12M COMMITS</text>
    <text x="112" y="111" class="mono-xs" fill="#94A3B8">{active_days} ACTIVE DAYS</text>

    <text x="236" y="106" class="kpi">{repo_count}</text>
    <text x="278" y="96" class="mono-xs" fill="#64748B">PUBLIC REPOS</text>
    <text x="278" y="111" class="mono-xs" fill="#94A3B8">PEAK {peak}/DAY</text>

    <!-- 12-week live mini commit square heatmap -->
    {''.join(mini_squares)}
    <text x="184" y="162" class="mono-xs" fill="#64748B">LAST 12 WEEKS</text>
    <text x="184" y="180" class="mono-xs" fill="#10B981">● ZERO BOT COMMITS</text>
    <text x="184" y="198" class="mono-xs" fill="#94A3B8">100% REAL BUILDS</text>
  </g>

  <!-- CARD 02: LIVE UAE SYSTEMS & PROOF -->
  <g class="c2">
    <rect x="412" y="14" width="376" height="208" rx="11" fill="#0D1017" stroke="#1E2230" stroke-width="1.2"/>
    <rect x="412" y="14" width="96" height="2.5" rx="1" fill="#10B981"/>
    <text x="438" y="42" class="mono-xs" fill="#34D399">02 / LIVE UAE PROOF</text>
    <text x="438" y="64" class="card-title">Deployed Client &amp; Edge Systems</text>

    <rect x="438" y="80" width="8" height="8" rx="2" fill="#E11D48"/>
    <text x="456" y="88" class="body"><tspan class="hi">BitBond IT (Abu Dhabi):</tspan> bitbondit.com live</text>

    <rect x="438" y="108" width="8" height="8" rx="2" fill="#10B981"/>
    <text x="456" y="116" class="body"><tspan class="hi">Self-Hosted n8n:</tspan> Coolify VPS + MCP SSL</text>

    <rect x="438" y="136" width="8" height="8" rx="2" fill="#FB7185"/>
    <text x="456" y="144" class="body"><tspan class="hi">Tabby UAE MCP:</tspan> Open-source GCC BNPL</text>

    <rect x="438" y="164" width="8" height="8" rx="2" fill="#94A3B8"/>
    <text x="456" y="172" class="body"><tspan class="hi">AI-Assisted Builds:</tspan> CUBIX · Greenara · BillZen</text>

    <line x1="438" y1="190" x2="762" y2="190" stroke="#191D29" stroke-width="1"/>
    <text x="438" y="208" class="mono-xs" fill="#34D399">OPEN IMMEDIATELY · DUBAI / ABU DHABI READY</text>
  </g>

  <!-- CARD 03: CORE STACK MATRIX -->
  <g class="c3">
    <rect x="808" y="14" width="376" height="208" rx="11" fill="#0D1017" stroke="#1E2230" stroke-width="1.2"/>
    <rect x="808" y="14" width="96" height="2.5" rx="1" fill="#F8FAFC"/>
    <text x="844" y="42" class="mono-xs" fill="#94A3B8">03 / BUILDER MATRIX</text>
    <text x="844" y="62" class="card-title">Hands-On Automation &amp; Web Stack</text>
    {''.join(skill_svg)}
  </g>
</svg>'''


def build_activity_graph(user: dict) -> str:
    cal = user["contributionsCollection"]["contributionCalendar"]
    # Plot last 26 weeks (6 months) weekly contribution totals for ultra-clean spline rhythm
    weeks = cal["weeks"][-26:]
    weekly = []
    months_short = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    for w in weeks:
        days = w["contributionDays"]
        w_sum = sum(d["contributionCount"] for d in days)
        dt = days[0]["date"]
        lbl = f"{months_short[int(dt[5:7])]} {int(dt[8:10])}"
        weekly.append((dt, lbl, w_sum))

    max_val = max(x[2] for x in weekly) or 10
    # Nice rounded Y ceiling
    y_ceil = int(math.ceil(max_val / 20.0) * 20)
    if y_ceil < 20:
        y_ceil = 20

    plot_x0, plot_x1 = 68.0, 1144.0
    plot_y0, plot_y1 = 108.0, 246.0
    plot_w = plot_x1 - plot_x0
    plot_h = plot_y1 - plot_y0

    pts = []
    n = len(weekly)
    for i, (dt, lbl, val) in enumerate(weekly):
        px = plot_x0 + (i / (n - 1)) * plot_w
        py = plot_y1 - (val / y_ceil) * plot_h
        pts.append((px, py, dt, lbl, val))

    # Smooth Catmull-Rom -> Cubic Bezier path clamped inside [plot_y0, plot_y1]
    def smooth_path(points):
        d = [f"M {points[0][0]:.1f} {points[0][1]:.1f}"]
        for i in range(len(points) - 1):
            p0 = points[max(0, i - 1)]
            p1 = points[i]
            p2 = points[i + 1]
            p3 = points[min(len(points) - 1, i + 2)]
            c1x = p1[0] + (p2[0] - p0[0]) / 6.0
            c1y = max(plot_y0, min(plot_y1, p1[1] + (p2[1] - p0[1]) / 6.0))
            c2x = p2[0] - (p3[0] - p1[0]) / 6.0
            c2y = max(plot_y0, min(plot_y1, p2[1] - (p3[1] - p1[1]) / 6.0))
            d.append(f"C {c1x:.1f} {c1y:.1f}, {c2x:.1f} {c2y:.1f}, {p2[0]:.1f} {p2[1]:.1f}")
        return " ".join(d)

    line_d = smooth_path(pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f} {plot_y1:.1f} L {pts[0][0]:.1f} {plot_y1:.1f} Z"

    # Horizontal gridlines
    grid_lines = []
    for step_i in range(5):
        frac = step_i / 4.0
        gy = plot_y1 - frac * plot_h
        gval = int(round(y_ceil * frac))
        grid_lines.append(
            f'<line x1="{plot_x0}" y1="{gy:.1f}" x2="{plot_x1}" y2="{gy:.1f}" stroke="#171B26" stroke-width="1" stroke-dasharray="3 5"/>'
            f'<text x="{plot_x0 - 12}" y="{gy + 3.5:.1f}" text-anchor="end" class="mono-xs" fill="#475569">{gval}</text>'
        )

    # X axis labels every 5 weeks + clean final week (no overlap)
    x_labels = []
    label_indices = [0, 5, 10, 15, 20, len(pts) - 1]
    for i in label_indices:
        px, py, dt, lbl, val = pts[i]
        x_labels.append(
            f'<text x="{px:.1f}" y="{plot_y1 + 22}" text-anchor="middle" class="mono-xs" fill="#64748B">{lbl.upper()}</text>'
        )

    # Dots on active weeks + peak callout
    peak_pt = max(pts, key=lambda p: p[4])
    last_6m_total = sum(p[4] for p in pts)
    dots = []
    for px, py, dt, lbl, val in pts:
        if val > 0:
            is_peak = (dt == peak_pt[2])
            r = "5.5" if is_peak else "3.2"
            fill = "#FB7185" if is_peak else "#E11D48"
            ring = f'<circle cx="{px:.1f}" cy="{py:.1f}" r="11" fill="#E11D48" fill-opacity="0.18"/>' if is_peak else ""
            dots.append(
                f'{ring}<circle cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="{fill}" stroke="#08090C" stroke-width="1.6">'
                f'<title>Week of {dt}: {val} contributions</title></circle>'
            )

    # Peak label placement cleanly above peak halo
    pk_x = min(max(peak_pt[0], 160), 1020)
    pk_y = max(peak_pt[1] - 18, 86)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="296" viewBox="0 0 1200 296" role="img" aria-label="Mohammed Jabir 26-Week Contribution Activity Graph">
  <defs>
    <linearGradient id="areaGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E11D48" stop-opacity="0.34"/>
      <stop offset="65%" stop-color="#E11D48" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#08090C" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="lineGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#9F1239"/>
      <stop offset="50%" stop-color="#F43F5E"/>
      <stop offset="100%" stop-color="#10B981"/>
    </linearGradient>
    <filter id="lineGlow" x="-5%" y="-25%" width="110%" height="150%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .mono-xs {{ font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace; font-size: 10px; letter-spacing: 0.1em; }}
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; font-size: 16px; font-weight: 600; fill: #F8FAFC; }}
      @keyframes drawLine {{
        0% {{ stroke-dashoffset: 1800; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes fadeArea {{
        0% {{ opacity: 0; }}
        100% {{ opacity: 1; }}
      }}
      .spline {{ stroke-dasharray: 1800; stroke-dashoffset: 1800; animation: drawLine 1.8s cubic-bezier(0.22, 1, 0.36, 1) 0.15s forwards; }}
      .area {{ opacity: 0; animation: fadeArea 1.2s ease-out 0.4s forwards; }}
    </style>
  </defs>

  <rect width="1200" height="296" rx="14" fill="#08090C"/>
  <rect x="0.75" y="0.75" width="1198.5" height="294.5" rx="13.5" fill="none" stroke="#1E2230" stroke-width="1.2"/>

  <!-- Header -->
  <text x="42" y="34" class="mono-xs" fill="#FB7185">02 / ACTIVITY GRAPH · 26-WEEK COMMIT VELOCITY</text>
  <text x="42" y="58" class="title">Real Shipping Momentum — {last_6m_total} Contributions (Last 6 Months)</text>

  <!-- Right Peak Pill -->
  <rect x="888" y="24" width="270" height="28" rx="14" fill="#131620" stroke="#2D1520" stroke-width="1"/>
  <circle cx="905" cy="38" r="3.5" fill="#FB7185"/>
  <text x="918" y="42" class="mono-xs" fill="#E2E8F0">PEAK WEEK: {peak_pt[4]} COMMITS ({peak_pt[3].upper()})</text>

  <!-- Gridlines -->
  {''.join(grid_lines)}

  <!-- Area + Animated Spline -->
  <path d="{area_d}" fill="url(#areaGrad)" class="area"/>
  <path d="{line_d}" fill="none" stroke="url(#lineGrad)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" filter="url(#lineGlow)" class="spline"/>

  <!-- Peak Callout & Data Points -->
  {''.join(dots)}
  <text x="{pk_x:.1f}" y="{pk_y:.1f}" text-anchor="middle" class="mono-xs" fill="#FDA4AF">{peak_pt[4]} COMMITS</text>

  <!-- X-Axis Labels -->
  {''.join(x_labels)}
</svg>'''


def main():
    arg_path = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    user = load_github_data(arg_path)
    outputs = {
        ASSETS / "red-squares-matrix.svg": build_red_squares_matrix(user),
        ASSETS / "commit-grid-cards.svg": build_commit_grid_cards(user),
        ASSETS / "activity-graph.svg": build_activity_graph(user),
    }
    import xml.etree.ElementTree as ET
    for path, svg in outputs.items():
        ET.fromstring(svg.encode("utf-8"))  # Strict XML validation!
        path.write_text(svg, encoding="utf-8")
        print(f"[VALID XML SVG] {path.name}: {len(svg.encode('utf-8')):,} bytes")


if __name__ == "__main__":
    main()
