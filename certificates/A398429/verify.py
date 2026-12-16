#!/usr/bin/env python3
"""Standalone verification of the A398429 witness (no dependencies). Prints the counts quoted in the note.
Split without other changes from verify_a350547_a365621_a398429.py in DOI 10.5281/zenodo.25098600."""
import sys, itertools, math, json
from fractions import Fraction
from pathlib import Path
def ints(p): return [int(t) for t in (Path(__file__).parent / p).read_text().split()]
out = {}
# ---- A398429: Sidon subset of B(17)
v = ints('lower/a398429-n17-k96.txt'); n, k = v[0], v[1]; X = v[2:]; assert n == 17 and k == 96 and len(X) == 96 == len(set(X))
def parts(n, m=None):
    m = m or n
    if n == 0: yield (); return
    for a in range(min(n,m), 0, -1):
        for r in parts(n-a, a): yield (a,)+r
def B(n): return {math.factorial(n)//math.prod(math.factorial(a) for a in p) for p in parts(n)}
B17 = B(17); assert set(X) <= B17
sums = {}
def sidon(X):
    s = set()
    for i,a in enumerate(X):
        for b in X[i:]:
            if a+b in s: return False
            s.add(a+b)
    return True
assert sidon(X)
maximal = all(not sidon(X+[y]) for y in B17 - set(X))
out['A398429'] = dict(size=96, B17=len(B17), B16=len(B(16)), sums=96*97//2, maximal=maximal)
print(json.dumps(out, indent=1))
