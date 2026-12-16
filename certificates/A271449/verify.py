"""Check the published A271449 witness data."""
from pathlib import Path

from math import gcd

def dclass(dx, dy):
    g = gcd(abs(dx), abs(dy)); dx //= g; dy //= g
    if dx < 0 or (dx == 0 and dy < 0): dx, dy = -dx, -dy
    return (dx, dy)

def perp(c): return dclass(-c[1], c[0])

def orient(a, b, c):
    v = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    return (v > 0) - (v < 0)

def onseg(a, b, p):
    return min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])

def seg_inter(a, b, c, d):
    """closed segments [a,b] and [c,d] share at least one point"""
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    if o1 != o2 and o3 != o4: return True
    if o1 == 0 and onseg(a, b, c): return True
    if o2 == 0 and onseg(a, b, d): return True
    if o3 == 0 and onseg(c, d, a): return True
    if o4 == 0 and onseg(c, d, b): return True
    return False

def validate(n, pts):
    """returns (ok, reason); recomputes everything."""
    k = len(pts)
    if k < 3: return False, "fewer than 3 vertices"
    for p in pts:
        if not (0 <= p[0] < n and 0 <= p[1] < n): return False, "point %s outside grid" % (p,)
    if len(set(pts)) != k: return False, "repeated vertex"
    edges = [(pts[i], pts[(i+1) % k]) for i in range(k)]
    cls = [dclass(b[0]-a[0], b[1]-a[1]) for a, b in edges]
    if len(set(cls)) != k: return False, "two edges parallel"
    s = set(cls)
    for c in cls:
        if perp(c) in s: return False, "two edges perpendicular: %s" % (c,)
    for i in range(k):
        for j in range(i+1, k):
            a, b = edges[i]; c, d = edges[j]
            if j == i+1 or (i == 0 and j == k-1):
                # Adjacent nonparallel edges meet only at their common vertex.
                continue
            if seg_inter(a, b, c, d): return False, "edges %d and %d intersect" % (i, j)
    return True, "valid simple polygon, %d edges" % k


n, k, *rows = (Path(__file__).parent / "lower" / "witness_n8_23.txt").read_text().splitlines()
points = [tuple(map(int, row.split())) for row in rows]
if (int(n), int(k), len(points)) != (8, 23, 23) or any(len(p) != 2 for p in points):
    raise SystemExit("Expected 23 coordinate pairs on an 8 by 8 grid")
ok, reason = validate(8, points)
if not ok:
    raise SystemExit(reason)
print("A271449 OK  23 edges")
