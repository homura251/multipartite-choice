"""Run the finite checks with the standard library only."""
import sys

sys.dont_write_bytecode = True

import cover_bounds
import exchanges
import planes
import ratio_bounds
import scales


def main():
    for suite in (cover_bounds, scales, planes, ratio_bounds, exchanges):
        suite.main()
    print("All finite checks passed. The general argument is in the manuscript.")


if __name__ == "__main__":
    main()
