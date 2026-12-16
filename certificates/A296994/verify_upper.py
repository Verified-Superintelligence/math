"""Verify the fractional cover assuming that a(16) <= 61."""
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def triangle(side):
    return [(r, c) for r in range(side) for c in range(r + 1)]


def shape_bound(points):
    origin = min(points)
    shape = {(r - origin[0], c - origin[1]) for r, c in points}
    if shape == set(triangle(16)):
        return 61  # External premise, preserved under translation.
    length = len(points)
    for dr, dc in ((1, 0), (0, 1), (1, 1)):
        if shape == {(i * dr, i * dc) for i in range(length)}:
            return {18: 8, 19: 8, 21: 9}[length]
    raise ValueError("Unrecognized cover shape")


# Every subset of the indicated size contains a three-term progression.
# The bound for length 19 also covers length 18 by inclusion.
for length, size in [(19, 9), (21, 10)]:
    for subset in combinations(range(length), size):
        if not any(2 * b - a in subset for a, b in combinations(subset, 2)):
            raise SystemExit("Segment bound failed")

data = json.loads((Path(__file__).parent / "upper" / "cover_n21_bound101.json").read_text())
if (data["n"], data["bound"], data["total"]) != (21, 101, "203/2"):
    raise SystemExit("Unexpected cover parameters")
grid = triangle(21)
coverage = [Fraction(0)] * len(grid)
total = Fraction(0)
for indices, bound, weight in data["used"]:
    if not indices or len(indices) != len(set(indices)):
        raise SystemExit("Empty shape or duplicate indices")
    if any(type(i) is not int or not 0 <= i < len(grid) for i in indices):
        raise SystemExit("Invalid point index")
    weight = Fraction(weight)
    actual = shape_bound([grid[i] for i in indices])
    if actual != bound or weight < 0:
        raise SystemExit("Incorrect shape bound or negative weight")
    total += weight * actual
    for i in indices:
        coverage[i] += weight

if min(coverage) < 1 or total != Fraction(203, 2):
    raise SystemExit("Insufficient coverage or incorrect total")
print("A296994 OK  assuming a(16) <= 61, a(21) <= floor(203/2) = 101")
