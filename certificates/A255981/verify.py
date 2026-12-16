"""Check the published A255981 witness data."""
from pathlib import Path

from math import gcd

def direction(p, q):
    dx, dy = q[0]-p[0], q[1]-p[1]
    g = gcd(abs(dx), abs(dy))
    dx //= g; dy //= g
    if dx < 0 or (dx == 0 and dy < 0):
        dx, dy = -dx, -dy
    return (dx, dy)

def orient(a, b, c):
    v = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    return (v > 0) - (v < 0)

def on_seg(a, b, p):
    return min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])

def seg_intersect(a, b, c, d):
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    if o1 == 0 and on_seg(a, b, c): return True
    if o2 == 0 and on_seg(a, b, d): return True
    if o3 == 0 and on_seg(c, d, a): return True
    if o4 == 0 and on_seg(c, d, b): return True
    return o1 != o2 and o3 != o4 and 0 not in (o1, o2, o3, o4)

def validate(n, pts):
    k = len(pts)
    if k < 3: return "fewer than 3 vertices"
    for p in pts:
        if not (0 <= p[0] < n and 0 <= p[1] < n): return "point %r off grid" % (p,)
    if len(set(pts)) != k: return "repeated vertex"
    edges = [(pts[i], pts[(i+1) % k]) for i in range(k)]
    dirs = [direction(*e) for e in edges]
    if len(set(dirs)) != k:
        seen = {}
        for i, d in enumerate(dirs):
            if d in seen: return "edges %d and %d parallel (dir %r)" % (seen[d], i, d)
            seen[d] = i
    for i in range(k):
        for j in range(i+1, k):
            a, b = edges[i]; c, d = edges[j]
            if j == i+1 or (i == 0 and j == k-1):
                # adjacent: shared vertex; since not parallel (checked), they meet only there
                # (non-parallel lines meet in at most one point). Still verify explicitly:
                shared = b if j == i+1 else a
                other1 = a if j == i+1 else b
                other2 = d if j == i+1 else c
                if orient(shared, other1, other2) == 0 and (on_seg(shared, other1, other2) or on_seg(shared, other2, other1)):
                    return "adjacent edges %d,%d overlap" % (i, j)
                continue
            if seg_intersect(a, b, c, d):
                return "edges %d and %d intersect" % (i, j)
    return None


n, k, *rows = (Path(__file__).parent / "lower" / "witness_n8_30.txt").read_text().splitlines()
points = [tuple(map(int, row.split())) for row in rows]
if (int(n), int(k), len(points)) != (8, 30, 30) or any(len(p) != 2 for p in points):
    raise SystemExit("Expected 30 coordinate pairs on an 8 by 8 grid")
reason = validate(8, points)
if reason:
    raise SystemExit(reason)
print("A255981 OK  30 edges")
