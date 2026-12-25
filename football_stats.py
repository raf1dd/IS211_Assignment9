"""
Script 1: football_stats.py
Scrapes NFL stats from CBS Sports.
Source URL: https://www.cbssports.com/nfl/stats/player/passing/nfl/regular
"""

from bs4 import BeautifulSoup
import urllib.error
import urllib.request


def scrape_football_stats():
    url = "https://www.cbssports.com/nfl/stats/player/passing/nfl/regular"
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
    }

    req = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            html = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        print(f"HTTP error accessing CBS Sports: {e.code} {e.reason}")
        return
    except Exception as e:
        print(f"Error accessing URL: {e}")
        return

    try:
        soup = BeautifulSoup(html, "lxml")
    except Exception:
        soup = BeautifulSoup(html, "html.parser")

    table = soup.find("table")
    if not table:
        print("Could not find stats table in HTML response (page may require JS or block scrapers).")
        return

    tbody = table.find("tbody") or table
    rows = tbody.find_all("tr")

    print("=== Top NFL Stats ===")
    printed = 0
    for row in rows:
        cells = [c.get_text(" ", strip=True) for c in row.find_all(["th", "td"])]
        cells = [c for c in cells if c]
        if not cells:
            continue
        print(" | ".join(cells[:8]))
        printed += 1
        if printed >= 20:
            break

    if printed == 0:
        print("Table found, but no rows could be parsed.")


if __name__ == "__main__":
    scrape_football_stats()
