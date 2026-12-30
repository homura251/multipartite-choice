"""Audit the finite inequalities in Sections 8–10 using rational arithmetic.

The loops over e and B/e below check whole intervals by affine or monotone
bounds from the proof. They are not a sampling grid for possible templates.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import factorial

from cover_bounds import G, check, root_le
from planes import check_multiplicities

CROSSING = {3: (Q(66, 19), Q(26, 19)), 4: (Q(228, 49), Q(75, 49))}
PAIR_END = {11: Q(".0048"), 15: Q(".0104"), 16: Q(".0091"),
            17: Q(".00745"), 18: Q(".00645"), 19: Q(".0029")}
L = {10: Q(".369"), 11: Q(".351"), 13: Q(4, 13), 14: Q(".298"),
     15: Q(".290"), 16: Q(".282"), 17: Q(".274"), 18: Q(".267"), 19: Q(".259")}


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

def small_example():
    k, n, ell = 2_700_000, 9_000_000, 3_666_666
    r, p = 100_000, 5_499_999
    check_multiplicities(3, k, r)
    check(27*r == k and p == 2*k+r-1 and p % 9 == 0, "affine palette")
    check(2*p == 3*ell and 3*k+9*r == n and 3*n == 10*k, "small example")
    check(-(-n//k) == 4 and p//9 == 611_111, "part cap and multiplicity")
    theta = 1750
    check(ell > 8*theta, "available pools")
    loss = max(2**(i-1)+2**4-1 for i in (1, 2, 3))
    check(loss == 19, "two-side price loss")
    q = ell-loss*theta
    eps = 1-G[3]*k/q
    check(q == 3_633_416 and 0 < eps < 1 and (1-eps)*q == k*G[3],
          "separation threshold")
    x = Q("16.05")
    check(theta*eps > x and sum(x**i/factorial(i) for i in range(31)) > n,
          "finite lower estimate of the exponential")
    check(3 + 6*G[4] == 12 and 1 + 2*G[4] == 4, "singleton and doubleton")
    check(3*Q(1, 2) == G[4] and 2*Q(2, 3) == G[3], "three-row deductions")
    check(Q(3, 2)*G[4]-2 == Q(1, 4), "four-row coefficient")


def upper_table():
    # Improve the 17-, 18- and 19-row bounds using the same radical test.
    bounds = list(G)
    for s, price, multiplier in [(17, "2.250", "1.31"),
                                 (18, "2.288", "1.32"),
                                 (19, "2.323", "1.28")]:
        c, b = Q(multiplier), Q(price)
        for r in range(1, s):
            g = bounds[r]
            check(b > g and root_le(c*(s-r), s*(b-g), (c-1)*g),
                  ("large-row radical", s, r))
        bounds.append(b)
    for s in range(20, 39):
        bounds.append(max(1-Q(r, s)+g for r, g in enumerate(bounds)))
    return bounds


def factors(m):
    return G[m]/2, Q(m, m-1), Q(m+1, 2), 1/(CROSSING[m][0]-m)


def target(m, j, e):
    p, _, _, h = factors(m)
    return G[m]-e+(j-m)*(p/m**2 + h*e)


def error_limit(bounds, m, j):
    h = factors(m)[3]
    return (bounds[j]-target(m, j, 0))/((j-m)*h-1)


def mix(i, j, u, v, a):
    return ((j-a)*u + (a-i)*v)/(j-i)


def easy_cases(bounds):
    for m, (a, y) in CROSSING.items():
        p, c, alpha, h = factors(m)
        check(y == G[m]+(a-m)*p/m**2 == (a+m-1)/(m+1), "intersection")
        check(h == (Q(19, 9) if m == 3 else Q(49, 32)), "slope coefficient")
        for i in range(1, m):
            for j in range(m+1, 39):
                if (i, j) == (3, 5):
                    continue
                u, v = G[i], bounds[j]
                if i == 1 and j in (4, 5):
                    # Apply the singleton inequality for v between 1 and G[j].
                    # The expression is affine, so use the two endpoints.
                    for t in (Q(1), v):
                        r = (G[j]-(2-G[j])*t)/(2*(G[j]-1))
                        check(mix(i, j, r, t, a) <= y, ("singleton", m, j, t))
                        check(mix(i, j, r, t, m) < G[m], ("singleton gap", m, j, t))
                    continue
                check(mix(i, j, u, v, a) <= y, ("direct", m, i, j))
                check(mix(i, j, u, v, m) < G[m], ("endpoint", m, i, j))
            check((y-G[i])/(a-i) >= p/m**2, ("easy slope", i, m))
        # The two rows for m=3 use j>=14, those for m=4 use j>=38.
        start = 14 if m == 3 else 38
        check(Q(1, start) < p/m**2, ("tail slope", m))
        for j in range(start, 39):
            check(bounds[j] <= target(m, j, 0), ("tail base", m, j))
        check(Q(37, 38**2) < p/m**2, "tail derivative")
    # For the omitted i=3,j=5 at m=4 the crude bound is strict at a=m.
    check(mix(3, 5, G[3], G[5], 4) < G[4], "gap at four")


def coefficient(i, j):
    z = Q(i, i-1)*G[j]
    check(2 < z < 3, ("charge range", i, j))
    return Q(3*(i+1), 2)*(z-2)/(3-z)


def charge_cases(bounds):
    # At e=0 the implied upper bound is G[m]. At the other endpoint
    # it must be at most V_j(E_j) = g_j. All comparisons are affine.
    for m, last in [(3, 10), (4, 14)]:
        for j in range(m+1, last+1):
            if (m, j) == (4, 5):
                continue
            end = error_limit(bounds, m, j)
            check(end > 0 and G[m]+coefficient(m, j)*end <= G[j],
                  ("transfer line", m, j))
            check(G[m]-end > G[m-1], ("pinned", m, j))
            if m == 3:
                check(G[j] <= 2, "full type on three")
            else:
                check(G[j] <= Q(3, 2)*(G[m]-end), "full type on four")
    cut = Q("1.584")
    check(cut == G[5]-Q(".016") and 3*cut-4 > Q(3, 4), "five-row pin")
    for i, mult in [(3, 81), (4, 32)]:
        k = coefficient(i, 5)
        check(k == (4 if i == 3 else Q(15, 13)), ("charge slope", i))
        u0 = (75*(5-i)-mult*G[5])/17
        check(u0 == Q(i+3, 5), "first price needed")
        # The sharper pinning thresholds are 1 and 4/3, respectively.
        check(u0 >= G[i-1], "small side pin")
        for v in (G[i], cut):
            check(17*(G[i]-(v-G[i])/k)+mult*v <= 75*(5-i),
                  ("below cutoff", i, v))
        b, c, p = Q(1, 4), Q(i, i-1), Q(3, 4)
        check(Q(i+1, 2)*u0-(i-1) >= b, "first charge")
        check(3*p-b >= G[5] and u0-c*b >= p-b and
              u0+p-(c-1)*b >= G[5], "joint charge")
        check(G[5]-(c*G[5]-2)*b < cut, "above cutoff")


def covering_bounds():
    # Tangent between consecutive integer degrees, as in Hall et al.
    for r, z in L.items():
        d = int(r*z)
        if r == 13:
            check(z < Q(1, 3) and r*z == 4, "replication bound")
            continue
        check(d*z > 1, ("degree domain", r))
        f = lambda i: (i-1)/(i*z-1)
        check((d+1-r*z)*f(d)+(r*z-d)*f(d+1) > r, ("pair-covering", r))


def deletion_steps(m, j, end, low, high):
    """Certify the entire rectangle 0 <= e <= end, low*e <= B <= high*e."""
    p, c, alpha, h = factors(m)
    lam = p/m**2+h*end
    outside = high*end/lam
    denominator = p-(alpha-(m-1)*low)*end
    check(alpha-(m-1+p)*low >= 0 and denominator > 0, "mass monotonicity")
    upper_mass = (1-low*end)/denominator
    check(c*alpha >= (m+1)*high, "excess budget monotonicity")
    total = toll = Q(0)
    for step in (1, 2, 3):
        block = L[j-step+1]
        cutoff = target(m, j, end)/2
        check(m*block >= 1 and cutoff <= G[m]-end, "full-column domain")
        check(p-(m-1)*block*(G[m]-end)+(m*block-1)*cutoff <= 0, "full-column slope")
        check(target(m, j, 0)-toll > 2*p, ("positive cutoff", m, j, low, step))
        diff = (target(m, j, end)-toll)/2 - p + (alpha-(m-1)*high)*end
        check(diff > 0, "price gap")
        bound1 = 1-(1-block)*c-block*(alpha*c-(m+1)*low)*end/diff
        bound2 = 1-(1-block)*upper_mass
        z = min(bound1, bound2)
        check(z > 0, ("required outside mass", m, j, low, step))
        total += z
        if total > outside:
            return step
        toll += high*end/z
    raise ArithmeticError(("outside bound", m, j, low, high, total, outside))


def outside_checks(bounds):
    for m, start, stop in ((3, 11, 13), (4, 15, 37)):
        p, c, alpha, h = factors(m)
        for j in range(start, stop+1):
            e = error_limit(bounds, m, j)
            if j in PAIR_END and j != 19:
                cap = PAIR_END[j]
            elif j in (12, 13):
                cap = Q(".003")
            elif j == 19:
                cap = Q(".0055")
            else:
                cap = Q(".009") if j <= 28 else Q(".004")
            check(0 < e <= cap, ("error endpoint", m, j, e))
            check(G[m]-e > G[m-1], "pinning")
            # Buying a type on a rows leaves j-a rows. If fewer than m
            # remain, the local table lies below the extrapolated line.
            for r in range(m):
                check(bounds[r] <= target(m, r, cap), ("outside price", j, r))
    for j, end in PAIR_END.items():
        m = 3 if j == 11 else 4
        width = 1/(12*G[m])
        steps = [deletion_steps(m, j, end, i*width, (i+1)*width) for i in range(12)]
        record = "".join(map(str, steps))
        printed = {11: "111122222222", 15: "112222222222", 16: "122222222333",
                   17: "122222233333", 18: "222333333333", 19: "222222222333"}
        check(record == printed[j], ("stopping table", j, record))
        print(f"PASS  j={j}: 12 intervals, steps " + record)


def triple_checks():
    for m, first, last, e, fail, increase in [
        (3, 12, 13, ".003", ".64", "1.6"),
        (4, 19, 19, ".0055", ".362", ".8"),
        (4, 20, 28, ".009", ".68", ".8"),
        (4, 29, 37, ".004", ".68", ".8"),
    ]:
        p, c, alpha, h = factors(m)
        e, fail, increase = Q(e), Q(fail), Q(increase)
        d = 1-p+alpha*e
        y = e/G[m]/(p/m**2+h*e)
        check(y < 1 and (last-1)*d**3+(d+p*y)**3 < fail, "triple failure")
        # T >= (m - e / ((G[m]-e)*(G[m]-1))) / (m-1).
        a = 1/((G[m]-e)*(G[m]-1))
        check(3*p*a/(m-a*e) <= increase, "triple mean")
        slope = (increase+3*alpha*fail)/(1-fail)
        begin = PAIR_END[19] if first == 19 else Q(0)
        for x in (begin, e):
            check(3*p+slope*x <= target(m, first, x),
                  ("conditional expectation", m, first, x))


def main():
    four_rows()
    small_example()
    print("PASS  four-row classification and 9,000,000-vertex counterexample")
    bounds = upper_table()
    easy_cases(bounds)
    charge_cases(bounds)
    covering_bounds()
    outside_checks(bounds)
    triple_checks()
    print("PASS  two crossovers, price deductions, pair and triple estimates")


if __name__ == "__main__":
    main()
