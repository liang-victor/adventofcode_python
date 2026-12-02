"""Advent of Code 2026, day 1: https://adventofcode.com/2026/day/1"""

from collections import Counter

import aoc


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
    aoc.run(__file__, solve_p1, solve_p2)
