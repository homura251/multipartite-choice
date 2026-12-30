"""Exact arithmetic for the covering and price estimates in the paper.

Requires Python 3.10+ and no third-party packages. This script checks finite
inequalities. It does not claim to formalize the mathematical proof.
"""
from fractions import Fraction as Q

# Rational upper bounds for the local weighted rounding factor.
G = (
    Q(0), Q(1), Q(1), Q(4, 3), Q(3, 2), Q(8, 5), Q(5, 3),
    *map(Q, ("1.734", "1.814", "1.890", "1.951", "2.002",
             "2.052", "2.100", "2.140", "2.180", "2.220")),
)
# For each s from 3 through 6: loss off the co-singleton vertex, D_1, D_other.
STABILITY = {
    3: (Q("0.01"), Q("1.04"), Q("0.20")),
    4: (Q("0.01"), Q("0.53"), Q("0.15")),
    5: (Q("0.016"), Q("0.365"), Q("0.20")),
    6: (Q("0.001"), Q("0.252"), Q("0.23")),
}
C = {s: Q(c) for s, c in enumerate(
    ("1.395", "1.544", "1.43", "1.33", "1.314",
     "1.296", "1.25", "1.22", "1.305", "1.37"), start=7)}
TAIL = Q("0.066")
GAP = Q("0.0001")


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def root_le(a, b, c):
    """Test sqrt(a) <= sqrt(b) + sqrt(c), including equality."""
    check(min(a, b, c) >= 0, (a, b, c))
    return a <= b + c or (a - b - c) ** 2 <= 4 * b * c


def check_rounding():
    count = 0
    for s in range(3, 17):
        if s <= 6:
            c = Q(s - 1, s - 2)
            loss, d1, d2 = STABILITY[s]
            bound = G[s] - loss
            check(d1 >= d2 and (s - 1) * d1 + d2 <= s * (c - 1),
                  ("stability budget", s))
            check(G[s] == Q(2 * (s - 1), s), ("co-singleton", s))
        else:
            c, bound = C[s], G[s]
            d1 = d2 = c - 1
        for r in range(1, s):
            d = d1 if r == 1 else d2
            check(bound > G[r], ("residual", s, r))
            check(root_le(c * (s - r), s * (bound - G[r]), d * G[r]),
                  ("square-root inequality", s, r))
            count += 1
    return count


def line(s, m, slope):
    return G[m] + (s - m) * slope


def check_tail():
    # At s >= 17 the slope of 1-r/s is at most 11/17^2 for 0 <= r < 12.
    check(Q(1, 17) < TAIL and Q(11, 17**2) < TAIL, "tail slopes")
    for s in range(12, 17):
        check(G[s] <= line(s, 6, TAIL) - GAP, ("tail base", s))
    for r in range(12):
        check(1 - Q(r, 17) + G[r] <= line(17, 6, TAIL) - GAP,
              ("tail induction", r))
    # Breaking long parts into groups of 100 costs strictly less than the
    # slope times 100. A harmonic bound suffices for each full group.
    check(sum(Q(1, j) for j in range(1, 101)) < 100 * TAIL - GAP,
          "long part")


def check_prices():
    # Price restrictions in the two conditional rows m=3 and m=6.
    for s, d, t_min in [(4, Q("1.49"), Q("1.32")), (5, Q("1.591"), Q("1.247"))]:
        f = (G[s] - d) / (d * (G[s] - 1))
        check((s - f) / (s - 1) > t_min, ("full columns", s))
    check(Q("0.99") + Q("0.32") * (Q(5, 2) * Q("1.49") - 3) > 1,
          "singleton versus four rows")
    d = Q("1.591")
    price = 3 * d - 4
    check(price == Q("0.773") and 1 / price <= Q("1.30"), "five-row price")
    check(1 - d / G[5] < Q(1, 160), "outside cost")
    for s in range(7, 12):
        b = line(s, 6, TAIL) - GAP
        for a in range(1, s + 1):
            check(b - G[s-a] >= Q(a, 25), ("outside occurrence", s, a))
    outside = Q(25, 160)
    check(outside <= Q("0.16"), "outside mass")
    fail = 11 * Q(3, 13)**2 + (Q("0.6") * Q("0.16") + Q("0.16")**2) / Q("1.247")**2
    check(fail < Q(2, 3), ("pair miss probability", fail))
    conditional = 2 * price + 3 * (2 / Q("1.247") - 2 * price)
    check(conditional < Q("1.73") < line(7, 6, TAIL) - GAP,
          "conditional expected price")
    return fail


def check_lines():
    # (m, slope, stronger bounds justified in the relevant branch)
    cases = [
        (3, Q(1, 6) - Q(1, 3000), {4: Q("1.49")}),
        (3, Q(1, 6) + Q(1, 3000), {1: Q("0.99")}),
        (4, Q(1, 8), {}),
        (5, Q("0.08"), {}),
        (6, Q("0.075"), {5: Q("1.591")}),
        (6, TAIL, {s: line(s, 6, TAIL) - GAP for s in range(7, 12)}),
    ]
    for m, slope, extra in cases:
        for s in range(1, 12):
            if s != m:
                check(extra.get(s, G[s]) <= line(s, m, slope) - GAP,
                      ("price line", m, slope, s))
        check(slope >= TAIL and line(12, m, slope) >= line(12, 6, TAIL),
              ("price line tail", m, slope))


def main():
    print(f"PASS  {check_rounding()} rational radical comparisons")
    check_tail()
    print("PASS  tail induction and long parts")
    fail = check_prices()
    print(f"PASS  price estimates and pair failure bound {fail} < 2/3")
    check_lines()
    print("PASS  all six supporting-line cases")


if __name__ == "__main__":
    main()
