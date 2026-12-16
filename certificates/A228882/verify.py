"""Check the published A228882 witness data."""
from pathlib import Path

def valid(M):
    n = len(M)
    for r in range(n):
        for c in range(n):
            v = M[r][c]
            if not isinstance(v, int) or not 1 <= v <= 5:
                return False, f"cell ({r},{c}) not a positive integer"
            nb = set()
            for dr, dc in ((-1,0),(1,0),(0,-1),(0,1)):
                rr, cc = r+dr, c+dc
                if 0 <= rr < n and 0 <= cc < n:
                    nb.add(M[rr][cc])
            miss = [k for k in range(1, v) if k not in nb]
            if miss:
                return False, f"cell ({r},{c})={v} missing neighbours {miss}"
    return True, ""


n, claimed, *rows = (Path(__file__).parent / "lower" / "witness_n10_271.txt").read_text().splitlines()
M = [list(map(int, line.split())) for line in rows]
if (int(n), int(claimed)) != (10, 271) or len(M) != 10 or any(len(row) != 10 for row in M):
    raise SystemExit("Expected a 10 by 10 matrix with claimed sum 271")
ok, reason = valid(M)
if not ok:
    raise SystemExit(reason)
if sum(map(sum, M)) != 271:
    raise SystemExit("Incorrect sum")
print("A228882 OK  matrix sum 271")
