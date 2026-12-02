"""Shared runner for Advent of Code solutions.

A solution file only defines its solvers and ends with:

    if __name__ == "__main__":
        aoc.run(__file__, solve_p1, solve_p2)

Inputs are found next to the solution: YEAR/day_N.py reads
YEAR/input/day_N.txt (real) and YEAR/input/day_N_example.txt (sample).
"""

import argparse
from pathlib import Path

SUFFIXES = {"sample": "_example", "real": ""}


def input_path(solution_file, which):
    solution = Path(solution_file).resolve()
    return solution.parent / "input" / f"{solution.stem}{SUFFIXES[which]}.txt"


def load_input(solution_file, which="real"):
    """Return the puzzle input without its trailing newline, or "" if missing."""
    path = input_path(solution_file, which)
    return path.read_text().rstrip("\n") if path.exists() else ""


def run(solution_file, *solvers):
    """Run each solver on the sample and/or real input, per the command line."""
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", choices=SUFFIXES, help="default: both")
    choice = parser.parse_args().input

    for which in [choice] if choice else SUFFIXES:
        data = load_input(solution_file, which)
        if not data:
            print(f"{which}: {input_path(solution_file, which).name} missing or empty, skipping")
            continue
        for part, solve in enumerate(solvers, start=1):
            print(f"{which} part {part}: {solve(data)}")
