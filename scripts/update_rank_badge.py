"""Write assets/committers-rank.svg from the public committers.top list.

If the page can't be read or the user isn't on it, exit with an error and
leave the existing badge alone.
"""
import re
import sys
import time
import urllib.request
from pathlib import Path

USER = "omarbounawarapy"
COUNTRY = "tunisia"
URL = f"https://committers.top/{COUNTRY}"
OUT = Path(__file__).resolve().parent.parent / "assets" / "committers-rank.svg"

GITHUB_ICON = (
    "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577"
    " 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7"
    " 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07"
    " 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93"
    " 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23"
    ".96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23"
    ".645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92"
    ".42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57"
    "C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"
)


def fetch(url, tries=3):
    request = urllib.request.Request(url, headers={"User-Agent": "rank-badge/0.1"})
    for attempt in range(1, tries + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.read().decode("utf-8")
        except OSError as error:
            print(f"try {attempt}: {error}", file=sys.stderr)
            if attempt < tries:
                time.sleep(5)
    sys.exit(f"could not read {url}")


def find_entry(html):
    """Return the user's rank and public commits over the past year."""
    row = re.search(rf'<tr id="{re.escape(USER)}">(.*?)</tr>', html, re.S)
    cells = re.findall(r"<td>(.*?)</td>", row.group(1), re.S) if row else []
    if len(cells) < 3:
        sys.exit(f"{USER} not found on {URL}")
    return int(cells[0].strip().rstrip(".")), int(cells[2].strip())


def shorten(commits):
    """Round down to the hundred, so the badge doesn't change every day."""
    if commits < 1000:
        return f"{commits // 100 * 100}+"
    return f"{commits // 100 / 10:g}K+"


def render(rank, commits):
    place = f"#{rank} IN {COUNTRY.upper()}"
    count = f"{shorten(commits)} PUBLIC COMMITS IN A YEAR"
    place_width, count_width = round(8.4 * len(place)), round(7.6 * len(count))
    left, right = 29 + place_width + 12, count_width + 24
    width = left + right
    title = f"{place}, {count} (committers.top)"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="28" viewBox="0 0 {width} 28" role="img" aria-label="{title}">
  <title>{title}</title>
  <path fill="#161b22" d="M0 0h{left}v28H0z"/>
  <path fill="#d4a72c" d="M{left} 0h{right}v28H{left}z"/>
  <path fill="#d4a72c" transform="translate(9 7) scale(.5833)" d="{GITHUB_ICON}"/>
  <g font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="10" font-weight="bold">
    <text x="29" y="17.5" fill="#fff" textLength="{place_width}">{place}</text>
    <text x="{left + 12}" y="17.5" fill="#161b22" textLength="{count_width}">{count}</text>
  </g>
</svg>
"""


if __name__ == "__main__":
    rank, commits = find_entry(fetch(URL))
    OUT.write_text(render(rank, commits), encoding="utf-8")
    print(f"rank {rank}, {commits} commits written to {OUT.name}")
