"""Stress-test the two exchanges in Section 6 on deterministic dense tables.

These examples exercise the constructive step, not the general implication
from list assignments to dense tables. That implication is in the paper.
"""
from collections import Counter
from random import Random

from cover_bounds import check

# An entry is either -1 (ineligible) or an integer denoting the omitted row.
def validate(table):
    n = len(table)
    for row in table:
        check(len(row) == 2*n, "wrong number of colours")
        check(100 * row.count(-1) < n, "too many ineligible colours")
        check(100 * max(Counter(row).values()) < 68*n, "type too large")
    for col in zip(*table):
        check(100 * col.count(-1) <= 2*n, "too few eligible destinations")


def repair(table, order):
    validate(table)
    n = len(table)
    check(sorted(order) == list(range(2*n)), "initial allocation")
    slots = order[:]
    first = second = 0
    for i, a in enumerate(slots):
        p = i // 2
        if table[p][a] >= 0:
            continue
        j = next(j for j, b in enumerate(slots)
                 if table[j//2][a] >= 0 and table[p][b] >= 0)
        slots[i], slots[j] = slots[j], slots[i]
        first += 1
    check(all(table[i//2][a] >= 0 for i, a in enumerate(slots)), "first pass")

    for i in range(0, 2*n, 2):
        p = i // 2
        a, b = slots[i:i+2]
        bad = table[p][b]
        if table[p][a] != bad:
            continue
        for j in range(0, 2*n, 2):
            q = j // 2
            x, y = slots[j:j+2]
            if (table[q][a] < 0 or table[p][x] in (-1, bad)
                    or table[p][y] in (-1, bad)):
                continue
            # Keep an occupant that differs from the incoming type if possible.
            if table[q][y] == table[q][a]:
                j += 1
            slots[i], slots[j] = slots[j], slots[i]
            second += 1
            break
        else:
            raise ArithmeticError("no eligible exchange")
    check(sorted(slots) == list(range(2*n)), "bijection")
    for p, row in enumerate(table):
        x, y = slots[2*p:2*p+2]
        check(row[x] >= 0 and row[y] >= 0 and row[x] != row[y], "bad pair")
    return first, second


def main():
    rng = Random(20261230)
    totals = [0, 0]
    cases = 0
    for n in (102, 201, 301):
        for m in (3, 4, 5, 6):
            for mode in ("identical", "diagonal", "shuffled"):
                size = 2*n
                table = []
                for i in range(n):
                    if mode == "identical":
                        row = [j*m//size for j in range(size)]
                    else:
                        row = [j % m for j in range(size)]
                        if mode == "shuffled":
                            rng.shuffle(row)
                        for d in range((n-1)//100):
                            row[(2*i+d) % size] = -1
                    table.append(row)
                order = list(range(size))
                for trial in range(5):
                    if trial:
                        rng.shuffle(order)
                    result = repair(table, order)
                    totals = [x+y for x, y in zip(totals, result)]
                    cases += 1
    check(min(totals) > 0, "both passes must run")
    print(f"PASS  {cases} exchange tests, {totals[0]} eligibility swaps, "
          f"{totals[1]} type swaps")


if __name__ == "__main__":
    main()
