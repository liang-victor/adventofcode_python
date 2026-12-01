"""Advent of Code 2026, day 1: https://adventofcode.com/2026/day/1"""

import argparse
from pathlib import Path
from collections import Counter

INPUT_DIR = Path(__file__).parent / "input"


def load_data(name):
    return (INPUT_DIR / f"{name}.txt").read_text().rstrip("\n")


def parse(data):
    return Counter([int(x) for x in data.splitlines()])

def solve_p1(data):
    counts = parse(data)
    product = 1
    for n, c in counts.most_common(3):
        product *= n

    return product


def solve_p2(data):
    counts = parse(data)
    product = 1 
    for n, c in counts.most_common()[-3:]:
        product *= n
    
    return product


if __name__ == "__main__":
    inputs = {"sample": "day_1_example", "real": "day_1"}
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", choices=inputs, help="default: both")
    choice = parser.parse_args().input

    for name in [inputs[choice]] if choice else inputs.values():
        path = INPUT_DIR / f"{name}.txt"
        data = load_data(name) if path.exists() else ""
        if not data:
            print(f"{name}: missing or empty, skipping")
            continue
        print(f"{name} part 1: {solve_p1(data)}")
        print(f"{name} part 2: {solve_p2(data)}")
