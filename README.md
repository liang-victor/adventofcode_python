# Advent of Code

## Setup

The project uses [uv](https://docs.astral.sh/uv/) and the Python version in
`.python-version`. Install the dependencies (uv downloads Python if needed):

    uv sync

Put your adventofcode.com `session` cookie in `.env` (git-ignored):

    SESSION_COOKIE=...

Optionally set `AOC_USER_AGENT` there too. The AoC community asks scripts to
identify themselves with a repo URL or contact address.

## Starting a day

    uv run new_day.py              # today's puzzle (during the event)
    uv run new_day.py 5            # day 5 of the latest event
    uv run new_day.py 5 -y 2024    # a specific year
    uv run new_day.py 5 --no-fetch # create files only

This creates the following, without overwriting existing files:

    YEAR/day_N.py                    solution
    YEAR/input/day_N.txt             your puzzle input (downloaded once)
    YEAR/input/day_N_example.txt     blank, paste the sample input here
    YEAR/tests/test_YEAR_day_N.py    example tests

## Solving

    uv run YEAR/day_N.py           # sample, then real input
    uv run YEAR/day_N.py sample
    uv run YEAR/day_N.py real
    uv run pytest YEAR/tests/test_YEAR_day_N.py

A solution defines `solve_p1` / `solve_p2` and ends with
`aoc.run(__file__, solve_p1, solve_p2)`. The shared `aoc` package handles the
command line and finds `input/day_N.txt` and `input/day_N_example.txt` next to
the file. `uv sync` installs it, so any year folder can import it.

Tests are skipped until you add the sample input and set `EXPECTED_P1` /
`EXPECTED_P2`.

The 2022 tests import their solutions directly, so run them from that folder:

    uv run --directory 2022 python -m pytest tests

## Puzzle inputs

Advent of Code [asks](https://adventofcode.com/about) that puzzle inputs and
puzzle text not be included in code repositories, so `input/` folders are
git-ignored. A fresh clone won't have them.
