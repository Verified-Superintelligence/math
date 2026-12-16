#!/usr/bin/env python3
"""Standalone check of the two Sidon sets in the note on OEIS A309370 (standard library only).

Definition. For a, b in {0,1}^n let a+b be the componentwise sum over the integers, a vector
in {0,1,2}^n. A set S of vectors is Sidon if a+b = c+d with a,b,c,d in S forces {a,b} = {c,d}.

File format (a309370-n10-k67.txt, a309370-n11-k93.txt): line 1 is n, line 2 is k, then k
lines, each one vector written as n characters 0/1 (coordinates 1..n left to right).

Checks, for each file:
  1. header, k distinct vectors of length n over {0,1};
  2. the k(k+1)/2 sums a+b over unordered pairs {a,b}, a=b allowed, are pairwise distinct
     (equivalent to the definition: two different unordered pairs with equal sum are exactly
     a nontrivial solution);
  3. second method: the k(k-1) differences a-b over ordered pairs a != b, vectors in
     {-1,0,1}^n, are pairwise distinct (a+b=c+d iff a-c=d-b);
  4. third method, straight from the definition: for every ordered triple (a,b,c) with
     c not in {a,b}, the vector a+b-c is not in S;
  5. maximality: how many of the 2^n - k other vectors can be added keeping the set Sidon.
Prints one line with every count quoted in the note; exits nonzero on any failure.
Usage: python3 verify.py   (the two files are read from lower/ next to this script)"""
import hashlib, itertools, json, os, sys

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lower")
FILES = [("a309370-n10-k67.txt", 10, 67), ("a309370-n11-k93.txt", 11, 93)]


def load(name, n, k):
    raw = open(os.path.join(HERE, name), "rb").read()
    lines = raw.decode("ascii").split()
    assert int(lines[0]) == n and int(lines[1]) == k, "header"
    rows = lines[2:]
    assert len(rows) == k, "number of vectors"
    assert all(len(r) == n and set(r) <= {"0", "1"} for r in rows), "vector format"
    S = [tuple(int(ch) for ch in r) for r in rows]
    assert len(set(S)) == k, "repeated vector"
    return S, hashlib.sha256(raw).hexdigest()


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def sums_distinct(S):
    seen = set()
    for i, a in enumerate(S):
        for b in S[i:]:
            s = add(a, b)
            if s in seen:
                return None
            seen.add(s)
    return seen


def check(name, n, k):
    S, digest = load(name, n, k)
    sums = sums_distinct(S)
    assert sums is not None, "two pairs with the same sum"
    assert len(sums) == k * (k + 1) // 2
    diffs = {sub(a, b) for a in S for b in S if a != b}
    assert len(diffs) == k * (k - 1), "repeated difference"
    inS = set(S)
    triples = 0
    for a in S:
        for b in S:
            ab = add(a, b)
            for c in S:
                if c != a and c != b:
                    triples += 1
                    assert sub(ab, c) not in inS, "nontrivial solution"
    # maximality: v can be added iff the new sums v+s (s in S) and v+v are new and distinct
    addable = 0
    for v in itertools.product((0, 1), repeat=n):
        if v in inS:
            continue
        new = [add(v, s) for s in S] + [add(v, v)]
        if len(set(new)) == len(new) and not any(t in sums for t in new):
            addable += 1
    weights = sorted(sum(v) for v in S)
    return {
        "file": name, "n": n, "size": k, "sha256": digest,
        "unordered_pairs_sums_distinct": len(sums), "possible_sums_3^n": 3 ** n,
        "ordered_pairs_differences_distinct": len(diffs),
        "triples_checked": triples,
        "other_vectors": 2 ** n - k, "addable_vectors": addable,
        "min_weight": weights[0], "max_weight": weights[-1],
        "contains_zero_vector": (0,) * n in inS, "contains_all_ones": (1,) * n in inS,
    }


def main():
    out = [check(*f) for f in FILES]
    print("OK " + json.dumps(out, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
