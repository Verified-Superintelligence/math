"""Check attainment of the order-16 minimum determinant in DOI 10.5281/zenodo.25125745."""

SEQUENCE = "A403326"
ROW = (16, 1, 15, 10, 4, 13, 2, 14, 3, 12, 5, 11, 6, 9, 7, 8)
EXPECTED = -1284359304147477053976


def determinant(b, row):
    if sorted((b,) + row) != list(range(1, 18)):
        raise ValueError("Expected a permutation of 1 through 17")
    # First-row expansion of each leading principal minor, starting at D_0.
    d = [1]
    for m in range(1, 17):
        d.append(sum((-b)**j * row[j] * d[m - j - 1] for j in range(m)))
    return d[16]


def check():
    value = determinant(17, ROW)
    if value != EXPECTED:
        raise ValueError(f"{SEQUENCE}: expected {EXPECTED}, got {value}")
    print(f"{SEQUENCE} witness at order 16: {value}")


if __name__ == "__main__":
    check()
    print("The value is attained. This check does not establish extremality.")
