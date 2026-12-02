from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest

import aoc

# Load by path: every year has its own day_1.py, so a plain import is ambiguous.
_spec = spec_from_file_location(
    "solution_2026_day_1", Path(__file__).parents[1] / "day_1.py"
)
solution = module_from_spec(_spec)
_spec.loader.exec_module(solution)

# Fill these in with the answers from the puzzle description.
EXPECTED_P1 = None
EXPECTED_P2 = None


def check(solve, expected):
    data = aoc.load_input(solution.__file__, "sample")
    if expected is None or not data:
        pytest.skip("add the example input and expected answer")
    assert solve(data) == expected


def test_p1_example():
    check(solution.solve_p1, EXPECTED_P1)


def test_p2_example():
    check(solution.solve_p2, EXPECTED_P2)
