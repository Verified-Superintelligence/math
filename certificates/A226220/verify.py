"""Check the published A226220 witness data."""
from pathlib import Path

def nth_prime(n):
    c, k = 0, 1
    while True:
        k += 1
        if all(k % d for d in range(2, int(k ** 0.5) + 1)):
            c += 1
            if c == n:
                return k


def count(p, f, g):
    return sum(1 for i in range(p) for j in range(p) if (i * j - f[i] - g[j]) % p == 0)



lines = (Path(__file__).parent / "lower" / "witness_n11_p31_149.txt").read_text().splitlines()
n, target, p, f, g = lines
if (int(n), int(target), int(p)) != (11, 149, nth_prime(11)):
    raise SystemExit("Wrong certificate parameters")
p = int(p)
f, g = list(map(int, f.split())), list(map(int, g.split()))
if len(f) != p or len(g) != p or any(not 0 <= x < p for x in f + g):
    raise SystemExit("Invalid residue table")
if count(p, f, g) != 149:
    raise SystemExit("Incorrect count")
print("A226220 OK  149 solutions modulo 31")
