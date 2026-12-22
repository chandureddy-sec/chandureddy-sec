#!/usr/bin/env python3
"""Generate light & dark theme-adaptive SVGs and live activity markdown
for the chandureddy-sec GitHub profile README.

Uses ONLY public GitHub API data (never reads or exposes private repositories)
and requires only Python's standard library.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import subprocess
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("PROFILE_USERNAME", "chandureddy-sec")
REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "assets" / "generated"
README_PATH = REPO_ROOT / "README.md"

FONT_SANS = "'Onest', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'IBM Plex Mono', 'Cascadia Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES: dict[str, dict[str, Any]] = {
    "light": {
        "bg": "#E8E4E0",
        "card": "#F4F1EE",
        "card_alt": "#EBE6E2",
        "border": "#CFC6C1",
        "border_soft": "#DDD6D1",
        "ink": "#1A1818",
        "steel": "#5E5252",
        "muted": "#7A6E6E",
        "track": "#DDD6D1",
        "accent": "#B3261E",
        "accent_soft": "#F2DBD8",
        "accent_ink": "#FFFFFF",
        "live": "#2E8B57",
        "live_soft": "#D9ECE0",
        "node_bg": "#E5DFDA",
        "heat": ["#E2DBD6", "#DFB6B1", "#D07C75", "#C04B42", "#8F1D17"],
    },
    "dark": {
        "bg": "#141212",
        "card": "#1D1A1A",
        "card_alt": "#242020",
        "border": "#3A3333",
        "border_soft": "#2E2828",
        "ink": "#EFEBE8",
        "steel": "#B8ADAD",
        "muted": "#8C8080",
        "track": "#2B2626",
        "accent": "#E04F45",
        "accent_soft": "#381D1B",
        "accent_ink": "#141212",
        "live": "#3FB950",
        "live_soft": "#193020",
        "node_bg": "#292424",
        "heat": ["#262222", "#522320", "#82312B", "#B83E35", "#E04F45"],
    },
}

LANG_COLORS: dict[str, str] = {
    "Python": "#3572A5",
    "Go": "#00ADD8",
    "TypeScript": "#3178C6",
    "JavaScript": "#D9B62B",
    "HTML": "#D84B28",
    "CSS": "#6B4E9B",
    "PowerShell": "#3E6FB0",
    "Shell": "#4E9A4E",
    "Dockerfile": "#386475",
    "Makefile": "#527B30",
    "Batchfile": "#7A8233",
    "Mako": "#7E858D",
}

PROJECT_META: dict[str, dict[str, str]] = {
    "argus": {
        "title": "Argus",
        "badge": "FLAGSHIP",
        "subtitle": "Attack-surface recon & threat intel",
        "line1": "Self-hosted platform uniting ReconX (Go) and ThreatLens",
        "line2": "(FastAPI) with a React/TS console, 12+ feeds & TLP/2FA.",
        "tags": "Go · Python · TypeScript · Docker",
    },
    "Network-Traffic-Filtering-Intrusion-Detection-System-NTF-IDS-": {
        "title": "NTF-IDS",
        "badge": "MIT · LAB",
        "subtitle": "Network intrusion detection prototypes",
        "line1": "Three Python experiments: Scapy + Random Forest (Flask),",
        "line2": "LSTM + Gemini (Streamlit), and PyTorch LSTM-DQN agent.",
        "tags": "Python · Scapy · scikit-learn · PyTorch",
    },
    "chandureddy-sec.github.io": {
        "title": "Portfolio Site",
        "badge": "LIVE SITE",
        "subtitle": "chandureddy-sec.github.io",
        "line1": "One static warm-stone page with self-hosted Onest fonts,",
        "line2": "zero trackers, dark/light toggle, and a downloadable PDF.",
        "tags": "HTML · CSS · Zero Trackers",
    },
}


def get_token() -> str | None:
    for var in ("GITHUB_TOKEN", "GH_TOKEN"):
        val = os.environ.get(var, "").strip()
        if val:
            return val
    try:
        tok = subprocess.check_output(
            ["gh", "auth", "token"], text=True, stderr=subprocess.DEVNULL
        ).strip()
        return tok or None
    except Exception:
        return None


TOKEN = get_token()


def api_request(url: str, payload: dict[str, Any] | None = None) -> tuple[Any, dict[str, str]]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-generator",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        raw = resp.read().decode("utf-8")
        resp_headers = {k.lower(): v for k, v in resp.headers.items()}
        return json.loads(raw), resp_headers


def rest_get(path: str) -> tuple[Any, dict[str, str]]:
    return api_request(f"https://api.github.com/{path.lstrip('/')}")


def graphql_query(query: str, variables: dict[str, Any]) -> dict[str, Any]:
    res, _ = api_request(
        "https://api.github.com/graphql",
        {"query": query, "variables": variables},
    )
    if "errors" in res:
        raise RuntimeError(f"GraphQL errors: {res['errors']}")
    return res["data"]


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def trunc(text: str, max_len: int) -> str:
    text = " ".join(text.split())
    if len(text) <= max_len:
        return text
    return text[: max_len - 1].rstrip() + "…"


def fmt_bytes(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f} MB"
    if n >= 1_000:
        return f"{n / 1_000:.0f} KB"
    return f"{n} B"


def count_commits(repo_name: str, default_branch: str) -> int:
    try:
        _, headers = rest_get(
            f"repos/{USERNAME}/{repo_name}/commits?sha={default_branch}&per_page=1"
        )
        link = headers.get("link", "")
        m = re.search(r'[?&]page=(\d+)>;\s*rel="last"', link)
        if m:
            return int(m.group(1))
        items, _ = rest_get(
            f"repos/{USERNAME}/{repo_name}/commits?sha={default_branch}&per_page=100"
        )
        return len(items) if isinstance(items, list) else 0
    except Exception:
        return 0


def short_repo(name: str) -> str:
    if name == "Network-Traffic-Filtering-Intrusion-Detection-System-NTF-IDS-":
        return "NTF-IDS"
    if name == "chandureddy-sec.github.io":
        return "portfolio"
    if name == USERNAME:
        return "profile"
    return name


def calc_streaks(days: list[dict[str, Any]]) -> tuple[int, int]:
    """Return (longest_streak, active_days) from sorted contribution day list."""
    longest = 0
    cur = 0
    active = 0
    for d in days:
        if d["contributionCount"] > 0:
            active += 1
            cur += 1
            if cur > longest:
                longest = cur
        else:
            cur = 0
    return longest, active


def heat_level(count: int) -> int:
    if count <= 0:
        return 0
    if count <= 2:
        return 1
    if count <= 5:
        return 2
    if count <= 10:
        return 3
    return 4


@dataclass
class ProfileData:
    updated_date: str
    updated_iso: str
    public_repos: int
    followers: int
    total_contributions: int
    total_public_commits: int
    total_prs: int
    active_days: int
    longest_streak: int
    weeks: list[dict[str, Any]]
    languages: list[tuple[str, int]]
    total_lang_bytes: int
    repos: dict[str, dict[str, Any]]
    recent_commits: list[dict[str, str]]


def collect_data() -> ProfileData:
    now_utc = dt.datetime.now(dt.timezone.utc)
    user, _ = rest_get(f"users/{USERNAME}")
    raw_repos, _ = rest_get(f"users/{USERNAME}/repos?per_page=100&sort=pushed")

    # Strictly public, non-fork owned repositories
    pub_repos = [
        r for r in raw_repos if not r.get("private", False) and not r.get("fork", False)
    ]

    lang_totals: dict[str, int] = {}
    repo_info: dict[str, dict[str, Any]] = {}
    all_commits: list[dict[str, str]] = []
    total_public_commits = 0

    for r in pub_repos:
        name = r["name"]
        branch = r.get("default_branch") or "main"
        commits_n = count_commits(name, branch)
        total_public_commits += commits_n

        langs, _ = rest_get(f"repos/{USERNAME}/{name}/languages")
        for lang, size in langs.items():
            lang_totals[lang] = lang_totals.get(lang, 0) + int(size)

        repo_info[name] = {
            "name": name,
            "description": r.get("description") or "",
            "url": r.get("html_url") or f"https://github.com/{USERNAME}/{name}",
            "pushed_at": (r.get("pushed_at") or "")[:10],
            "stars": int(r.get("stargazers_count") or 0),
            "forks": int(r.get("forks_count") or 0),
            "commits": commits_n,
            "languages": langs,
            "license": (r.get("license") or {}).get("spdx_id") or "",
            "default_branch": branch,
        }

        try:
            recent, _ = rest_get(
                f"repos/{USERNAME}/{name}/commits?sha={branch}&per_page=8"
            )
            for c in recent:
                msg = (c.get("commit", {}).get("message") or "").splitlines()[0].strip()
                date_str = (c.get("commit", {}).get("author", {}).get("date") or "")
                sha = c.get("sha") or ""
                all_commits.append(
                    {
                        "repo": name,
                        "repo_short": short_repo(name),
                        "date": date_str[:10],
                        "ts": date_str,
                        "sha": sha[:7],
                        "url": c.get("html_url") or f"https://github.com/{USERNAME}/{name}",
                        "message": msg,
                    }
                )
        except Exception:
            pass

    all_commits.sort(key=lambda x: x["ts"], reverse=True)
    # Deduplicate automated profile-refresh commits so real code work shines
    filtered_commits = [
        c
        for c in all_commits
        if not c["message"].lower().startswith("chore(profile): refresh live")
    ]
    recent_commits = (filtered_commits or all_commits)[:7]

    # Contribution calendar (public only via user() query)
    weeks: list[dict[str, Any]] = []
    total_contributions = total_public_commits
    total_prs = 0
    if TOKEN:
        try:
            gql = graphql_query(
                """
                query($login: String!) {
                  user(login: $login) {
                    contributionsCollection {
                      totalCommitContributions
                      totalPullRequestContributions
                      contributionCalendar {
                        totalContributions
                        weeks {
                          contributionDays {
                            date
                            contributionCount
                            weekday
                          }
                        }
                      }
                    }
                  }
                }
                """,
                {"login": USERNAME},
            )
            cc = gql["user"]["contributionsCollection"]
            weeks = cc["contributionCalendar"]["weeks"]
            total_contributions = int(cc["contributionCalendar"]["totalContributions"])
            total_prs = int(cc["totalPullRequestContributions"])
        except Exception as exc:
            print(f"[warn] GraphQL calendar unavailable, falling back: {exc}")

    flat_days = [d for w in weeks for d in w.get("contributionDays", [])]
    longest_streak, active_days = calc_streaks(flat_days)

    sorted_langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)
    total_lang_bytes = sum(v for _, v in sorted_langs)

    return ProfileData(
        updated_date=now_utc.strftime("%Y-%m-%d"),
        updated_iso=now_utc.strftime("%Y-%m-%d %H:%M UTC"),
        public_repos=len(pub_repos),
        followers=int(user.get("followers") or 0),
        total_contributions=total_contributions,
        total_public_commits=total_public_commits,
        total_prs=total_prs,
        active_days=active_days,
        longest_streak=longest_streak,
        weeks=weeks,
        languages=sorted_langs,
        total_lang_bytes=total_lang_bytes,
        repos=repo_info,
        recent_commits=recent_commits,
    )


def svg_style_common(t: dict[str, Any]) -> str:
    return f"""
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.45; transform: scale(0.92); }}
      }}
      @keyframes pulseRing {{
        0% {{ opacity: 0.7; stroke-width: 1.5; r: 10; }}
        100% {{ opacity: 0; stroke-width: 0.5; r: 22; }}
      }}
      @keyframes barReveal {{
        from {{ opacity: 0.25; transform: scaleX(0); }}
        to {{ opacity: 1; transform: scaleX(1); }}
      }}
      @keyframes sweep {{
        0% {{ transform: translateX(-160px); opacity: 0; }}
        15% {{ opacity: 0.14; }}
        85% {{ opacity: 0.14; }}
        100% {{ transform: translateX(820px); opacity: 0; }}
      }}
      .live-dot {{ transform-box: fill-box; transform-origin: center; animation: pulseDot 2.2s ease-in-out infinite; }}
      .bar-anim {{ transform-box: fill-box; transform-origin: left center; animation: barReveal 0.9s cubic-bezier(0.22, 1, 0.36, 1) both; }}
      .scan-beam {{ animation: sweep 7.5s linear infinite; }}
      @media (prefers-reduced-motion: reduce) {{
        .live-dot, .bar-anim, .scan-beam {{ animation: none !important; }}
      }}
    </style>
    """


def render_hero(data: ProfileData, theme_name: str) -> str:
    t = THEMES[theme_name]
    steps = [
        ("01", "Alert", "Queue triage & source check", False),
        ("02", "Context", "Host, user, process tree", False),
        ("03", "Evidence", "Raw logs, hashes & PCAP", True),
        ("04", "Verdict", "TP / FP backed by proof", False),
        ("05", "Record", "Ticket, escalation, report", False),
    ]
    step_svg = []
    sy = 104
    for i, (num, title, desc, is_hl) in enumerate(steps):
        if i < len(steps) - 1:
            line_col = t["accent"] if (is_hl or i == 1) else t["border"]
            step_svg.append(
                f'<line x1="794" y1="{sy + 18}" x2="794" y2="{sy + 48}" stroke="{line_col}" stroke-width="1.5"/>'
            )
        if is_hl:
            step_svg.append(
                f'<rect x="768" y="{sy - 8}" width="372" height="44" rx="10" fill="{t["accent_soft"]}" stroke="{t["accent"]}" stroke-width="1.2"/>'
                f'<rect x="778" y="{sy}" width="32" height="28" rx="6" fill="{t["accent"]}"/>'
                f'<text x="794" y="{sy + 19}" text-anchor="middle" class="mono" font-size="11.5" font-weight="600" fill="{t["accent_ink"]}">{num}</text>'
                f'<text x="822" y="{sy + 12}" class="sans" font-size="14" font-weight="700" fill="{t["ink"]}">{esc(title)}</text>'
                f'<text x="822" y="{sy + 27}" class="mono" font-size="10.5" fill="{t["accent"]}">{esc(desc)}</text>'
                f'<circle cx="1118" cy="{sy + 14}" r="4.5" fill="{t["accent"]}" class="live-dot"/>'
            )
        else:
            step_svg.append(
                f'<rect x="778" y="{sy}" width="32" height="28" rx="6" fill="{t["node_bg"]}" stroke="{t["border"]}" stroke-width="1"/>'
                f'<text x="794" y="{sy + 19}" text-anchor="middle" class="mono" font-size="11.5" font-weight="500" fill="{t["steel"]}">{num}</text>'
                f'<text x="822" y="{sy + 12}" class="sans" font-size="13.5" font-weight="600" fill="{t["ink"]}">{esc(title)}</text>'
                f'<text x="822" y="{sy + 27}" class="mono" font-size="10.5" fill="{t["muted"]}">{esc(desc)}</text>'
            )
        sy += 48

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="370" viewBox="0 0 1200 370" role="img" aria-label="E Chandu Reddy — SOC Analyst (L1) and Security Tool Builder">
  <defs>
    {svg_style_common(t)}
    <pattern id="grid-{theme_name}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t['border_soft']}" stroke-width="0.7" opacity="0.55"/>
    </pattern>
  </defs>

  <rect x="0.75" y="0.75" width="1198.5" height="368.5" rx="22" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.5"/>
  <rect x="1" y="1" width="1198" height="368" rx="22" fill="url(#grid-{theme_name})"/>

  <!-- Status Pill -->
  <rect x="44" y="34" width="382" height="30" rx="15" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="62" cy="49" r="5" fill="{t['live']}" class="live-dot"/>
  <text x="76" y="53.5" class="mono" font-size="11.5" font-weight="500" fill="{t['ink']}" letter-spacing="0.3">OPEN TO SOC · VAPT · JUNIOR PENTEST</text>

  <!-- Handle tag -->
  <text x="44" y="96" class="mono" font-size="12" font-weight="500" fill="{t['accent']}" letter-spacing="0.8">~/CHANDUREDDY-SEC  ·  HYDERABAD, IN</text>

  <!-- Main Heading -->
  <text x="44" y="160" class="sans" font-size="60" font-weight="800" fill="{t['ink']}" letter-spacing="-1.8">E Chandu</text>
  <text x="44" y="218" class="sans" font-size="60" font-weight="800" fill="{t['ink']}" letter-spacing="-1.8">Reddy<tspan fill="{t['accent']}">.</tspan></text>

  <!-- Value Proposition -->
  <text x="44" y="258" class="sans" font-size="16.5" font-weight="400" fill="{t['steel']}">I work the alert queue as a <tspan font-weight="600" fill="{t['ink']}">SOC analyst (L1)</tspan> and build recon</text>
  <text x="44" y="282" class="sans" font-size="16.5" font-weight="400" fill="{t['steel']}">tooling &amp; attack labs to understand what triggers the alerts.</text>

  <!-- Bottom Telemetry Strip -->
  <line x1="44" y1="308" x2="710" y2="308" stroke="{t['border']}" stroke-width="1"/>
  <text x="44" y="334" class="mono" font-size="11" fill="{t['muted']}">ROLE</text>
  <text x="86" y="334" class="mono" font-size="11" font-weight="600" fill="{t['ink']}">GBB (SOC L1 Intern)</text>
  <text x="242" y="334" class="mono" font-size="11" fill="{t['border']}">|</text>
  <text x="258" y="334" class="mono" font-size="11" fill="{t['muted']}">DEGREE</text>
  <text x="312" y="334" class="mono" font-size="11" font-weight="600" fill="{t['ink']}">B.Tech Cyber · 8.04</text>
  <text x="466" y="334" class="mono" font-size="11" fill="{t['border']}">|</text>
  <text x="482" y="334" class="mono" font-size="11" fill="{t['muted']}">SYNC</text>
  <text x="520" y="334" class="mono" font-size="11" font-weight="600" fill="{t['ink']}">{esc(data.updated_date)}</text>

  <!-- Right Panel: How I work an alert -->
  <rect x="748" y="28" width="414" height="314" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
  <text x="778" y="60" class="sans" font-size="16" font-weight="700" fill="{t['ink']}">How I work an alert</text>
  <text x="778" y="79" class="mono" font-size="10.5" fill="{t['muted']}">THE STEP I NEVER SKIP IS HIGHLIGHTED</text>
  {''.join(step_svg)}
</svg>
"""


def render_pill(label: str, icon_path: str, theme_name: str, accent: bool = False) -> str:
    t = THEMES[theme_name]
    fill = t["accent"] if accent else t["card"]
    stroke = t["accent"] if accent else t["border"]
    fg = t["accent_ink"] if accent else t["ink"]
    width = max(118, int(len(label) * 8.2 + 54))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="38" viewBox="0 0 {width} 38" role="img" aria-label="{esc(label)}">
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="36.5" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>
  <g transform="translate(14, 11) scale(0.67)" fill="none" stroke="{fg}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
    {icon_path}
  </g>
  <text x="38" y="23.5" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{fg}">{esc(label)}</text>
</svg>
"""


def render_activity(data: ProfileData, theme_name: str) -> str:
    t = THEMES[theme_name]
    weeks = data.weeks[-52:] if data.weeks else []
    cell = 11.0
    gap = 2.6
    start_x = 40.0
    start_y = 128.0
    grid_w = 52 * (cell + gap)
    grid_h = 7 * (cell + gap)

    month_labels: list[str] = []
    cells_svg: list[str] = []
    last_month = ""
    last_label_wi = -10
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    for wi, w in enumerate(weeks):
        days = w.get("contributionDays", [])
        x = start_x + wi * (cell + gap)
        if days:
            d0 = days[0]["date"]
            try:
                m_idx = int(d0[5:7]) - 1
                m_name = months[m_idx]
                if m_name != last_month and wi < 50 and (wi - last_label_wi) >= 3:
                    last_month = m_name
                    last_label_wi = wi
                    month_labels.append(
                        f'<text x="{x:.1f}" y="{start_y - 10:.1f}" class="mono" font-size="9.5" fill="{t["muted"]}">{m_name}</text>'
                    )
            except Exception:
                pass
        for d in days:
            wd = int(d.get("weekday", 0))
            cnt = int(d.get("contributionCount", 0))
            y = start_y + wd * (cell + gap)
            col = t["heat"][heat_level(cnt)]
            cells_svg.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{col}">'
                f'<title>{esc(d.get("date",""))}: {cnt} contribution{"s" if cnt != 1 else ""}</title></rect>'
            )

    day_labels = [
        (1, "Mon"),
        (3, "Wed"),
        (5, "Fri"),
    ]
    day_labels_svg = "".join(
        f'<text x="{start_x - 8:.1f}" y="{start_y + wd * (cell + gap) + 9:.1f}" text-anchor="end" class="mono" font-size="9" fill="{t["muted"]}">{lbl}</text>'
        for wd, lbl in day_labels
    )

    kpis = [
        ("CONTRIBUTIONS", str(data.total_contributions)),
        ("PUBLIC COMMITS", str(data.total_public_commits)),
        ("ACTIVE DAYS", str(data.active_days)),
        ("BEST STREAK", f"{data.longest_streak}d"),
        ("PUBLIC REPOS", str(data.public_repos)),
    ]
    kpi_svg = []
    kx = 24
    kw = 138
    for label, val in kpis:
        kpi_svg.append(
            f'<rect x="{kx}" y="48" width="{kw}" height="52" rx="10" fill="{t["card_alt"]}" stroke="{t["border_soft"]}" stroke-width="1"/>'
            f'<text x="{kx + 12}" y="66" class="mono" font-size="9" font-weight="500" fill="{t["muted"]}" letter-spacing="0.5">{label}</text>'
            f'<text x="{kx + 12}" y="89" class="sans" font-size="21" font-weight="800" fill="{t["ink"]}">{esc(val)}</text>'
        )
        kx += kw + 10

    legend_x = 640
    legend_svg = [
        f'<text x="{legend_x - 6}" y="241" text-anchor="end" class="mono" font-size="9.5" fill="{t["muted"]}">Less</text>'
    ]
    for i, col in enumerate(t["heat"]):
        legend_svg.append(
            f'<rect x="{legend_x + i * 14}" y="232" width="10" height="10" rx="2" fill="{col}"/>'
        )
    legend_svg.append(
        f'<text x="{legend_x + 5 * 14 + 4}" y="241" class="mono" font-size="9.5" fill="{t["muted"]}">More</text>'
    )

    if not weeks:
        cells_svg.append(
            f'<text x="380" y="176" text-anchor="middle" class="mono" font-size="12" fill="{t["muted"]}">Contribution calendar refreshes on GitHub Actions run.</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="772" height="260" viewBox="0 0 772 260" role="img" aria-label="Live GitHub contribution calendar and public stats">
  <defs>
    {svg_style_common(t)}
    <clipPath id="grid-clip-{theme_name}">
      <rect x="{start_x:.1f}" y="{start_y:.1f}" width="{grid_w:.1f}" height="{grid_h:.1f}" rx="4"/>
    </clipPath>
    <linearGradient id="beam-{theme_name}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['accent']}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect x="0.75" y="0.75" width="770.5" height="258.5" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>

  <text x="24" y="30" class="sans" font-size="15" font-weight="700" fill="{t['ink']}">Public Activity · Last 12 Months</text>
  <circle cx="710" cy="25" r="4" fill="{t['live']}" class="live-dot"/>
  <text x="720" y="29" class="mono" font-size="10" font-weight="600" fill="{t['live']}">LIVE</text>

  {''.join(kpi_svg)}
  {''.join(month_labels)}
  {day_labels_svg}
  {''.join(cells_svg)}
  <g clip-path="url(#grid-clip-{theme_name})">
    <rect x="0" y="{start_y:.1f}" width="110" height="{grid_h:.1f}" fill="url(#beam-{theme_name})" class="scan-beam"/>
  </g>

  <text x="24" y="241" class="mono" font-size="9.5" fill="{t['muted']}">Source: GitHub public GraphQL API · updated {esc(data.updated_date)}</text>
  {''.join(legend_svg)}
</svg>
"""


def render_stack(data: ProfileData, theme_name: str) -> str:
    t = THEMES[theme_name]
    top_langs = data.languages[:6]
    total = max(data.total_lang_bytes, 1)

    # Stacked summary bar
    stack_x = 24.0
    stack_w = 368.0
    stack_segs = []
    cur_x = stack_x
    for lang, sz in data.languages:
        w = max(0.0, (sz / total) * stack_w)
        if w < 1.2:
            continue
        col = LANG_COLORS.get(lang, t["accent"])
        stack_segs.append(
            f'<rect x="{cur_x:.2f}" y="58" width="{w:.2f}" height="10" fill="{col}"/>'
        )
        cur_x += w

    rows = []
    ry = 94
    for idx, (lang, sz) in enumerate(top_langs):
        pct = (sz / total) * 100.0
        col = LANG_COLORS.get(lang, t["accent"])
        bar_w = max(4.0, (pct / 100.0) * 170.0)
        delay = f"{idx * 0.08:.2f}s"
        rows.append(
            f'<circle cx="30" cy="{ry - 4}" r="4.5" fill="{col}"/>'
            f'<text x="42" y="{ry}" class="sans" font-size="12.5" font-weight="600" fill="{t["ink"]}">{esc(lang)}</text>'
            f'<rect x="138" y="{ry - 9}" width="170" height="7" rx="3.5" fill="{t["track"]}"/>'
            f'<rect x="138" y="{ry - 9}" width="{bar_w:.1f}" height="7" rx="3.5" fill="{col}" class="bar-anim" style="animation-delay:{delay}"/>'
            f'<text x="392" y="{ry}" text-anchor="end" class="mono" font-size="11" font-weight="600" fill="{t["steel"]}">{pct:4.1f}%</text>'
        )
        ry += 25

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="416" height="260" viewBox="0 0 416 260" role="img" aria-label="Public repository language breakdown">
  <defs>
    {svg_style_common(t)}
    <clipPath id="stack-clip-{theme_name}">
      <rect x="{stack_x}" y="58" width="{stack_w}" height="10" rx="5"/>
    </clipPath>
  </defs>

  <rect x="0.75" y="0.75" width="414.5" height="258.5" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
  <text x="24" y="30" class="sans" font-size="15" font-weight="700" fill="{t['ink']}">Code Footprint</text>
  <text x="392" y="30" text-anchor="end" class="mono" font-size="10.5" fill="{t['muted']}">{esc(fmt_bytes(data.total_lang_bytes))}</text>

  <text x="24" y="49" class="mono" font-size="9.5" fill="{t['muted']}">PUBLIC NON-FORK REPOS · MEASURED BY BYTE</text>
  <rect x="{stack_x}" y="58" width="{stack_w}" height="10" rx="5" fill="{t['track']}"/>
  <g clip-path="url(#stack-clip-{theme_name})">
    {''.join(stack_segs)}
  </g>

  {''.join(rows)}

  <text x="24" y="242" class="mono" font-size="9.5" fill="{t['muted']}">Private labs excluded · auto-calculated</text>
</svg>
"""


def render_project_card(
    repo_key: str,
    info: dict[str, Any] | None,
    theme_name: str,
    is_local_lab: bool = False,
) -> str:
    t = THEMES[theme_name]
    w, h = 590, 198

    if is_local_lab:
        title = "Attack & Defense Labs"
        badge = "LOCAL LAB"
        subtitle = "Active Directory · Web App · Android"
        line1 = "AD lab (roastable accounts, ACL abuse, ADCS ESC1 → DCSync),"
        line2 = "DVWA assessments, and GBB Android APK lab (MobSF / JADX)."
        tags = "Windows Server · Kali · Burp · BloodHound"
        footer_left = "EVIDENCE-FIRST REPORTS"
        footer_right = "OPEN DOSSIER ↓"
        langs = [("AD", 40, t["accent"]), ("Web", 35, "#3178C6"), ("Android", 25, "#2E8B57")]
        is_flagship = False
    else:
        meta = PROJECT_META[repo_key]
        title = meta["title"]
        badge = meta["badge"]
        subtitle = meta["subtitle"]
        line1 = meta["line1"]
        line2 = meta["line2"]
        tags = meta["tags"]
        commits = info["commits"] if info else 0
        pushed = info["pushed_at"] if info else "—"
        footer_left = f"{commits} COMMITS · PUSHED {pushed}"
        footer_right = "VIEW REPO ↗" if repo_key != "chandureddy-sec.github.io" else "OPEN SITE ↗"
        raw_langs = (info or {}).get("languages", {})
        total_l = max(sum(raw_langs.values()), 1)
        langs = [
            (k, (v / total_l) * 100.0, LANG_COLORS.get(k, t["accent"]))
            for k, v in sorted(raw_langs.items(), key=lambda kv: kv[1], reverse=True)[:4]
        ]
        if not langs:
            langs = [("HTML", 100.0, "#D84B28")]
        is_flagship = repo_key == "argus"

    accent_color = t["accent"] if (is_flagship or is_local_lab) else t["live"] if badge == "LIVE SITE" else "#3572A5"
    badge_bg = t["accent_soft"] if is_flagship else t["live_soft"] if badge == "LIVE SITE" else t["card_alt"]
    badge_fg = t["accent"] if is_flagship else t["live"] if badge == "LIVE SITE" else t["steel"]
    badge_w = max(78, int(len(badge) * 7.2 + 20))

    bar_x = 24.0
    bar_w = 542.0
    segs = []
    cx = bar_x
    for _, pct, col in langs:
        sw = max(2.0, (pct / 100.0) * bar_w)
        segs.append(f'<rect x="{cx:.2f}" y="142" width="{sw:.2f}" height="6" fill="{col}"/>')
        cx += sw

    border_col = t["accent"] if is_flagship else t["border"]
    border_w = "1.5" if is_flagship else "1.2"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)} — {esc(subtitle)}">
  <defs>
    {svg_style_common(t)}
    <clipPath id="pc-bar-{repo_key[:6]}-{theme_name}">
      <rect x="{bar_x}" y="142" width="{bar_w}" height="6" rx="3"/>
    </clipPath>
  </defs>

  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="{t['card']}" stroke="{border_col}" stroke-width="{border_w}"/>
  <!-- Top accent stripe -->
  <rect x="24" y="0" width="96" height="3.5" rx="1.75" fill="{accent_color}"/>

  <!-- Title & Badge -->
  <text x="24" y="40" class="sans" font-size="22" font-weight="800" fill="{t['ink']}" letter-spacing="-0.4">{esc(title)}</text>
  <rect x="{w - 24 - badge_w}" y="20" width="{badge_w}" height="24" rx="12" fill="{badge_bg}" stroke="{badge_fg}" stroke-width="0.8"/>
  <text x="{w - 24 - badge_w / 2:.1f}" y="35.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{badge_fg}" letter-spacing="0.5">{esc(badge)}</text>

  <!-- Subtitle -->
  <text x="24" y="61" class="mono" font-size="11" font-weight="500" fill="{t['accent']}">{esc(subtitle)}</text>

  <!-- Description -->
  <text x="24" y="90" class="sans" font-size="13.5" fill="{t['steel']}">{esc(line1)}</text>
  <text x="24" y="110" class="sans" font-size="13.5" fill="{t['steel']}">{esc(line2)}</text>

  <!-- Stack tags -->
  <text x="24" y="133" class="mono" font-size="10" fill="{t['muted']}">{esc(tags)}</text>

  <!-- Proportional Language Bar -->
  <rect x="{bar_x}" y="142" width="{bar_w}" height="6" rx="3" fill="{t['track']}"/>
  <g clip-path="url(#pc-bar-{repo_key[:6]}-{theme_name})">
    {''.join(segs)}
  </g>

  <!-- Footer -->
  <text x="24" y="176" class="mono" font-size="10.5" font-weight="500" fill="{t['muted']}">{esc(footer_left)}</text>
  <text x="{w - 24}" y="176" text-anchor="end" class="mono" font-size="10.5" font-weight="700" fill="{t['ink']}">{esc(footer_right)}</text>
</svg>
"""


def render_recent(data: ProfileData, theme_name: str) -> str:
    t = THEMES[theme_name]
    rows_data = data.recent_commits[:7]
    header_h = 56
    row_h = 34
    h = header_h + max(len(rows_data), 1) * row_h + 22

    rows_svg = []
    ry = header_h + 22
    for i, c in enumerate(rows_data):
        bg_row = (
            f'<rect x="18" y="{ry - 21}" width="1164" height="30" rx="6" fill="{t["card_alt"]}"/>'
            if i % 2 == 0
            else ""
        )
        pill_col = t["accent"] if c["repo_short"] == "argus" else t["live"] if c["repo_short"] == "portfolio" else "#3572A5"
        msg = trunc(c["message"], 96)
        rows_svg.append(
            f"{bg_row}"
            f'<text x="32" y="{ry - 2}" class="mono" font-size="11" fill="{t["muted"]}">{esc(c["date"])}</text>'
            f'<rect x="132" y="{ry - 16}" width="84" height="20" rx="10" fill="{t["bg"]}" stroke="{pill_col}" stroke-width="1"/>'
            f'<text x="174" y="{ry - 2.5}" text-anchor="middle" class="mono" font-size="9.5" font-weight="600" fill="{t["ink"]}">{esc(c["repo_short"])}</text>'
            f'<text x="234" y="{ry - 2}" class="mono" font-size="11" font-weight="600" fill="{t["accent"]}">{esc(c["sha"])}</text>'
            f'<text x="310" y="{ry - 2}" class="sans" font-size="12.5" fill="{t["ink"]}">{esc(msg)}</text>'
        )
        ry += row_h

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-label="Recent public commits audit log">
  <defs>{svg_style_common(t)}</defs>
  <rect x="0.75" y="0.75" width="1198.5" height="{h - 1.5}" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>

  <text x="28" y="32" class="sans" font-size="15.5" font-weight="700" fill="{t['ink']}">Recent Commit Audit Log</text>
  <text x="234" y="32" class="mono" font-size="10.5" fill="{t['muted']}">LATEST REAL COMMITS · PUBLIC REPOS ONLY</text>
  <text x="1172" y="32" text-anchor="end" class="mono" font-size="10.5" fill="{t['muted']}">SYNCED {esc(data.updated_date)}</text>
  <line x1="24" y1="46" x2="1176" y2="46" stroke="{t['border_soft']}" stroke-width="1"/>

  {''.join(rows_svg)}
</svg>
"""


def render_process(theme_name: str) -> str:
    t = THEMES[theme_name]

    def draw_track(
        title: str,
        subtitle: str,
        steps: list[str],
        highlight_idx: int,
        y_top: float,
    ) -> str:
        n = len(steps)
        left = 72.0
        right = 1128.0
        step_dx = (right - left) / (n - 1)
        cy = y_top + 68.0
        parts = [
            f'<text x="44" y="{y_top + 2}" class="sans" font-size="22" font-weight="800" fill="{t["ink"]}">{esc(title)}</text>',
            f'<text x="{44 + len(title) * 14 + 28}" y="{y_top + 1}" class="sans" font-size="14" fill="{t["muted"]}">{esc(subtitle)}</text>',
            f'<line x1="{left}" y1="{cy}" x2="{right}" y2="{cy}" stroke="{t["border"]}" stroke-width="2"/>',
        ]
        for i, label in enumerate(steps):
            cx = left + i * step_dx
            hl = i == highlight_idx
            is_top = i % 2 == 0
            label_y = cy - 30 if is_top else cy + 40
            if hl:
                parts.append(
                    f'<rect x="{cx - 24:.1f}" y="{cy - 18:.1f}" width="48" height="36" rx="8" fill="{t["accent"]}"/>'
                    f'<text x="{cx:.1f}" y="{cy + 5:.1f}" text-anchor="middle" class="mono" font-size="13" font-weight="700" fill="{t["accent_ink"]}">{i + 1}</text>'
                    f'<text x="{cx:.1f}" y="{label_y:.1f}" text-anchor="middle" class="sans" font-size="13" font-weight="800" fill="{t["accent"]}">{esc(label)}</text>'
                )
            else:
                parts.append(
                    f'<rect x="{cx - 21:.1f}" y="{cy - 16:.1f}" width="42" height="32" rx="7" fill="{t["node_bg"]}" stroke="{t["border"]}" stroke-width="1.2"/>'
                    f'<text x="{cx:.1f}" y="{cy + 5:.1f}" text-anchor="middle" class="mono" font-size="12" font-weight="600" fill="{t["ink"]}">{i + 1}</text>'
                    f'<text x="{cx:.1f}" y="{label_y:.1f}" text-anchor="middle" class="sans" font-size="12.5" font-weight="500" fill="{t["steel"]}">{esc(label)}</text>'
                )
        return "".join(parts)

    soc_steps = ["Alert", "Context", "Evidence", "Investigate", "Correlate", "Verdict", "Action", "Document"]
    pentest_steps = ["Recon", "Enumerate", "Surface", "Vuln", "Validate", "Exploit", "Impact", "Evidence", "Remediate", "Report"]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="316" viewBox="0 0 1200 316" role="img" aria-label="Dual methodology: SOC 8-step alert handling and Pentest 10-step assessment, both anchored on Evidence">
  <defs>{svg_style_common(t)}</defs>
  <rect x="0.75" y="0.75" width="1198.5" height="314.5" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
  {draw_track("SOC", "When an alert fires", soc_steps, 2, 42)}
  <line x1="44" y1="164" x2="1156" y2="164" stroke="{t['border_soft']}" stroke-width="1"/>
  {draw_track("Pentest", "When testing a system with written authorization", pentest_steps, 7, 200)}
</svg>
"""


def update_readme_commits_table(data: ProfileData) -> None:
    if not README_PATH.exists():
        return
    text = README_PATH.read_text(encoding="utf-8")
    start_marker = "<!-- RECENT_COMMITS_START -->"
    end_marker = "<!-- RECENT_COMMITS_END -->"
    if start_marker not in text or end_marker not in text:
        return

    lines = [
        "| Date | Repository | Commit | Message |",
        "|---|---|---|---|",
    ]
    for c in data.recent_commits[:7]:
        repo_url = f"https://github.com/{USERNAME}/{c['repo']}"
        safe_msg = trunc(c["message"], 96).replace("|", "\\|")
        lines.append(
            f"| `{c['date']}` | [`{c['repo_short']}`]({repo_url}) | [`{c['sha']}`]({c['url']}) | {safe_msg} |"
        )
    lines.append("")
    lines.append(f"_Auto-synced on `{data.updated_iso}` via GitHub Actions._")

    block = f"{start_marker}\n" + "\n".join(lines) + f"\n{end_marker}"
    new_text = re.sub(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        block,
        text,
        flags=re.DOTALL,
    )
    README_PATH.write_text(new_text, encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    data = collect_data()

    print(
        f"[info] public_repos={data.public_repos} "
        f"commits={data.total_public_commits} "
        f"contribs={data.total_contributions} "
        f"active_days={data.active_days} "
        f"streak={data.longest_streak}d "
        f"langs={len(data.languages)} "
        f"recent={len(data.recent_commits)}"
    )

    pills = [
        (
            "portfolio",
            "Portfolio",
            '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
            True,
        ),
        (
            "argus",
            "Argus",
            '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
            False,
        ),
        (
            "linkedin",
            "LinkedIn",
            '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
            False,
        ),
        (
            "resume",
            "Résumé PDF",
            '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>',
            False,
        ),
        (
            "email",
            "Email",
            '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
            False,
        ),
    ]

    for theme_name in ("light", "dark"):
        (OUT_DIR / f"hero-{theme_name}.svg").write_text(
            render_hero(data, theme_name), encoding="utf-8"
        )
        (OUT_DIR / f"activity-{theme_name}.svg").write_text(
            render_activity(data, theme_name), encoding="utf-8"
        )
        (OUT_DIR / f"stack-{theme_name}.svg").write_text(
            render_stack(data, theme_name), encoding="utf-8"
        )
        (OUT_DIR / f"recent-{theme_name}.svg").write_text(
            render_recent(data, theme_name), encoding="utf-8"
        )
        (OUT_DIR / f"process-{theme_name}.svg").write_text(
            render_process(theme_name), encoding="utf-8"
        )
        for key in ("argus", "Network-Traffic-Filtering-Intrusion-Detection-System-NTF-IDS-", "chandureddy-sec.github.io"):
            slug = short_repo(key).lower()
            (OUT_DIR / f"card-{slug}-{theme_name}.svg").write_text(
                render_project_card(key, data.repos.get(key), theme_name),
                encoding="utf-8",
            )
        (OUT_DIR / f"card-labs-{theme_name}.svg").write_text(
            render_project_card("labs", None, theme_name, is_local_lab=True),
            encoding="utf-8",
        )
        for slug, label, icon, accent in pills:
            (OUT_DIR / f"btn-{slug}-{theme_name}.svg").write_text(
                render_pill(label, icon, theme_name, accent=accent), encoding="utf-8"
            )

    update_readme_commits_table(data)
    print(f"[ok] Generated SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
