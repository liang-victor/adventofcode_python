"""Advent of Code 2026, day 2: https://adventofcode.com/2026/day/2"""

import aoc
from itertools import cycle

RAINBOW = "roygbv"


def solve_p1(data):
    waypoints = cycle(RAINBOW)
    next(waypoints)
    distance_travelled = []
    for target in data:
        travel = 0
        while True:
            travel += 1
            position = next(waypoints)
            if position == target:
                break
        distance_travelled.append(travel)

    return sum(distance_travelled)


def solve_p2(data):
    reordered = []
    for waypoint in RAINBOW[0] + RAINBOW[-1:0:-1]:
        reordered.extend((t for t in data if t == waypoint))
    return solve_p1(reordered)


if __name__ == "__main__":
    aoc.run(__file__, solve_p1, solve_p2)
