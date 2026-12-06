"""Render a LeetCode stats strip (light and dark SVG) from the public LeetCode API.

Usage: python3 leetcode_card.py <username> <output-dir>

Uses only the standard library. If the API call fails or returns no user, the
script exits non-zero and leaves the existing SVGs untouched.
"""
import json
import os
import sys
import urllib.request

QUERY = """
query($u: String!) {
  matchedUser(username: $u) {
    submitStatsGlobal { acSubmissionNum { difficulty count } }
  }
  userContestRanking(username: $u) {
    attendedContestsCount rating topPercentage
  }
}
"""

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    # Same palette and frame as the README's card and workflow (design A2).
    "dark": dict(bg0="#10202A", bg1="#070E12", frame="#2B5960", bar="#5CC4CB", text="#E6EDF3",
                 muted="#8FA3AA", track="#173036", accent="#5CC4CB"),
    "light": dict(bg0="#F3F9FA", bg1="#E1EDEF", frame="#8FBCC2", bar="#0B6670", text="#13232A",
                  muted="#4C5F66", track="#D3E4E7", accent="#0B6670"),
}


def fetch(username):
    req = urllib.request.Request(
        "https://leetcode.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": username}}).encode(),
        headers={
            "Content-Type": "application/json",
            "Referer": f"https://leetcode.com/u/{username}/",
            "User-Agent": "Mozilla/5.0 (profile-readme-card)",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)["data"]
    if not data.get("matchedUser"):
        raise SystemExit(f"LeetCode user {username!r} not found")
    solved = {row["difficulty"]: row["count"] for row in data["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]}
    contest = data.get("userContestRanking") or {}
    return solved, contest


def render(username, solved, contest, c):
    W, H = 1200, 168
    stats = [(f'{solved["All"]:,}', "problems solved")]
    if contest.get("rating"):
        stats.append((f'{round(contest["rating"]):,}', "contest rating"))
        stats.append((f'top {contest["topPercentage"]:.1f}%', "global contest ranking"))
        stats.append((f'{contest["attendedContestsCount"]}', "contests"))
    cells = "".join(
        f'<text x="{36 + i * 178}" y="104" font-family="{SANS}" font-size="32" font-weight="700" fill="{c["text"]}">{value}</text>'
        f'<text x="{37 + i * 178}" y="132" font-family="{MONO}" font-size="12" fill="{c["muted"]}">{label}</text>'
        for i, (value, label) in enumerate(stats)
    )

    x0, width = 780, 384
    total = max(solved["All"], 1)
    parts = [("Easy", 1.0), ("Medium", 0.62), ("Hard", 0.32)]
    bars, legend, x = [], [], x0
    for i, (name, opacity) in enumerate(parts):
        w = width * solved[name] / total
        bars.append(
            f'<rect x="{x:.1f}" y="84" width="{w:.1f}" height="10" fill="{c["accent"]}" opacity="{opacity}">'
            f'<animate attributeName="width" from="0" to="{w:.1f}" dur="1s" begin="{0.2 + i * 0.25:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.2 0.7 0.2 1"/></rect>'
        )
        legend.append(
            f'<circle cx="{x0 + 6 + i * 130}" cy="128" r="4.5" fill="{c["accent"]}" opacity="{opacity}"/>'
            f'<text x="{x0 + 18 + i * 130}" y="132" font-family="{MONO}" font-size="12" fill="{c["muted"]}">'
            f'<tspan fill="{c["text"]}">{solved[name]:,}</tspan> {name.lower()}</text>'
        )
        x += w

    summary = ", ".join(f"{v} {l}" for v, l in stats)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">LeetCode {username}: {summary}. {solved["Easy"]:,} easy, {solved["Medium"]:,} medium, {solved["Hard"]:,} hard.</title>
<style>@media (prefers-reduced-motion: reduce) {{ animate {{ display: none; }} }}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg0"]}"/><stop offset="1" stop-color="{c["bg1"]}"/></linearGradient></defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="url(#bg)" stroke="{c["frame"]}" stroke-width="1.5"/>
<path d="M40 1.6 H300" stroke="{c["bar"]}" stroke-width="3" stroke-linecap="round"/>
<path d="M{W - 300} {H - 1.6} H{W - 40}" stroke="{c["bar"]}" stroke-width="3" stroke-linecap="round"/>
<circle cx="{W - 40}" cy="{H - 1.6}" r="3.5" fill="{c["bar"]}"/>
<text x="36" y="44" font-family="{MONO}" font-size="12" letter-spacing="2.4" fill="{c["accent"]}">PROBLEM SOLVING · LEETCODE</text>
<text x="{W - 36}" y="44" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{c["muted"]}">@{username}</text>
{cells}
<rect x="{x0}" y="84" width="{width}" height="10" rx="5" fill="{c["track"]}"/>
<clipPath id="track"><rect x="{x0}" y="84" width="{width}" height="10" rx="5"/></clipPath>
<g clip-path="url(#track)">{"".join(bars)}</g>
{"".join(legend)}
</svg>
'''


def main():
    username, out = sys.argv[1], sys.argv[2]
    solved, contest = fetch(username)
    os.makedirs(out, exist_ok=True)
    for name, colours in THEMES.items():
        with open(os.path.join(out, f"leetcode-{name}.svg"), "w") as f:
            f.write(render(username, solved, contest, colours))
    print(f"{username}: {solved['All']} solved, rating {contest.get('rating')}")


if __name__ == "__main__":
    main()
