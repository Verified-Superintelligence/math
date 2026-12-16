#!/usr/bin/env python3
"""Standalone verifier for the note "A 30-point subset of the torus Z_40 x Z_40 with no
three points on a line" (OEIS A400437, a(40) >= 30).  Standard library only.

Definition used (as in the OEIS entry): a line of Z_n x Z_n is a set
    {(a + w*t1, b + w*t2) : w in Z_n}   with gcd(t1, t2, n) = 1,
i.e. a coset of a cyclic subgroup of order n.

Ancillary file format (a400437-n40-k30.txt): whitespace-separated integers;
first n, then k, then k pairs "x y" with 0 <= x, y < n, one point per row.

Usage: python3 verify.py [file]      (default: lower/a400437-n40-k30.txt next to this script)
Exit status 0 and a final line starting "OK" if and only if every check passes.
"""
import hashlib, os, sys
from itertools import combinations
from math import gcd

N_EXPECT, K_EXPECT = 40, 30
SHA_EXPECT = "be34d76752cfb75987e1617834658dd64a6d9e6768407d1f019db319163893cf"

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "lower", "a400437-n40-k30.txt")
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    toks = [int(t) for t in raw.split()]
    n, k, rest = toks[0], toks[1], toks[2:]
    assert (n, k) == (N_EXPECT, K_EXPECT), "header"
    assert len(rest) == 2 * k, "coordinate count"
    pts = [(rest[2 * i], rest[2 * i + 1]) for i in range(k)]
    assert all(0 <= x < n and 0 <= y < n for x, y in pts), "range"
    S = set(pts)
    assert len(S) == k, "duplicate point"

    # Check 1: enumerate every line from the definition, as an explicit point set.
    gens = [(t1, t2) for t1 in range(n) for t2 in range(n) if gcd(gcd(t1, t2), n) == 1]
    subgroups = {frozenset(((w * t1) % n, (w * t2) % n) for w in range(n)) for t1, t2 in gens}
    assert all(len(H) == n for H in subgroups), "subgroup order"
    lines = {frozenset(((a + x) % n, (b + y) % n) for x, y in H)
             for H in subgroups for a in range(n) for b in range(n)}
    hist = {}
    for Ln in lines:
        c = len(Ln & S)
        hist[c] = hist.get(c, 0) + 1
    incid = sum(c * m for c, m in hist.items())
    worst = max(hist)

    # Check 2 (independent of the line list): test all triples directly.  p, q, r lie on a
    # line iff for some generator (t1, t2) both q - p and r - p are multiples of (t1, t2).
    mult = {}
    for t in gens:
        mult[t] = {((w * t[0]) % n, (w * t[1]) % n) for w in range(n)}
    def collinear(p, q, r):
        d1 = ((q[0] - p[0]) % n, (q[1] - p[1]) % n)
        d2 = ((r[0] - p[0]) % n, (r[1] - p[1]) % n)
        return any(d1 in m and d2 in m for m in mult.values())
    triples = list(combinations(sorted(S), 3))
    bad = sum(1 for p, q, r in triples if collinear(p, q, r))

    # Pairs: how many of the C(k,2) pairs lie on at least one common line.
    pairs = list(combinations(sorted(S), 2))
    pairs_on_line = sum(1 for p, q in pairs if any(p in Ln and q in Ln for Ln in lines))

    # Check 3 (Lemma 1 of the note): one generator per subgroup; the line through a point
    # in direction (t1, t2) is labelled by t2*x - t1*y mod n.  First confirm the lemma on
    # every line, then count how often each label occurs among the points of S.
    reps = []
    seen = set()
    for t in gens:
        H = frozenset(mult[t])
        if H not in seen:
            seen.add(H)
            reps.append(t)
    lemma_ok = all(len({(t2 * x - t1 * y) % n for x, y in Ln}) == 1
                   for t1, t2 in reps
                   for Ln in (frozenset(((a + x) % n, (b + y) % n) for x, y in mult[(t1, t2)])
                              for a in range(n) for b in range(n)))
    evals, max_label = 0, 0
    for t1, t2 in reps:
        cnt = {}
        for x, y in pts:
            v = (t2 * x - t1 * y) % n
            cnt[v] = cnt.get(v, 0) + 1
            evals += 1
        max_label = max(max_label, max(cnt.values()))

    # Completeness: points outside S that could be added without creating a 3-point line.
    full = {Ln for Ln in lines if len(Ln & S) == 2}
    blocked = set().union(*full) - S
    addable = n * n - k - len(blocked)

    # Symbol usage per row / column (rows and columns are lines, so at most 2 each).
    rows = [sum(1 for p in S if p[0] == x) for x in range(n)]
    cols = [sum(1 for p in S if p[1] == y) for y in range(n)]

    print(f"file sha256 {sha}" + (" (matches note)" if sha == SHA_EXPECT else " (DIFFERS from note)"))
    print(f"n={n} k={k}: {len(gens)} generators, {len(subgroups)} cyclic subgroups of order {n}, "
          f"{len(lines)} lines, {incid} point-line incidences")
    print("lines by number of points of S: " +
          ", ".join(f"{c} points: {hist[c]}" for c in sorted(hist)))
    print(f"triples tested: {len(triples)}, collinear: {bad}; "
          f"pairs: {len(pairs)}, on a common line: {pairs_on_line}")
    print(f"label check: {len(reps)} directions x {k} points = {evals} evaluations, "
          f"largest number of points sharing a label: {max_label}; lemma holds on all lines: {lemma_ok}")
    print(f"points outside S: {n * n - k}; on a line with two points of S: {len(blocked)}; "
          f"addable without a 3-point line: {addable}")
    print(f"x-values used 0/1/2 times: {rows.count(0)}/{rows.count(1)}/{rows.count(2)}; "
          f"y-values used 0/1/2 times: {cols.count(0)}/{cols.count(1)}/{cols.count(2)}")
    ok = worst <= 2 and bad == 0 and max_label <= 2 and lemma_ok and sha == SHA_EXPECT and incid == k * len(subgroups)
    print(("OK" if ok else "FAIL") +
          f" n={n} k={k}: max points of S on any of the {len(lines)} lines = {worst}; "
          f"{bad} of {len(triples)} triples collinear")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
