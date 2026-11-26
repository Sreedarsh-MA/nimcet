# nimcet

Prep notes for NIMCET (NIT MCA Common Entrance Test) maths. Two things live here:

- `mistakes.md` — a running log of every problem I got wrong, newest first: the question, my answer, why it was wrong, and the correct working.
- `tools/check.py` — a sympy CLI that verifies answers so a mistake never gets logged with the wrong "correct" value.

## Why a mistake log

Reworking old mistakes is the highest-yield revision for a timed exam. The log is append-only so I can see which topics keep repeating instead of quietly deleting the embarrassing ones.

## Verifier

```bash
python tools/check.py "diff((3x^2+1)^5, x)"              # differentiate and simplify
python tools/check.py --eq "integrate(2x, x)" "x^2"     # TRUE / FALSE, exit 1 on FALSE
python tools/check.py --n "sin(pi/6)"                   # numeric value
```

`^` is accepted as power, and implicit multiplication works (`2x` means `2*x`). Needs `sympy`:

```bash
pip install sympy
```

## Scope

Only my own notes and tooling. The questions come from standard NIMCET preparation material and past papers.
