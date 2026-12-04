#!/usr/bin/env python
"""Check the age of notes in the fresh-docs cache.

Usage:
  python doccache.py check <slug> [--max-age DAYS]   -> FRESH / STALE / MISSING
  python doccache.py list [--max-age DAYS]           -> every note with its age
  python doccache.py dir                             -> print the cache directory

The cache lives in $DOC_CACHE_DIR, or ~/.claude/doc-cache by default.
Each note is <slug>.md with a `fetched: YYYY-MM-DD` line in its front matter.
"""
import argparse
import datetime as dt
import os
import re
import sys
from pathlib import Path

DEFAULT_MAX_AGE = 30
FETCHED_RE = re.compile(r"^fetched:\s*['\"]?(\d{4}-\d{2}-\d{2})", re.MULTILINE)
VERSION_RE = re.compile(r"^version:\s*['\"]?([^'\"\n]+)", re.MULTILINE)


def cache_dir() -> Path:
    env = os.environ.get("DOC_CACHE_DIR")
    return Path(env).expanduser() if env else Path.home() / ".claude" / "doc-cache"


def read_note(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    m = FETCHED_RE.search(text)
    fetched = dt.date.fromisoformat(m.group(1)) if m else None
    v = VERSION_RE.search(text)
    return fetched, (v.group(1).strip() if v else "")


def status_for(fetched, max_age):
    if fetched is None:
        return "STALE", None  # no reliable date -> treat as stale
    age = (dt.date.today() - fetched).days
    return ("FRESH" if age <= max_age else "STALE"), age


def cmd_check(slug, max_age):
    slug = slug.removesuffix(".md")
    path = cache_dir() / f"{slug}.md"
    if not path.exists():
        print(f"MISSING  {slug}  (would be {path})")
        return 2
    fetched, version = read_note(path)
    status, age = status_for(fetched, max_age)
    age_txt = f"{age} days old" if age is not None else "no fetched: date"
    ver_txt = f"  version: {version}" if version else ""
    print(f"{status}  {slug}  {age_txt} (limit {max_age}){ver_txt}  {path}")
    return 0 if status == "FRESH" else 1


def cmd_list(max_age):
    d = cache_dir()
    notes = sorted(d.glob("*.md")) if d.exists() else []
    if not notes:
        print(f"(cache is empty: {d})")
        return 0
    for p in notes:
        fetched, version = read_note(p)
        status, age = status_for(fetched, max_age)
        age_txt = f"{age}d" if age is not None else "?"
        print(f"{status:6} {age_txt:>5}  {p.stem:32} {version}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("slug")
    c.add_argument("--max-age", type=int, default=DEFAULT_MAX_AGE)
    l = sub.add_parser("list")
    l.add_argument("--max-age", type=int, default=DEFAULT_MAX_AGE)
    sub.add_parser("dir")
    a = ap.parse_args()
    if a.cmd == "check":
        sys.exit(cmd_check(a.slug, a.max_age))
    if a.cmd == "list":
        sys.exit(cmd_list(a.max_age))
    print(cache_dir())


if __name__ == "__main__":
    main()
