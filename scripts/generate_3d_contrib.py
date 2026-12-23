#!/usr/bin/env python3
"""Generate a clean isometric 3D GitHub contribution calendar SVG."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime
from pathlib import Path


THEMES = {
    "dark": {
        "bg": "#0d1117",
        "border": "#30363d",
        "title": "#e6edf3",
        "muted": "#8b949e",
        "zero": "#161b22",
        "zero_stroke": "#21262d",
        "levels": {
            "NONE": "#161b22",
            "FIRST_QUARTILE": "#0e4429",
            "SECOND_QUARTILE": "#006d32",
            "THIRD_QUARTILE": "#26a641",
            "FOURTH_QUARTILE": "#39d353",
        },
    },
    "light": {
        "bg": "#ffffff",
        "border": "#d0d7de",
        "title": "#1f2328",
        "muted": "#656d76",
        "zero": "#ebedf0",
        "zero_stroke": "#d8dee4",
        "levels": {
            "NONE": "#ebedf0",
            "FIRST_QUARTILE": "#9be9a8",
            "SECOND_QUARTILE": "#40c463",
            "THIRD_QUARTILE": "#30a14e",
            "FOURTH_QUARTILE": "#216e39",
        },
    },
}


def shade_hex(hex_color: str, factor: float) -> str:
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    r = max(0, min(255, round(r * factor)))
    g = max(0, min(255, round(g * factor)))
    b = max(0, min(255, round(b * factor)))
    return f"#{r:02x}{g:02x}{b:02x}"


def get_github_token() -> str:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip()
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()


def fetch_contributions(username: str) -> dict:
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
                contributionLevel
              }
            }
          }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": username}}).encode("utf-8")
    token = get_github_token()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "contrib-3d-generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")
    return data


def render_svg(data: dict, theme_name: str = "dark", username: str = "BLACKNIGHT-cloud12") -> str:
    theme = THEMES[theme_name]
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    total = cal["totalContributions"]

    all_days = [d for w in weeks for d in w["contributionDays"]]
    max_count = max((d["contributionCount"] for d in all_days), default=1) or 1
    first_date = all_days[0]["date"] if all_days else ""
    last_date = all_days[-1]["date"] if all_days else ""

    # Isometric tile half-widths (with slight gap between bars)
    step_x = 9.4
    step_y = 4.7
    bar_scale = 0.84  # gap between adjacent bars
    bx = step_x * bar_scale
    by = step_y * bar_scale

    n_weeks = len(weeks)
    max_bar_h = 124.0

    # Compute origin so the entire 3D grid + labels fit cleanly in 880x430
    width = 880
    height = 430
    # Grid x range: min at (col=0, row=6) -> -6*step_x, max at (col=n_weeks-1, row=0) -> (n_weeks-1)*step_x
    min_gx = -6 * step_x
    max_gx = (n_weeks - 1) * step_x
    origin_x = (width - (max_gx + min_gx)) / 2.0 + 8.0
    origin_y = 108.0

    def iso(col: float, row: float, z: float = 0.0) -> tuple[float, float]:
        x = origin_x + (col - row) * step_x
        y = origin_y + (col + row) * step_y - z
        return x, y

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="3D GitHub Contribution Calendar for {username}">',
        "<style>",
        "  .title { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; font-size: 16px; font-weight: 600; }",
        "  .sub { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 11px; }",
        "  .lbl { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; font-size: 10px; }",
        "</style>",
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10" fill="{theme["bg"]}" stroke="{theme["border"]}"/>',
        f'<text x="26" y="34" class="title" fill="{theme["title"]}">{total} contributions in the last year</text>',
        f'<text x="26" y="53" class="sub" fill="{theme["muted"]}">@{username} · {first_date} to {last_date} · peak {max_count}/day</text>',
    ]

    # Legend top-right (never overlaps 3D bars)
    lx = width - 148
    ly = 24
    parts.append(f'<text x="{lx - 8}" y="{ly + 9}" class="lbl" fill="{theme["muted"]}" text-anchor="end">Less</text>')
    legend_levels = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
    for idx, lvl in enumerate(legend_levels):
        parts.append(
            f'<rect x="{lx + idx * 15}" y="{ly}" width="11" height="11" rx="2" fill="{theme["levels"][lvl]}" stroke="{theme["zero_stroke"]}" stroke-width="0.5"/>'
        )
    parts.append(f'<text x="{lx + len(legend_levels) * 15 + 6}" y="{ly + 9}" class="lbl" fill="{theme["muted"]}">More</text>')

    # Month labels along the front-bottom edge (row = 8.3) so tall bars never occlude them
    seen_months: set[tuple[int, int]] = set()
    for col, week in enumerate(weeks):
        days = week["contributionDays"]
        if not days:
            continue
        dt = datetime.strptime(days[0]["date"], "%Y-%m-%d")
        ym = (dt.year, dt.month)
        if ym not in seen_months and dt.day <= 7:
            seen_months.add(ym)
            mx, my = iso(col, 8.3, 0)
            parts.append(
                f'<text x="{mx:.1f}" y="{my:.1f}" class="lbl" fill="{theme["muted"]}" text-anchor="end">{dt.strftime("%b")}</text>'
            )

    # Subtle weekday labels along left-back edge (col = -1.4)
    for row, name in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        wx, wy = iso(-1.4, row, 0)
        parts.append(
            f'<text x="{wx:.1f}" y="{wy + 4:.1f}" class="lbl" fill="{theme["muted"]}" text-anchor="end">{name}</text>'
        )

    # Draw bars back-to-front (increasing col + row)
    for col, week in enumerate(weeks):
        for day in week["contributionDays"]:
            dt = datetime.strptime(day["date"], "%Y-%m-%d")
            # GitHub weeks are Sun=0 .. Sat=6
            row = (dt.weekday() + 1) % 7
            count = day["contributionCount"]
            level = day["contributionLevel"]

            if count == 0:
                bar_h = 2.6
                base_col = theme["zero"]
                top_col = base_col
                left_col = shade_hex(base_col, 0.86 if theme_name == "dark" else 0.92)
                right_col = shade_hex(base_col, 0.72 if theme_name == "dark" else 0.85)
                stroke_attr = f' stroke="{theme["zero_stroke"]}" stroke-width="0.4"'
            else:
                # Nonlinear gentle lift so small counts still visibly pop, while peaks tower cleanly
                norm = count / max_count
                bar_h = 8.0 + (norm ** 0.82) * (max_bar_h - 8.0)
                base_col = theme["levels"].get(level, theme["levels"]["FIRST_QUARTILE"])
                top_col = base_col
                left_col = shade_hex(base_col, 0.80)
                right_col = shade_hex(base_col, 0.62)
                stroke_attr = f' stroke="{shade_hex(base_col, 0.48)}" stroke-width="0.35"'

            cx, cy = iso(col, row, 0.0)
            # Top diamond at z = bar_h
            t_n = (cx, cy - by - bar_h)
            t_e = (cx + bx, cy - bar_h)
            t_s = (cx, cy + by - bar_h)
            t_w = (cx - bx, cy - bar_h)

            # Bottom vertices visible at front (W, S, E)
            b_e = (cx + bx, cy)
            b_s = (cx, cy + by)
            b_w = (cx - bx, cy)

            # Left face (t_w -> t_s -> b_s -> b_w)
            left_pts = f"{t_w[0]:.1f},{t_w[1]:.1f} {t_s[0]:.1f},{t_s[1]:.1f} {b_s[0]:.1f},{b_s[1]:.1f} {b_w[0]:.1f},{b_w[1]:.1f}"
            # Right face (t_s -> t_e -> b_e -> b_s)
            right_pts = f"{t_s[0]:.1f},{t_s[1]:.1f} {t_e[0]:.1f},{t_e[1]:.1f} {b_e[0]:.1f},{b_e[1]:.1f} {b_s[0]:.1f},{b_s[1]:.1f}"
            # Top face (t_n -> t_e -> t_s -> t_w)
            top_pts = f"{t_n[0]:.1f},{t_n[1]:.1f} {t_e[0]:.1f},{t_e[1]:.1f} {t_s[0]:.1f},{t_s[1]:.1f} {t_w[0]:.1f},{t_w[1]:.1f}"

            title_text = f"{day['date']}: {count} contribution{'s' if count != 1 else ''}"
            parts.append(
                f"<g><title>{title_text}</title>"
                f'<polygon points="{left_pts}" fill="{left_col}"{stroke_attr}/>'
                f'<polygon points="{right_pts}" fill="{right_col}"{stroke_attr}/>'
                f'<polygon points="{top_pts}" fill="{top_col}"{stroke_attr}/>'
                f"</g>"
            )

    parts.append("</svg>")
    return "\n".join(parts)


def main() -> int:
    username = os.environ.get("GITHUB_USER", "BLACKNIGHT-cloud12")
    if len(sys.argv) >= 2 and sys.argv[1] != "-" and Path(sys.argv[1]).exists():
        data = json.loads(Path(sys.argv[1]).read_text())
    else:
        data = fetch_contributions(username)

    out_dir = Path(sys.argv[2]) if len(sys.argv) >= 3 else Path("assets")
    out_dir.mkdir(parents=True, exist_ok=True)
    for t in ("dark", "light"):
        (out_dir / f"contrib-3d-{t}.svg").write_text(render_svg(data, theme_name=t, username=username))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
