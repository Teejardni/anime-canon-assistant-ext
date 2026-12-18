"""Scrape animefillerlist.com for the bundled shows -> extension/data/.

Run from the repo root:  python scripts/build_data.py
Be polite: it waits between requests. Run it once per release, not in a loop.
"""
import json
import pathlib
import re
import time

import niquests
from bs4 import BeautifulSoup

BASE = "https://www.animefillerlist.com/shows/"
OUT = pathlib.Path(__file__).resolve().parent.parent / "extension" / "data"
DELAY = 2.0  # seconds between requests

# Slugs are the last part of the show's URL on the site. Missing ones are reported.
SHOWS = [
    "detective-conan",
    "one-piece",
    "naruto",
    "naruto-shippuden",
    "boruto-naruto-next-generations",
    "bleach",
    "dragon-ball",
    "dragon-ball-z",
    "dragon-ball-super",
    "dragon-ball-gt",
    "fairy-tail",
    "black-clover",
    "hunter-x-hunter-2011",
    "my-hero-academia",
]

KINDS = ("mixed", "manga", "anime", "filler")  # "mixed" first: its label also contains "filler"


def kind(text):
    t = text.lower()
    return next((k for k in KINDS if k in t), None)


def parse_episodes(html):
    soup = BeautifulSoup(html, "html.parser")
    eps = {}
    for row in soup.select("table tr"):
        num, typ, title = (row.select_one(f"td.{c}") for c in ("Number", "Type", "Title"))
        if not (num and typ):
            continue
        m = re.match(r"\d+", num.get_text(strip=True))
        k = kind(typ.get_text(strip=True))
        if m and k:
            n = int(m.group())
            eps[n] = {"n": n, "t": k, "title": title.get_text(strip=True) if title else ""}
    return [eps[n] for n in sorted(eps)]


def parse_title(html, slug):
    h1 = BeautifulSoup(html, "html.parser").select_one("h1")
    text = re.sub(r"\s*filler list\s*$", "", h1.get_text(strip=True), flags=re.I) if h1 else ""
    return text or slug.replace("-", " ").title()


def main():
    (OUT / "shows").mkdir(parents=True, exist_ok=True)
    index, missing = [], []
    for slug in SHOWS:
        r = niquests.get(BASE + slug, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        eps = parse_episodes(r.text) if r.status_code == 200 else []
        if not eps:
            missing.append(slug)
            print(f"!! {slug}: HTTP {r.status_code}, {len(eps)} episodes parsed")
        else:
            title = parse_title(r.text, slug)
            (OUT / "shows" / f"{slug}.json").write_text(
                json.dumps({"slug": slug, "title": title, "eps": eps}, ensure_ascii=False)
            )
            index.append({"slug": slug, "title": title, "count": len(eps)})
            print(f"ok {slug}: {len(eps)} episodes")
        time.sleep(DELAY)
    index.sort(key=lambda s: s["title"].lower())
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False))
    print(f"\nWrote {len(index)} shows. Problems: {missing or 'none'}")


if __name__ == "__main__":
    main()
