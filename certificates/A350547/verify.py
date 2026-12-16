#!/usr/bin/env python3
"""Standalone verification of the A350547 witness (no dependencies). Prints the counts quoted in the note.
Split without other changes from verify_a350547_a365621_a398429.py in DOI 10.5281/zenodo.25098600."""
import sys, itertools, math, json
from fractions import Fraction
from pathlib import Path
def ints(p): return [int(t) for t in (Path(__file__).parent / p).read_text().split()]
out = {}
# ---- A350547: hexagon side 9, no equilateral triangle
v = ints('lower/a350547-n9-k61.txt'); n, k = v[0], v[1]; P = [(v[2+2*i], v[3+2*i]) for i in range(k)]
assert n == 9 and k == 61 and len(v) == 2 + 2*k and len(set(P)) == 61
inhex = lambda p: max(abs(p[0]), abs(p[1]), abs(p[0]+p[1])) <= n
assert all(inhex(p) for p in P); S = set(P)
rot = lambda p, q: (p[0] - (q[1]-p[1]), p[1] + (q[0]-p[0]) + (q[1]-p[1]))   # q rotated 60 deg about p
outside = free = 0
for p in P:
    for q in P:
        if p == q: continue
        t = rot(p, q); assert t not in S, ("triangle", p, q, t)
        if inhex(t): free += 1
        else: outside += 1
# second method: squared distances over all triples (norm q^2+qr+r^2)
d2 = lambda a, b: (a[0]-b[0])**2 + (a[0]-b[0])*(a[1]-b[1]) + (a[1]-b[1])**2
assert not any(d2(a,b) == d2(b,c) == d2(a,c) for a,b,c in itertools.combinations(P,3))
H = [(q,r) for q in range(-n,n+1) for r in range(-n,n+1) if inhex((q,r))]
def ntri(T):
    T = set(T); return sum(1 for p in T for q in T if p != q and rot(p,q) in T) // 3
minadd = min(ntri(S | {x}) for x in H if x not in S)
syms = [lambda q,r:(q,r), lambda q,r:(-r,q+r), lambda q,r:(-q-r,q), lambda q,r:(-q,-r), lambda q,r:(r,-q-r), lambda q,r:(q+r,-q)]
refl = lambda q,r:(r,q)
nsym = sum(1 for f in syms for g in (None, refl) if {(f(*(g(*p) if g else p))) for p in P} == S)
out['A350547'] = dict(points=61, hexagon_points=len(H), ordered_pairs=61*60, third_outside=outside, third_free=free,
                      min_triangles_when_adding_a_point=minadd, symmetries_fixing_set=nsym)
print(json.dumps(out, indent=1))
