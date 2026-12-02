from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest

import aoc

# Load by path: every year has its own day_2.py, so a plain import is ambiguous.
_spec = spec_from_file_location(
    "solution_2026_day_2", Path(__file__).parents[1] / "day_2.py"
)
solution = module_from_spec(_spec)
_spec.loader.exec_module(solution)

# Fill this in with the answer from the puzzle description.
EXPECTED_P2 = None


# Custom inputs passed straight to the solver: (id, input, expected).
P1_CASES = [
    pytest.param("roygbv", 11, id="initial_r_cycles_to_next_r"),
    pytest.param("vbgyor", 30, id="reversed"),
    pytest.param("vvvvvv", 35, id="all_v"),
]


P2_CASES = [
    pytest.param("vrvbvg", 33, id="first"),
    pytest.param("groovyyoyo", 55, id="second"),
    pytest.param("roygbvroygbvroygbv", 103, id="third"),
]


@pytest.mark.parametrize("data, expected", P1_CASES)
def test_p1_custom_input(data, expected):
    assert solution.solve_p1(data) == expected


@pytest.mark.parametrize("data, expected", P2_CASES)
def test_p2_custom_input(data, expected):
    assert solution.solve_p2(data) == expected
