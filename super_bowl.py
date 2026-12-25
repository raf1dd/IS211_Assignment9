"""
Script 2: super_bowl.py
Scrapes Super Bowl champions table from Wikipedia.
Source URL: https://en.wikipedia.org/wiki/List_of_Super_Bowl_champions
"""

from bs4 import BeautifulSoup
import urllib.error
import urllib.request


def scrape_super_bowl():
    url = "https://en.wikipedia.org/wiki/List_of_Super_Bowl_champions"
    headers = {
        "User-Agent": "IS211Assignment9/1.0 (CUNY SPS student coursework; contact: local)",
    }

    req = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            html = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        print(f"HTTP error accessing Wikipedia: {e.code} {e.reason}")
        return
    except Exception as e:
        print(f"Error accessing URL: {e}")
        return

    try:
        soup = BeautifulSoup(html, "lxml")
    except Exception:
        soup = BeautifulSoup(html, "html.parser")

    tables = soup.find_all("table", class_="wikitable")
    if not tables:
        print("Could not find Super Bowl wikitable.")
        return

    target_table = None
    for tbl in tables:
        header_text = tbl.get_text(" ", strip=True).lower()
        if "super bowl" in header_text and ("winning" in header_text or "champion" in header_text):
            target_table = tbl
            break
    if target_table is None:
        target_table = tables[0]

    tbody = target_table.find("tbody") or target_table
    rows = tbody.find_all("tr")

    printed = 0
    for row in rows:
        cols = [c.get_text(" ", strip=True) for c in row.find_all(["th", "td"])]
        if len(cols) >= 4:
            print(" | ".join(cols[:5]))
            printed += 1

    if printed == 0:
        print("Table found, but no rows were parsed.")


if __name__ == "__main__":
    scrape_super_bowl()
