#!/usr/bin/env python3
"""Scaffold an Advent of Code day and download its puzzle input.

    uv run new_day.py              # today's puzzle (during the event)
    uv run new_day.py 5            # day 5 of the latest event
    uv run new_day.py 5 -y 2024    # day 5 of 2024

Existing files are never overwritten.
"""

import argparse
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent
# Puzzles unlock at midnight EST. A fixed offset is fine: there is no DST in December.
EST = timezone(timedelta(hours=-5))
DEFAULT_USER_AGENT = "personal-aoc-input-fetcher (python-urllib)"


def last_day(year):
    return 12 if year >= 2025 else 25


def unlock_time(year, day):
    return datetime(year, 12, day, tzinfo=EST)


def read_setting(name):
    """Read a value from the environment, falling back to .env."""
    if name in os.environ:
        return os.environ[name].strip()
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text().splitlines():
            key, sep, value = line.strip().removeprefix("export ").partition("=")
            if sep and key.strip() == name:
                return value.strip().strip("\"'")
    return None


def fetch_input(year, day):
    cookie = read_setting("SESSION_COOKIE")
    if not cookie:
        raise RuntimeError("SESSION_COOKIE is not set in the environment or .env")

    request = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={
            "Cookie": f"session={cookie.removeprefix('session=')}",
            "User-Agent": read_setting("AOC_USER_AGENT") or DEFAULT_USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read()
    except urllib.error.HTTPError as error:
        hint = ""
        if error.code in (400, 500):
            hint = " (SESSION_COOKIE is probably expired or wrong)"
        elif error.code == 404:
            hint = " (puzzle not found or not unlocked yet)"
        raise RuntimeError(f"HTTP {error.code} {error.reason}{hint}") from None
    except OSError as error:
        raise RuntimeError(f"network error: {error}") from None


def create_file(path, content=""):
    if path.exists():
        print(f"  exists   {path.relative_to(ROOT)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    print(f"  created  {path.relative_to(ROOT)}")


def render(template_name, **values):
    template = Template((ROOT / "templates" / template_name).read_text())
    return template.substitute(values)


def scaffold(year, day):
    year_dir = ROOT / str(year)
    values = {"year": year, "day": day}
    create_file(year_dir / f"day_{day}.py", render("solution.py.template", **values))
    create_file(year_dir / "input" / f"day_{day}_example.txt")
    # The year in the name keeps test filenames unique, which pytest requires.
    create_file(
        year_dir / "tests" / f"test_{year}_day_{day}.py",
        render("test.py.template", **values),
    )


def save_input(year, day):
    path = ROOT / str(year) / "input" / f"day_{day}.txt"
    # Only download once. An empty file (e.g. from `touch`) counts as missing.
    if path.exists() and path.stat().st_size > 0:
        print(f"  exists   {path.relative_to(ROOT)}")
        return
    if datetime.now(EST) < unlock_time(year, day):
        unlocks = unlock_time(year, day).astimezone()
        raise RuntimeError(f"puzzle unlocks at {unlocks:%Y-%m-%d %H:%M %Z}")
    data = fetch_input(year, day)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    print(f"  fetched  {path.relative_to(ROOT)}")


def parse_args():
    now = datetime.now(EST)
    latest_year = now.year if now.month == 12 else now.year - 1

    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("day", type=int, nargs="?", help="defaults to today's puzzle")
    parser.add_argument("-y", "--year", type=int, default=latest_year)
    parser.add_argument("--no-fetch", action="store_true", help="only create files")
    args = parser.parse_args()

    if args.day is None:
        if (now.year, now.month) != (args.year, 12) or now.day > last_day(args.year):
            parser.error("there is no puzzle today, so specify a day")
        args.day = now.day
    if args.year < 2015:
        parser.error("Advent of Code started in 2015")
    if not 1 <= args.day <= last_day(args.year):
        parser.error(f"{args.year} has days 1-{last_day(args.year)}")
    return args


def main():
    args = parse_args()
    print(f"Advent of Code {args.year}, day {args.day}")
    scaffold(args.year, args.day)
    if not args.no_fetch:
        try:
            save_input(args.year, args.day)
        except RuntimeError as error:
            sys.exit(f"Could not fetch input: {error}. Re-run to retry.")


if __name__ == "__main__":
    main()
