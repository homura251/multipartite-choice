"""Finite rational checks for the two-size arguments in Sections 8–10.

The Mills values used here are inputs from the cited literature. The case
of four blocks has an independent elementary proof in the manuscript.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import factorial

from cover_bounds import G, TAIL, check
from planes import check_multiplicities

L = {4: Q(3, 5), 5: Q(5, 9), 6: Q(1, 2), 7: Q(3, 7),
     8: Q(5, 12), 9: Q(2, 5), 10: Q(3, 8), 11: Q(5, 14)}
CROSSING = Q(66, 19)
VALUE = Q(26, 19)


def four_rows():
    """Enumerate all four distinct incomparable rows of sizes 2 and 3."""
    def canonical(rows):
        return min(tuple(sorted(sum(1 << p[i] for i in range(4) if r >> i & 1)
                                for r in rows)) for p in permutations(range(4)))

    shapes = set()
    for rows in combinations([r for r in range(16) if 2 <= r.bit_count() <= 3], 4):
        if all(a & b not in (a, b) for a, b in combinations(rows, 2)):
            shapes.add(canonical(rows))
    triangle_pendant = (3, 5, 6, 9)
    triple = (7, 9, 10, 12)
    standard = (7, 11, 13, 14)
    even_cycle = (3, 6, 12, 9)
    patterns = (triangle_pendant, triple, standard, even_cycle)
    check(shapes == {canonical(rows) for rows in patterns}, "four-row shapes")
    check(all(sum((-1)**i for i in range(4) if r >> i & 1) == 0
              for r in even_cycle), "cycle has dependent columns")
    witnesses = [
        (triangle_pendant, [Q(1, 2)]*4, {3: Q(1, 4), 5: Q(1, 4), 14: Q(1, 4)}),
        (triple, [Q(1, 3)]*3+[Q(2, 3)],
         {9: Q(2, 9), 10: Q(2, 9), 12: Q(2, 9), 7: Q(1, 9)}),
    ]
    for rows, masses, covers in witnesses:
        for r in rows:
            check(sum(x for i, x in enumerate(masses) if r >> i & 1) == 1, rows)
            check(all(r & cover for cover in covers), "cover hits all rows")
        for i, mass in enumerate(masses):
            check(sum(y for c, y in covers.items() if c >> i & 1) <= mass, rows)
        check(sum(covers.values()) >= Q(3, 4), "nonstandard factor")
    check(10 + 47*Q(68, 47) == 78, "singleton and four rows")
    # 65 + 22v - 30/v is increasing in v.
    check(65 + 22*G[4] - 30/G[4] == 78, "maximum at v=3/2")
    check(5 + 13*Q(10, 7) <= 24 and 39 - Q(21, 2)*Q(10, 7) <= 24,
          "singleton at 19/6")
    check(1 + Q(7, 12)*(G[4]-1) < G[3], "two rows at 19/6")
    # The three-row test needs only these separate endpoint bounds.
    ell = L[4]
    check((G[4]-G[3]) / (1-ell) <= Q(2, 3), "outside prices")
    check((1-ell)*Q(9, 10) < ell, "positive outside coefficient")
    for e in (Q(0), Q(1, 30)):
        for v in (G[3]+5*e, G[4]):
            s, p, u = v/2, Q(2, 3)-2*e, G[3]-e
            check(0 <= s-(s-p)/ell <= 2*(u-s), "four-row allowance")
            check(3*s/2-(s-p)/(2*ell) == 1+(v-G[3]-5*e)/3, "four-row sign")


def small_example():
    k, n, ell = 11_999_880, 37_999_620, 16_147_986
    r, p = 222_220, 24_221_979
    check_multiplicities(3, k, r)
    check(54*r == k and p == 2*k+r-1 and p % 9 == 0, "affine palette")
    check(2*p == 3*ell and 3*k+9*r == n and 6*n == 19*k, "small example")
    check(-(-n//k) == 4 and p//9 == 2_691_331, "part cap and multiplicity")
    theta = 4_000
    check(ell > 8*theta, "available pools")
    loss = max(2**(i-1)+2**4-1 for i in (1, 2, 3))
    check(loss == 19, "two-side price loss")
    q = ell-loss*theta
    eps = 1-G[3]*k/q
    check(q == 16_071_986 and 0 < eps < 1 and (1-eps)*q == k*G[3],
          "separation threshold")
    x = Q(35, 2)
    check(theta*eps > x and sum(x**i/factorial(i) for i in range(31)) > n,
          "finite lower estimate of the exponential")


def first_cases():
    check(G[3] + Q(2, 27)*(CROSSING-3) == VALUE == Q(1, 2)+CROSSING/4,
          "meeting point")
    check(Q(75, 47) > Q("1.591") and 29 + 47*Q(75, 47) == 104,
          "singleton and five rows")
    check(29*(1-Q("0.247")*Q("0.773")) + 47*G[5] < 104, "five-row case")
    for j in range(4, 17):
        if j >= 6:
            check(G[j] <= 1 + Q(7*(j-1), 47), ("one row", j))
        check(G[j] <= 1 + Q(j-2, 4), ("two rows", j))
        if j >= 14:
            check(G[j] <= Q(2*(j+15), 27), ("three-row base", j))
    check(TAIL < Q(7, 47) < Q(1, 4), "one-row and two-row tails")
    check(Q(1, 17) < Q(2, 27) and Q(13, 17**2) < Q(2, 27), "three-row tail")
    for r in range(14):
        check(1-Q(r, 17)+G[r] <= Q(64, 27), ("induction at 17", r))
    for i in (1, 2):
        for j in range(4, 12):
            if (i, j) != (1, 4):
                check((j-3)+(3-i)*G[j] < (j-i)*G[3], "strict gap at three")
    check(10+47*G[4] > 78 and min(L.values()) > Q(1, 3), "strict gap")


def e_max(j):
    base = Q(2*(j+15), 27)
    return (G[j]-base)*9/(19*j-66)


def four_split():
    check(e_max(4) == Q(1, 12), "four-row range")
    # Since each side has degree at most two, three evaluations suffice
    # for the two polynomial identities.
    for e in (Q(0), Q(1, 24), Q(1, 12)):
        u, p, v = G[3]-e, Q(2, 3)-2*e, Q(38, 27)+Q(10, 9)*e
        theta = Q(5, 9)-5*e
        check(0 < theta < 1 and u-3*p/2 >= G[4]-2*p, "split truncation")
        b = Q(3, 2)*theta*p-1
        check(b + Q(3, 4)*(1-theta)*v == Q(2, 81)-Q(55, 54)*e+Q(115, 6)*e**2,
              "nonstandard quadratic")
        check(b + Q(2, 3)*(v-2*theta*p) == Q(5, 3)*e**2, "standard quadratic")
    check(Q(55, 54)**2 < 4*Q(2, 81)*Q(115, 6), "negative discriminant")


def pair_cover_estimates():
    for j in range(4, 14):
        check(0 < e_max(j) <= Q(1, 12), ("range", j))
    for j, lower in enumerate((13, 41, 34, 41, 36, 19, 7), start=5):
        ell = L[j]
        end = e_max(j)
        values = []
        for e in (Q(0), end):
            u, p = G[3]-e, Q(2, 3)-2*e
            slope = Q(2, 27)+Q(19, 9)*e
            s = (u+(j-3)*slope)/2
            check(s*(1-ell) >= slope, ("outside", j, e))
            check(0 <= s-(s-p)/ell <= s-(s-Q(2, 3))/ell <= 2*(u-s),
                  ("allowance", j, e))
            check((s-p)/slope == Q(j-3, 2)+3*e/(2*slope), "monotone ratio")
            values.append(3*s/2-(s-p)/(2*ell)-1)
        ratio = (1-ell)*(s-p)/(ell*slope)
        gap = min(values)-3*end/4*max(0, ratio-1-1/ell)
        check(gap >= Q(lower, 1000), ("table entry", j, gap))


def triple_cover_estimates():
    end = Q("0.003")
    check(max(e_max(12), e_max(13)) < end, "last cases")
    u, p = G[3]-end, Q(2, 3)-2*end
    lo, hi, outside = Q("1.496"), Q("1.514"), Q("0.031")
    check(lo <= (3-3*end/u)/2 and 1/p < hi and 3*end/4*Q(27, 2) < outside,
          "palette mass")
    check(13*((hi-1+outside)/lo)**3 < Q("0.64"), "triple failure")
    check(2/(u-end) <= Q("1.6"), "expected price")
    check(Q("7.6")/Q("0.36")-6 <= 18, "conditional expectation")


def main():
    four_rows()
    small_example()
    print("PASS  four-row classification and example with 37,999,620 vertices")
    first_cases()
    four_split()
    pair_cover_estimates()
    triple_cover_estimates()
    print("PASS  crossing at 66/19, two-price split, 7 pair bounds and triple estimate")


if __name__ == "__main__":
    main()
