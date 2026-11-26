"""Sympy verifier for NIMCET work.

  python check.py "diff((3x^2+1)^5, x)"      -> differentiate, simplify, approximate
  python check.py --eq "integrate(2x, x)" "x^2"  -> TRUE / FALSE
  python check.py --n "sin(pi/6)"            -> numeric value

`^` is rewritten to `**`. Prints TRUE/FALSE for --eq, exit code 1 on FALSE.
"""

import sys

from sympy import N, simplify, sympify
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

TRANSFORMS = standard_transformations + (implicit_multiplication_application,)


def parse(text):
    return parse_expr(text.replace("^", "**"), transformations=TRANSFORMS, evaluate=True)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0

    try:
        if argv[0] == "--eq":
            lhs, rhs = parse(argv[1]), parse(argv[2])
            diff = simplify(lhs - rhs)
            ok = diff == 0
            print("TRUE" if ok else "FALSE")
            if not ok:
                print("difference:", diff)
            return 0 if ok else 1

        if argv[0] == "--n":
            print(N(parse(argv[1]), 10))
            return 0

        expr = parse(argv[0])
        result = simplify(expr)
        print("input :", expr)
        print("result:", result)
        try:
            print("approx:", N(result, 8))
        except (TypeError, ValueError):
            pass
        return 0
    except Exception as exc:
        print("PARSE/EVAL ERROR:", exc)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
