# NIMCET mistake log

One entry per mistake, newest at the top. Append only — never rewrite old entries.
Format is fixed so the same mistake can be re-solved as a fresh variant later.

## 2026-11-09 — Calculus / chain rule (worked example)
- Q: d/dx (3x² + 1)⁵
- My answer: 5(3x² + 1)⁴
- Why wrong: forgot the inner derivative (6x)
- Correct: 30x(3x² + 1)⁴
- Verify: `python nimcet/tools/check.py --eq "diff((3x^2+1)^5, x)" "5(3x^2+1)^4"` → FALSE
