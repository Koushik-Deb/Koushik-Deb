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
    "dark": dict(bg="#0D1417", border="#22313A", text="#E6EDF3", muted="#8B949E", track="#1B272C", accent="#5CC4CB"),
    "light": dict(bg="#FFFFFF", border="#D0D7DE", text="#1F2328", muted="#59636E", track="#EEF1F3", accent="#0B6670"),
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
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5"/>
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
