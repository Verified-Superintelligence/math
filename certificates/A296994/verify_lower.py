"""Check the published A296994 witness data."""
from pathlib import Path

def points(side):
    return [(r, c) for r in range(side) for c in range(r + 1)]

def triples(side):
    P = points(side); S = set(P); T = []
    for i, a in enumerate(P):
        for b in P[i + 1:]:
            dr, dc = b[0] - a[0], b[1] - a[1]
            if dr % 2 or dc % 2:
                continue
            if not (dr == 0 or dc == 0 or dr == dc):
                continue
            m = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
            if m in S:
                T.append((a, m, b))
    return P, T

def verify(pts, side):
    P, T = triples(side)
    S = set(P); sel = set(pts)
    if len(sel) != len(pts): return False, 'duplicate points'
    bad = [p for p in pts if p not in S]
    if bad: return False, 'off-grid %s' % bad[:3]
    for t in T:
        if all(x in sel for x in t): return False, 'violating triple %s' % (t,)
    return True, 'ok (%d points, %d triples checked)' % (len(sel), len(T))

def read_cert(path):
    lines = [l.split('#')[0].strip() for l in open(path)]
    lines = [l for l in lines if l]
    typ, n, k = map(int, lines[0].split())
    pts = [tuple(map(int, l.split())) for l in lines[1:]]
    return typ, n, k, pts


typ, n, k, pts = read_cert(Path(__file__).parent / "lower" / "witness_n21_100points.txt")
if (typ, n, k, len(pts)) != (3, 21, 100, 100):
    raise SystemExit("Wrong witness dimensions")
ok, reason = verify(pts, n)
if not ok:
    raise SystemExit(reason)
print("A296994", reason)
