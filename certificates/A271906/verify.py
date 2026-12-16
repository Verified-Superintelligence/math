"""Check the 39-point witness for A271906(15), DOI 10.5281/zenodo.25073611."""

from itertools import permutations
from pathlib import Path


def verify(path):
    lines = path.read_text(encoding="ascii").splitlines()
    if lines[:2] != ["15", "39"] or len(lines) != 41:
        raise ValueError("Expected headers 15 and 39 followed by 39 points")

    points = set()
    for line in lines[2:]:
        x, y = map(int, line.split())
        if not (0 <= x < 15 and 0 <= y < 15):
            raise ValueError(f"Outside the grid: {(x, y)}")
        if (x, y) in points:
            raise ValueError(f"Repeated point: {(x, y)}")
        points.add((x, y))

    # Reversing the order of the two legs at the right angle covers
    # clockwise triangles with the same counterclockwise rotation.
    for (x, y), (u, v) in permutations(points, 2):
        third = (x - (v - y), y + (u - x))
        if third in points:
            raise ValueError(f"Triangle: {(x, y)}, {(u, v)}, {third}")
    print("A271906(15) >= 39 verified: no triangle in 1,482 ordered pairs.")


if __name__ == "__main__":
    verify(Path(__file__).parent / "lower" / "a271906-n15-k39.txt")
