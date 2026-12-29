"""Generate and audit the finite incidence data for the lower bound.

A point indexes a group of identical colours. Lines index excluded groups.
Every count is exact even for the explicit graph with 10**110 parts.
"""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json

from cover_bounds import check


def make_plane(m):
    if m not in (3, 4, 5):
        raise ValueError("Only the three field orders in the paper are used.")

    def add(x, y):
        return x ^ y if m == 4 else (x + y) % m

    def multiply(x, y):
        if m != 4:
            return (x * y) % m
        # Two bits represent constant and linear coefficients over F_2.
        # Reduce z^2 to z+1 modulo z^2+z+1.
        raw = (x if y & 1 else 0) ^ ((x << 1) if y & 2 else 0)
        return raw ^ 0b111 if raw & 4 else raw

    vertical = [[m*x+y for y in range(m)] for x in range(m)]
    lines = vertical + [
        [m*x+add(multiply(a, x), b) for x in range(m)]
        for a in range(m) for b in range(m)
    ]
    return {"order": m, "small_part": vertical, "large_part": lines}


def audit(data):
    """Use only the incidence lists. No field operations enter these checks."""
    m = data["order"]
    points = set(range(m*m))
    small = list(map(frozenset, data["small_part"]))
    big = list(map(frozenset, data["large_part"]))
    check(len(small) == m and len(big) == m*(m+1), "part sizes")
    check(len(set(big)) == len(big) and set(small) <= set(big), "line set")
    check(all(len(line) == m and line <= points for line in big), "line size")
    check(set().union(*small) == points, "small part needs >=2 colours")
    check(all(sum(a in line and b in line for line in big) == 1
              for a, b in combinations(points, 2)), "unique line")
    # Two different colours may have the same point, so include repetitions.
    count = 0
    for a, b in combinations_with_replacement(points, 2):
        check(any(a in line and b in line for line in big), ("unblocked", a, b))
        count += 1
    check(any(all(not set(triple) <= line for line in big)
              for triple in combinations(points, 3)), "noncollinear triple")
    return count


def check_multiplicities(m, k, r):
    p = 2*k+r-1
    b = p - (-(-p//m)) + 1
    low = p - m*(-(-p//(m*m))) + 1
    check(low >= b - (m-1), "rounding loss")
    check((k-r)*m + r*m*(m+1) == m*k + m*m*r, "order")
    check(2*(k-r) + 3*r == p+1, "colour shortage")
    if p % (m*m) == 0:
        check(b == low, "aligned multiplicities")
        check(p - m*(p//(m*m)) == b-1, "exact list length")


def main():
    for m in (3, 4, 5):
        plane = make_plane(m)
        if m in (3, 5):
            cert = Path(__file__).with_name(f"order{m}.json")
            supplied = json.loads(cert.read_text(encoding="utf-8"))
            check(supplied == plane, "recorded incidence certificate")
            plane = supplied
        count = audit(plane)
        # Each residue of p modulo m^2 occurs in this interval.
        for r in range(1, m*m+1):
            check_multiplicities(m, 2*m*m, r)
        print(f"PASS  order {m}: {len(plane['large_part'])} lines, "
              f"{count} blocked pairs including repetitions")

    k = 10**110
    n, p = 5*k+25, 2*k
    check_multiplicities(5, k, 1)
    check(k % 25 == 0 and 25 * 10**24 <= k, "Theorem 2 applies")
    check(-(-n//k) == 6 and (n-5*k)//25 == 1, "two different bounds")
    check(p - (p+4)//5 + 1 == 8*k//5+1, "large upper bound")
    check(p-1 - (p-1+4)//5 + 1 == 8*k//5, "bounded upper bound")
    print("PASS  explicit k=10^110: n=5k+25, target 6, required 30, gap 1")


if __name__ == "__main__":
    main()
