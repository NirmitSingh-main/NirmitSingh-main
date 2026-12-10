"""Dynamically update local GitHub telemetry SVGs using public GitHub data.

Uses only the Python standard library (no external dependencies).
"""

from __future__ import annotations

import datetime
import json
import math
import os
import random
import re
import urllib.request
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USERNAME = os.environ.get("GITHUB_USERNAME", "NirmitSingh-main")
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def http_get(url: str) -> str:
    headers = {"User-Agent": "NirmitSingh-Profile-Telemetry/1.0"}
    if TOKEN and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {TOKEN}"
        headers["Accept"] = "application/vnd.github+json"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_contributions(username: str):
    html = http_get(f"https://github.com/users/{username}/contributions")

    # Parse (id, date, level) across attribute orders
    td_tags = re.findall(r"<td\b[^>]*data-date=[^>]*>", html)
    id_to_date: dict[str, str] = {}
    days: list[tuple[str, str]] = []
    for tag in td_tags:
        d_m = re.search(r'data-date="([^"]+)"', tag)
        l_m = re.search(r'data-level="(\d+)"', tag)
        i_m = re.search(r'id="(contribution-day-component-[^"]+)"', tag)
        if d_m and l_m:
            days.append((d_m.group(1), l_m.group(1)))
            if i_m:
                id_to_date[i_m.group(1)] = d_m.group(1)

    days = sorted(set(days), key=lambda x: x[0])

    # Parse tooltip counts per day
    tooltips = re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>([^<]+)<', html)
    monthly: dict[str, int] = defaultdict(int)
    tooltip_total = 0
    for cid, tip in tooltips:
        dt = id_to_date.get(cid)
        if not dt:
            continue
        m = re.match(r"(\d+)\s+contribution", tip.strip())
        cnt = int(m.group(1)) if m else 0
        monthly[dt[:7]] += cnt
        tooltip_total += cnt

    hdr_m = re.search(r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year", html)
    total_contribs = int(hdr_m.group(1).replace(",", "")) if hdr_m else tooltip_total
    active_days = sum(1 for _, lvl in days if lvl != "0")
    return days, monthly, total_contribs, active_days


def fetch_repo_telemetry(username: str):
    user = json.loads(http_get(f"https://api.github.com/users/{username}"))
    repos = json.loads(http_get(f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated"))

    repo_map = {r["name"]: r for r in repos}
    lang_bytes: dict[str, int] = defaultdict(int)
    for r in repos:
        if r.get("fork"):
            continue
        try:
            langs = json.loads(http_get(r["languages_url"]))
            for k, v in langs.items():
                lang_bytes[k] += int(v)
        except Exception:
            if r.get("language"):
                lang_bytes[r["language"]] += int(r.get("size", 0)) * 1024

    return user, repo_map, lang_bytes


def starfield(seed: int, w: int, h: int, count: int = 28, exclude_rects=None) -> str:
    rng = random.Random(seed)
    exclude_rects = exclude_rects or []
    out = []
    for _ in range(count):
        x = rng.uniform(10, w - 10)
        y = rng.uniform(10, h - 10)
        if any(rx <= x <= rx + rw and ry <= y <= ry + rh for (rx, ry, rw, rh) in exclude_rects):
            continue
        r = rng.choice([0.55, 0.85, 1.15, 1.35])
        op = round(rng.uniform(0.18, 0.72), 2)
        col = rng.choice(["#F8FAFC", "#FFF3D6", "#F5C26B", "#BAE6FD"])
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" fill-opacity="{op}"/>')
    return "\n    ".join(out)


def panel_shell(W: int, H: int, accent: str, code: str, title: str, seed: int) -> str:
    stars = starfield(seed, W, H, count=28, exclude_rects=[(14, 14, W - 28, H - 28)])
    return f'''<defs>
    <linearGradient id="pbg_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05070C"/>
      <stop offset="100%" stop-color="#090E18"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="url(#pbg_{seed})" stroke="#1A2230" stroke-width="1.3"/>
  <g>{stars}</g>
  <rect x="1" y="12" width="3.5" height="28" rx="1.75" fill="{accent}"/>
  <path d="M {W-19} 9 L {W-9} 9 L {W-9} 19" fill="none" stroke="{accent}" stroke-width="1.1" stroke-opacity="0.6"/>
  <text x="18" y="25" fill="{accent}" font-family="Consolas, monospace" font-size="9.5" font-weight="700" letter-spacing="0.8">{code}</text>
  <text x="18" y="42" fill="#F8FAFC" font-family="'Segoe UI', Arial, sans-serif" font-size="14" font-weight="700">{title}</text>
  <line x1="18" y1="51" x2="{W-18}" y2="51" stroke="#1A2230" stroke-width="1"/>'''


def metric_brackets(x: int, y: int, w: int, h: int, label: str, value: str, sub: str, col: str = "#7DD3FC") -> str:
    s = 6
    return f'''
  <g>
    <path d="M {x} {y+s} L {x} {y} L {x+s} {y}" fill="none" stroke="#334155" stroke-width="1"/>
    <path d="M {x+w-s} {y} L {x+w} {y} L {x+w} {y+s}" fill="none" stroke="#334155" stroke-width="1"/>
    <path d="M {x} {y+h-s} L {x} {y+h} L {x+s} {y+h}" fill="none" stroke="#334155" stroke-width="1"/>
    <path d="M {x+w-s} {y+h} L {x+w} {y+h} L {x+w} {y+h-s}" fill="none" stroke="#334155" stroke-width="1"/>
    <text x="{x+9}" y="{y+14}" fill="#64748B" font-family="Consolas, monospace" font-size="8">{label}</text>
    <text x="{x+9}" y="{y+34}" fill="{col}" font-family="'Segoe UI', Arial, sans-serif" font-size="18" font-weight="700">{value}</text>
    <text x="{x+9}" y="{y+46}" fill="#94A3B8" font-family="Consolas, monospace" font-size="8">{sub}</text>
  </g>'''


def write_contribution_pulse(days, monthly, total_contribs: int, active_days: int, today: datetime.date):
    W, H = 440, 226
    month_abbr = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    # Build trailing 12 calendar months ending at today's month
    trailing_keys = []
    y, m = today.year, today.month
    for _ in range(12):
        trailing_keys.append(f"{y:04d}-{m:02d}")
        m -= 1
        if m == 0:
            m = 12
            y -= 1
    trailing_keys.reverse()

    months_12 = [(month_abbr[int(k[5:7]) - 1], monthly.get(k, 0), k) for k in trailing_keys]
    peak_lbl, peak_val, peak_key = max(months_12, key=lambda t: t[1])
    peak_yr = peak_key[:4]
    cur_month_val = months_12[-1][1]
    cur_month_lbl = months_12[-1][0]
    prev_month_val = months_12[-2][1]
    prev_month_lbl = months_12[-2][0]

    cx, cy, max_r = 104, 130, 56
    max_v = float(max(1, peak_val))
    rings = [
        f'<circle cx="{cx}" cy="{cy}" r="{max_r*frac:.1f}" fill="none" stroke="#1E293B" stroke-width="0.8"/>'
        for frac in (0.33, 0.66, 1.0)
    ]
    spokes, poly_pts, dots = [], [], []
    for i, (lbl, val, _) in enumerate(months_12):
        ang = math.radians(-90 + i * 30)
        sx, sy = cx + max_r * math.cos(ang), cy + max_r * math.sin(ang)
        lx, ly = cx + (max_r + 13) * math.cos(ang), cy + (max_r + 13) * math.sin(ang)
        spokes.append(f'<line x1="{cx}" y1="{cy}" x2="{sx:.1f}" y2="{sy:.1f}" stroke="#1E293B" stroke-width="0.7"/>')
        lcol = "#F5B95E" if (lbl == peak_lbl and val == peak_val and peak_val > 0) else "#64748B"
        spokes.append(
            f'<text x="{lx:.1f}" y="{ly+3:.1f}" text-anchor="middle" fill="{lcol}" font-family="Consolas, monospace" font-size="7.5">{lbl}</text>'
        )
        r = max(5.0, (val / max_v) * max_r) if val > 0 else 4.0
        px, py = cx + r * math.cos(ang), cy + r * math.sin(ang)
        poly_pts.append(f"{px:.1f},{py:.1f}")
        if val >= max(10, peak_val * 0.4):
            dots.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.5" fill="#F5B95E"/>')

    b1 = metric_brackets(206, 68, 102, 54, "DISTANCE", f"{total_contribs:,}", "CONTRIBS · 12 MO", "#F8FAFC")
    b2 = metric_brackets(318, 68, 102, 54, "TIME IN ORBIT", str(active_days), "ACTIVE DAYS", "#7DD3FC")
    b3 = metric_brackets(206, 132, 102, 54, "PEAK BURN", str(peak_val), f"{peak_lbl} {peak_yr}", "#F5B95E")
    b4 = metric_brackets(318, 132, 102, 54, f"{prev_month_lbl}/{cur_month_lbl}", str(prev_month_val + cur_month_val), "RECENT 2 MO", "#BAE6FD")

    start_lbl = f"{month_abbr[int(trailing_keys[0][5:7])-1]} {trailing_keys[0][:4]}"
    end_lbl = f"{month_abbr[int(trailing_keys[-1][5:7])-1]} {trailing_keys[-1][:4]}"

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Telemetry Panel 1: 12-Month Radar Activity Profile — {total_contribs} contributions across {active_days} active days">
  {panel_shell(W, H, "#7DD3FC", "TELEMETRY 01 // ORBITAL RADAR", "Contribution Telemetry", 501)}
  <text x="422" y="42" text-anchor="end" fill="#7DD3FC" font-family="Consolas, monospace" font-size="10.5" font-weight="700">{start_lbl} &#x2013; {end_lbl}</text>
  {"".join(rings)}
  {"".join(spokes)}
  <polygon points="{' '.join(poly_pts)}" fill="#7DD3FC" fill-opacity="0.16" stroke="#7DD3FC" stroke-width="1.6" stroke-linejoin="round"/>
  {"".join(dots)}
  {b1}{b2}{b3}{b4}
  <text x="20" y="208" fill="#64748B" font-family="Consolas, monospace" font-size="8.5">AUTO-UPDATED FROM GITHUB PUBLIC CONTRIBUTIONS · {today.isoformat()}</text>
</svg>'''
    with open(os.path.join(ROOT, "assets", "telemetry", "contribution-pulse.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def fmt_bytes(b: int) -> str:
    if b >= 1_000_000:
        return f"{b / 1_000_000:.2f} MB"
    return f"{b / 1_000:.1f} KB"


def write_language_spectrum(lang_bytes: dict[str, int]):
    W, H = 440, 226
    total = max(1, sum(lang_bytes.values()))
    web_b = sum(lang_bytes.get(k, 0) for k in ("HTML", "CSS", "JavaScript"))
    py_b = lang_bytes.get("Python", 0)
    ts_b = lang_bytes.get("TypeScript", 0)
    other_b = max(0, total - py_b - ts_b - web_b)

    groups = [
        ("Python", py_b, "#F5B95E"),
        ("TypeScript", ts_b, "#7DD3FC"),
        ("HTML/CSS/JS", web_b, "#E2E8F0"),
        ("SQL &amp; Other", other_b, "#64748B"),
    ]
    C = 2 * math.pi * 44
    arcs, rows, offset = [], [], 0.0
    for idx, (name, b, col) in enumerate(groups):
        pct = (b / total) * 100.0
        dash = C * pct / 100.0
        arcs.append(
            f'<circle cx="84" cy="128" r="44" fill="none" stroke="{col}" stroke-width="11" '
            f'stroke-dasharray="{dash:.2f} {C:.2f}" stroke-dashoffset="{-offset:.2f}" transform="rotate(-90 84 128)"/>'
        )
        offset += dash
        ry = 78 + idx * 29
        bw = max(3.0, round(pct / 100.0 * 140.0, 1))
        rows.append(f'''
    <circle cx="164" cy="{ry}" r="4" fill="{col}"/>
    <text x="175" y="{ry+4}" fill="#E2E8F0" font-family="'Segoe UI', Arial, sans-serif" font-size="11.5" font-weight="600">{name}</text>
    <text x="420" y="{ry+4}" text-anchor="end" fill="#94A3B8" font-family="Consolas, monospace" font-size="10">{pct:.1f}% · {fmt_bytes(b)}</text>
    <rect x="175" y="{ry+9}" width="245" height="4" rx="2" fill="#0B101B"/>
    <rect x="175" y="{ry+9}" width="{bw*1.75:.1f}" height="4" rx="2" fill="{col}"/>''')

    mb_val = f"{total / 1_000_000:.2f}"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Telemetry Panel 2: Original Repository Language Distribution ({mb_val} MB non-fork)">
  {panel_shell(W, H, "#F5B95E", "TELEMETRY 02 // SPECTRAL COMPOSITION", "Language Distribution", 502)}
  <text x="422" y="42" text-anchor="end" fill="#FDE68A" font-family="Consolas, monospace" font-size="10.5" font-weight="700">{mb_val} MB NON-FORK</text>
  <circle cx="84" cy="128" r="44" fill="none" stroke="#0B101B" stroke-width="11"/>
  {"".join(arcs)}
  <text x="84" y="125" text-anchor="middle" fill="#F8FAFC" font-family="Consolas, monospace" font-size="13" font-weight="700">{mb_val}</text>
  <text x="84" y="140" text-anchor="middle" fill="#64748B" font-family="Consolas, monospace" font-size="8.5">MB SOURCE</text>
  {"".join(rows)}
  <text x="20" y="208" fill="#64748B" font-family="Consolas, monospace" font-size="8.5">VERIFIED ORIGINAL REPOS ONLY (EXCLUDES FORKED CODEBASES)</text>
</svg>'''
    with open(os.path.join(ROOT, "assets", "telemetry", "language-spectrum.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def write_repo_highlights(public_repos: int, repo_map: dict):
    W, H = 440, 226
    syn_forks = repo_map.get("SYNAPS", {}).get("forks_count", 4)
    syn_kb = repo_map.get("SYNAPS", {}).get("size", 939125)
    syn_lbl = f"{syn_forks} FORKS · {syn_kb // 1024} MB" if syn_kb >= 1024 else f"{syn_forks} FORKS · {syn_kb} KB"

    con_stars = repo_map.get("CONFLUX-", {}).get("stargazers_count", 0)
    con_lbl = f"{con_stars}★ · 5 MODALITIES" if con_stars > 0 else "5 MODALITIES · RAG"

    iqoo_lang = repo_map.get("IQOO-hackathon", {}).get("language") or "Kotlin"
    ast_lang = repo_map.get("AstroG", {}).get("language") or "Python"

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Telemetry Panel 3: Repository Highlights across {public_repos} public repositories">
  {panel_shell(W, H, "#7DD3FC", "TELEMETRY 03 // PAYLOAD INDEX", "Repository Highlights", 503)}
  <text x="422" y="42" text-anchor="end" fill="#7DD3FC" font-family="Consolas, monospace" font-size="10.5" font-weight="700">{public_repos} PUBLIC REPOS</text>
  <g transform="translate(18, 64)" font-family="Consolas, monospace">
    <rect width="404" height="27" rx="5" fill="#070B12" stroke="#1A2230"/>
    <circle cx="14" cy="13.5" r="3.2" fill="#7DD3FC"/>
    <text x="26" y="17.5" fill="#F8FAFC" font-size="10.5" font-weight="700">SYNAPS</text>
    <text x="144" y="17.5" fill="#94A3B8" font-size="9.5">Python / TS · DSP + AI</text>
    <text x="392" y="17.5" text-anchor="end" fill="#7DD3FC" font-size="9.5">{syn_lbl}</text>

    <rect y="33" width="404" height="27" rx="5" fill="#070B12" stroke="#1A2230"/>
    <circle cx="14" cy="46.5" r="3.2" fill="#F5B95E"/>
    <text x="26" y="50.5" fill="#F8FAFC" font-size="10.5" font-weight="700">CONFLUX-</text>
    <text x="144" y="50.5" fill="#94A3B8" font-size="9.5">TS / Python · Space AI</text>
    <text x="392" y="50.5" text-anchor="end" fill="#FDE68A" font-size="9.5">{con_lbl}</text>

    <rect y="66" width="404" height="27" rx="5" fill="#070B12" stroke="#1A2230"/>
    <circle cx="14" cy="79.5" r="3.2" fill="#7DD3FC"/>
    <text x="26" y="83.5" fill="#F8FAFC" font-size="10.5" font-weight="700">IQOO-hackathon</text>
    <text x="144" y="83.5" fill="#94A3B8" font-size="9.5">{iqoo_lang} · On-Device AI</text>
    <text x="392" y="83.5" text-anchor="end" fill="#BAE6FD" font-size="9.5">TFLITE · CAMERAX</text>

    <rect y="99" width="404" height="27" rx="5" fill="#070B12" stroke="#1A2230"/>
    <circle cx="14" cy="112.5" r="3.2" fill="#F5B95E"/>
    <text x="26" y="116.5" fill="#F8FAFC" font-size="10.5" font-weight="700">AstroG</text>
    <text x="144" y="116.5" fill="#94A3B8" font-size="9.5">{ast_lang} / OpenCV · NEO</text>
    <text x="392" y="116.5" text-anchor="end" fill="#FDE68A" font-size="9.5">NASA NEO · CANVAS</text>
  </g>
  <text x="20" y="208" fill="#64748B" font-family="Consolas, monospace" font-size="8.5">+ ONGOING RESEARCH: XENON-QAI · audio-deepfake · ai-renewable-grid</text>
</svg>'''
    with open(os.path.join(ROOT, "assets", "telemetry", "repo-highlights.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def write_activity_calendar(days, active_days: int, today: datetime.date):
    W, H = 440, 226
    level_colors = {
        "0": "#0B101B",
        "1": "#172A45",
        "2": "#38BDF8",
        "3": "#7DD3FC",
        "4": "#F5B95E",
    }
    first_dt = datetime.date.fromisoformat(days[0][0])
    last_dt = datetime.date.fromisoformat(days[-1][0])

    def sun_row(d: datetime.date) -> int:
        return (d.weekday() + 1) % 7

    first_sunday = first_dt - datetime.timedelta(days=sun_row(first_dt))
    cells_svg = []
    for dstr, lvl in days:
        dt = datetime.date.fromisoformat(dstr)
        week_idx = (dt - first_sunday).days // 7
        row_idx = sun_row(dt)
        if 0 <= week_idx < 54:
            cx = 22 + week_idx * 7.4
            cy = 76 + row_idx * 12.5
            col = level_colors.get(str(lvl), "#0B101B")
            cells_svg.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="5.8" height="9.5" rx="1.4" fill="{col}"/>')

    month_abbr = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    start_lbl = f"{month_abbr[first_dt.month-1]} {first_dt.year}"
    mid_dt = first_dt + datetime.timedelta(days=(last_dt - first_dt).days // 2)
    mid_lbl = f"{month_abbr[mid_dt.month-1]} {mid_dt.year}"
    end_lbl = f"{month_abbr[last_dt.month-1]} {last_dt.year}"

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Telemetry Panel 4: Contribution Calendar Heatmap ({len(days)} days, {active_days} active days)">
  {panel_shell(W, H, "#F5B95E", "TELEMETRY 04 // ACTIVITY MATRIX", f"Contribution Calendar ({len(days)} Days)", 504)}
  <text x="422" y="42" text-anchor="end" fill="#FDE68A" font-family="Consolas, monospace" font-size="10.5" font-weight="700">{active_days} ACTIVE DAYS</text>
  <text x="22" y="68" fill="#64748B" font-family="Consolas, monospace" font-size="8.5">{start_lbl}</text>
  <text x="220" y="68" text-anchor="middle" fill="#64748B" font-family="Consolas, monospace" font-size="8.5">{mid_lbl}</text>
  <text x="418" y="68" text-anchor="end" fill="#64748B" font-family="Consolas, monospace" font-size="8.5">{end_lbl}</text>
  <g>{"".join(cells_svg)}</g>
  <text x="20" y="208" fill="#64748B" font-family="Consolas, monospace" font-size="8.5">LESS</text>
    <rect x="48" y="200" width="9" height="9" rx="1.8" fill="#0B101B"/>
    <rect x="60" y="200" width="9" height="9" rx="1.8" fill="#172A45"/>
    <rect x="72" y="200" width="9" height="9" rx="1.8" fill="#38BDF8"/>
    <rect x="84" y="200" width="9" height="9" rx="1.8" fill="#7DD3FC"/>
    <rect x="96" y="200" width="9" height="9" rx="1.8" fill="#F5B95E"/>
  <text x="112" y="208" fill="#64748B" font-family="Consolas, monospace" font-size="8.5">MORE  ·  SYNCED {today.isoformat()}</text>
</svg>'''
    with open(os.path.join(ROOT, "assets", "telemetry", "activity-calendar.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def update_banner_and_header_metrics(total_contribs: int, active_days: int, public_repos: int, today: datetime.date):
    hdr_path = os.path.join(ROOT, "assets", "header.svg")
    with open(hdr_path, "r", encoding="utf-8") as f:
        hdr = f.read()
    hdr = re.sub(
        r"[\d,]+\s+CONTRIBUTIONS\s+·\s+\d+\s+ACTIVE DAYS\s+·\s+\d+\s+PUBLIC REPOSITORIES",
        f"{total_contribs:,} CONTRIBUTIONS  ·  {active_days} ACTIVE DAYS  ·  {public_repos} PUBLIC REPOSITORIES",
        hdr,
    )
    with open(hdr_path, "w", encoding="utf-8") as f:
        f.write(hdr)

    sec_path = os.path.join(ROOT, "assets", "sections", "telemetry.svg")
    with open(sec_path, "r", encoding="utf-8") as f:
        sec = f.read()
    sec = re.sub(
        r"(VERIFIED SNAPSHOT|AUTO-SYNCED)\s+·\s+[^<]+",
        f"AUTO-SYNCED · {today.isoformat()}",
        sec,
    )
    with open(sec_path, "w", encoding="utf-8") as f:
        f.write(sec)


def main():
    today = datetime.date.today()
    days, monthly, total_contribs, active_days = fetch_contributions(USERNAME)

    write_contribution_pulse(days, monthly, total_contribs, active_days, today)
    write_activity_calendar(days, active_days, today)

    public_repos = None
    try:
        user, repo_map, lang_bytes = fetch_repo_telemetry(USERNAME)
        public_repos = int(user.get("public_repos", len(repo_map)))
        write_language_spectrum(lang_bytes)
        write_repo_highlights(public_repos, repo_map)
    except Exception as exc:
        print(f"Skipping repo API panels (no token or rate-limited): {exc}")
        # Read current public_repos count from existing header.svg if available
        hdr_path = os.path.join(ROOT, "assets", "header.svg")
        if os.path.isfile(hdr_path):
            m = re.search(r"(\d+)\s+PUBLIC REPOSITORIES", open(hdr_path, encoding="utf-8").read())
            if m:
                public_repos = int(m.group(1))

    if public_repos is None:
        public_repos = 19

    update_banner_and_header_metrics(total_contribs, active_days, public_repos, today)
    print(f"Telemetry SVGs updated for {USERNAME} on {today.isoformat()} ({total_contribs} contribs, {active_days} active days, {public_repos} repos).")


if __name__ == "__main__":
    main()
