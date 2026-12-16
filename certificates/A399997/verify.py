"""Check the published A399997 witness data."""
from pathlib import Path

def ndiff(s):
    return len({abs(a - b) for i, a in enumerate(s) for b in s[i + 1:]})

def validate(n, elems):
    m = n * (n - 1) // 2
    if len(elems) != n: return None, f"expected {n} elements, got {len(elems)}"
    if len(set(elems)) != n: return None, "elements not distinct"
    bad = [e for e in elems if e < 0 or e > m]
    if bad: return None, f"elements out of range 0..{m}: {bad}"
    return ndiff(elems), None


# The header in the last file specifies 177. The set itself realizes 178.
for n, header, count in [(18, 131, 131), (19, 145, 145), (21, 177, 178)]:
    path = Path(__file__).parent / "lower" / f"witness_n{n}_{count}.txt"
    size, target, values = path.read_text().splitlines()
    if (int(size), int(target)) != (n, header):
        raise SystemExit("Unexpected witness header")
    actual, error = validate(n, list(map(int, values.split())))
    if error or actual != count:
        raise SystemExit(error or "Incorrect difference count")
    print(f"A399997 OK  n={n}, {actual} distinct positive differences")
