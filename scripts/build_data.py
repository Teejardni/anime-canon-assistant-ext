"""Build extension/data/ from the community data files in data-src/shows/.

Offline and standard-library only. Run from the repo root:
    python scripts/build_data.py                         # build everything in data-src/shows
    python scripts/build_data.py --src data-src/examples # try the pipeline with the fictional example
Exits with a list of problems if any data file is invalid.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_SRC = ROOT / "data-src" / "shows"
OUT = ROOT / "extension" / "data"
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def check_ranges(name, ranges, total):
    if not isinstance(ranges, list):
        return [f"'{name}' must be a list of [start, end] pairs"]
    errors, prev_end = [], 0
    for r in ranges:
        if not (isinstance(r, list) and len(r) == 2 and all(is_int(x) for x in r)):
            errors.append(f"'{name}': {r!r} is not a [start, end] pair of integers")
            continue
        a, b = r
        if a < 1 or b < a or b > total:
            errors.append(f"'{name}': {r} must satisfy 1 <= start <= end <= episodes ({total})")
        elif a <= prev_end:
            errors.append(f"'{name}': {r} overlaps the previous range or is out of order")
        else:
            prev_end = b
    return errors


def validate(show, expected_slug):
    """Return a list of problems with one show's data (empty list = valid)."""
    if not isinstance(show, dict):
        return ["file must contain a JSON object"]
    errors = []
    slug = show.get("slug")
    if not (isinstance(slug, str) and SLUG.match(slug)):
        errors.append("'slug' must be lowercase letters, digits and dashes")
    elif slug != expected_slug:
        errors.append(f"'slug' ({slug}) must match the file name ({expected_slug})")
    if not (isinstance(show.get("title"), str) and show["title"].strip()):
        errors.append("'title' is required")
    total = show.get("episodes")
    if not (is_int(total) and total >= 1):
        errors.append("'episodes' must be a whole number >= 1")
        return errors
    for key in ("filler", "mixed"):
        errors += check_ranges(key, show.get(key, []), total)
    if not errors:
        f = {n for a, b in show.get("filler", []) for n in range(a, b + 1)}
        m = {n for a, b in show.get("mixed", []) for n in range(a, b + 1)}
        if f & m:
            errors.append(f"episodes are in both 'filler' and 'mixed': {sorted(f & m)[:5]}")
    if not (isinstance(show.get("basis"), str) and len(show["basis"].strip()) >= 10):
        errors.append("'basis' is required: say how you know this (at least a short sentence)")
    if not (isinstance(show.get("updated"), str) and DATE.match(show["updated"])):
        errors.append("'updated' must be a date like 2026-12-18")
    return errors


def expand(show):
    """Ranges -> one entry per episode: [{n, t}] with t in canon / mixed / filler."""
    kinds = {}
    for t in ("mixed", "filler"):
        for a, b in show.get(t, []):
            for n in range(a, b + 1):
                kinds[n] = t
    return [{"n": n, "t": kinds.get(n, "canon")} for n in range(1, show["episodes"] + 1)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", type=pathlib.Path, default=DEFAULT_SRC)
    src = ap.parse_args().src

    problems, shows = [], []
    for path in sorted(src.glob("*.json")):
        try:
            show = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            problems.append(f"{path.name}: not valid JSON ({e})")
            continue
        errs = validate(show, path.stem)
        problems += [f"{path.name}: {e}" for e in errs]
        if not errs:
            shows.append(show)
    if problems:
        sys.exit("Fix these first:\n  " + "\n  ".join(problems))

    (OUT / "shows").mkdir(parents=True, exist_ok=True)
    for old in (OUT / "shows").glob("*.json"):
        old.unlink()  # never ship a show that was removed from the source
    index = []
    for show in shows:
        eps = expand(show)
        (OUT / "shows" / f"{show['slug']}.json").write_text(
            json.dumps({"slug": show["slug"], "title": show["title"], "eps": eps}, ensure_ascii=False)
        )
        index.append({"slug": show["slug"], "title": show["title"], "count": len(eps)})
        print(f"ok {show['slug']}: {len(eps)} episodes")
    index.sort(key=lambda s: s["title"].lower())
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False))
    # lets package.sh refuse to ship data that wasn't built from the public data-src/shows folder
    (OUT / "_source.txt").write_text(pathlib.Path(src).resolve().relative_to(ROOT).as_posix()
                                     if pathlib.Path(src).resolve().is_relative_to(ROOT) else "external")
    print(f"Wrote {len(index)} show(s) to {OUT}" + ("" if index else " (nothing found in " + str(src) + ")"))


if __name__ == "__main__":
    main()
