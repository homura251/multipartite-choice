"""Check the uniform numerical estimates with exact rational arithmetic.

All dimensional quantities in this file are divided by k. Endpoints use the
minimum residual k. For the exponential tail the worst endpoint follows by
differentiation, then a rational upper bound on log suffices.
"""
from fractions import Fraction as Q
from math import comb

from cover_bounds import G, check

K = 10**110
MIN_K = K // 100
U = Q(1, MIN_K)             # An upper bound on 1/k.
EPS = Q(1, 10**22)
ETA = Q(1, 10**10)
H_MIN = Q(1, 10**54)
DELTA = Q(1, 10**5)
EX_PARTS = Q(1, 10**10)
EX_ROWS = Q(1, 10**9)
H_EXTRA = Q(2, 10**9)
D_MISS = Q(2, 10**8)
X_MISS = Q(3, 10**6)
Z_MAX = Q(5, 10**6)


def separation():
    radius = Q(1, 10**24)
    check(100 * radius == EPS, "scale after peeling")
    check(radius/2 + Q(1, K) <= radius, "negative r after rounding")
    check(Q(1, 3) - radius - Q(1, K) > Q(5, 100) + radius,
          "distinct colours after many common parts")
    check(2**100 * (H_MIN + U) < EPS and 2*U <= EPS, "reserve and trimming")
    # e^t - 1 <= t + (2/3)t^2 from sum_{n>=2} t^(n-2)/n! <= 1/(2(1-t)).
    check(1 / (2 * (1 - EPS)) <= Q(2, 3), "exponential moment")
    exponent = H_MIN * EPS**2 / 3
    check(exponent * MIN_K > 2, "tail/log ratio monotone")
    # log(14) < 3 and log(10) < 3, since 1+3+9/2+27/6+81/24 > 14.
    check(1 + 3 + Q(9, 2) + Q(27, 6) + Q(81, 24) > 14, "e^3")
    check(exponent * MIN_K > 3 * (1 + 2*108), "union bound at endpoint")
    check(6 * EPS / ETA < EX_PARTS, "exceptional parts")
    check(6 * EX_PARTS + EPS < EX_ROWS, "exceptional rows")


def near_case(m):
    g = G[m]
    lo, hi = g - 2*EPS, g + EPS               # Bounds on ell/k.
    q = g - 4*EPS                             # Lower bound on q/k.
    check(g == 2 * Q(m - 1, m), ("density", m))
    check(Q(m - 1, m) * (2 - EPS - U) >= lo, ("negative shift", m))
    check(lo - EPS - U >= q, ("trimming", m))
    check(Q(m - 1, m) * (2 + EPS) + U <= hi, ("list size", m))
    check(hi < 2 and m + EPS < 7, ("universe", m))
    check(g + Q("0.167") * EPS - (1 - EPS) * q <= 6*EPS, ("deficit", m))
    check(Q(m + 1, 2)*g - (m-1) == g/2 and Q(m+1, 2) <= 4, ("prices", m))
    h_lo = 2 - 6*EPS
    h_hi = 2 + H_EXTRA
    check(m*q/(m-1) >= h_lo, ("high-price lower", m))
    check(hi/(g/2 - 4*ETA) < h_hi, ("high-price upper", m))
    check((m-1)*h_hi - m*q < D_MISS, ("non-core colours", m))
    type_lo, type_hi = Q(2, m) - Q(1, 10**6), Q(2, m) + Q(1, 10**6)
    check(h_lo - hi - D_MISS >= type_lo, ("type lower", m))
    check(h_hi - q <= type_hi, ("type upper", m))
    check(D_MISS / (Q("0.01") - EX_PARTS) < X_MISS, "incidence count")
    x_lo = 2 - Q(4, 10**6)
    check(h_lo - X_MISS >= x_lo, "retained palette")
    check(2 + EPS - x_lo <= Z_MAX, "outside representatives")
    check(type_lo - X_MISS > Z_MAX and 1 - EX_PARTS > Z_MAX, "partners")
    check((lo - 2*Z_MAX - EX_ROWS) / h_hi >= 1 - Q(1, m) - DELTA,
          ("density for exceptional parts", m))
    remaining = Q("0.999")
    check(1 - Z_MAX - EX_PARTS >= remaining, "remaining regular parts")
    check(Q("0.99") - Z_MAX >= Q("0.98"), "eligible destinations")
    check(2 - D_MISS/remaining > Q("1.99"), "eligible colours")
    check(type_hi / remaining < Q("0.68"), "largest type")
    check(Q("1.99") - Q("0.68") - 2 * Q("0.02") > 1, "exchange")


def exceptional_cover(m):
    u = Q(1, m) + DELTA
    s = m*(m+1) - 1
    check((m-1)*u < 1, "common colour")
    check(comb(s, 2)*m*DELTA < Q(1, m) - s*DELTA, "cover by two")
    check((2*m*m + m)*u**3 < 1 and 2*u < 1, "random cover for t >= 3")
    # All residues of the floor in B_m. Larger arguments translate by m.
    for a in range(1, m+1):
        b = (a-1)*(m-1)//m + 1
        check((m-1)*a - m < m*b <= (m-1)*a + m, "rounding")
        check(m*b > (m-1)*(a-1), "union lower bound")
        check((a+1)*(m-1)//m + 1 >= b+1, "peeling")
        check(b == -(-((m-1)*a-m+2)//m), "ceiling identity")


def signed_allowances(m):
    # Both linear bounds on t(s). Above m, increasing s by m^2
    # raises t by one and each right hand side by at least one.
    for s in range(1, m + m*m):
        t = 2 + (s-m)//(m*m)
        for divisor in (m-1, m*m):
            check((t-2)*divisor <= s-m, ("allowance", m, s, divisor))
    # Shrink b parts by D vertices. Test all residues of D modulo m-1,
    # b modulo m and k modulo m, including the large threshold itself.
    for d in range(1, m*(m-1) + 1):
        b = (d + m-2)//(m-1)
        check(-b == (-d)//(m-1) and b <= d <= b*(m-1), ("shrink", m, d))
        for k in range(K, K+m):
            p = 2*k-b-1
            minimum = p - (p+m-1)//m
            check(minimum == (m-1)*p//m, ("left minimum", m, k, d))
            check(2*(k-b)+b == p+1, "shortage on shrunken parts")


def main():
    separation()
    print("PASS  separation, exponential tail and exceptional set bounds")
    for m in range(3, 7):
        near_case(m)
        exceptional_cover(m)
        signed_allowances(m)
        print(f"PASS  m={m}: signed shifts, palette, exceptional cover, exchanges")


if __name__ == "__main__":
    main()
