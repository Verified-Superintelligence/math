#!/usr/bin/env python3
"""Standalone verification of the A365621 witness (no dependencies). Prints the counts quoted in the note.
Split without other changes from verify_a350547_a365621_a398429.py in DOI 10.5281/zenodo.25098600."""
import sys, itertools, math, json
from fractions import Fraction
from pathlib import Path
def ints(p): return [int(t) for t in (Path(__file__).parent / p).read_text().split()]
out = {}
# ---- A365621: 47 nonominoes dominating the 9-omino graph
v = ints('upper/a365621-n9-k47.txt'); n, k = v[0], v[1]; assert n == 9 and k == 47 and len(v) == 2 + 18*k
def canon(cells):
    best = None; cs = list(cells)
    for f in (lambda x,y:(x,y), lambda x,y:(-y,x), lambda x,y:(-x,-y), lambda x,y:(y,-x),
              lambda x,y:(-x,y), lambda x,y:(y,x), lambda x,y:(x,-y), lambda x,y:(-y,-x)):
        t = [f(x,y) for x,y in cs]; mx = min(a for a,b in t); my = min(b for a,b in t)
        t = tuple(sorted((a-mx,b-my) for a,b in t))
        if best is None or t < best: best = t
    return best
def connected(cells):
    cells = set(cells); st = [next(iter(cells))]; seen = set(st)
    while st:
        x,y = st.pop()
        for c in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if c in cells and c not in seen: seen.add(c); st.append(c)
    return len(seen) == len(cells)
level = {canon([(0,0)])}
counts = [1]
for _ in range(8):
    nxt = set()
    for p in level:
        ps = set(p)
        for x,y in p:
            for c in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if c not in ps: nxt.add(canon(ps | {c}))
    level = nxt; counts.append(len(level))
assert counts == [1,1,2,5,12,35,108,369,1285]
def nbrs(p):
    ps = set(p); res = set()
    for c in p:
        rest = ps - {c}
        cand = {(x+dx,y+dy) for x,y in rest for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))} - ps
        for d in cand:
            q = rest | {d}
            if connected(q): res.add(canon(q))
    res.discard(canon(p)); return res
D = []
for i in range(k):
    c = v[2+18*i: 20+18*i]; cells = [(c[2*j], c[2*j+1]) for j in range(9)]
    assert len(set(cells)) == 9 and connected(cells); D.append(canon(cells))
assert len(set(D)) == 47 and set(D) <= level
N = {p: nbrs(p) for p in level}
assert sum(len(x) for x in N.values()) // 2 == 29837     # edge count of the 9-omino graph, A098891(9)
cov = set(D);
for p in D: cov |= N[p]
assert cov == level
irred = all(len(set().union(*( {q} | N[q] for q in D if q != p))) < 1285 for p in D)
out['A365621'] = dict(size=47, nonominoes=1285, edges=29837, max_degree=max(len(x) for x in N.values()), irredundant=irred)
print(json.dumps(out, indent=1))
