# ATHENA Math — Claim Gating + Ramsey/Schur

**Phoenix 1, Chris Marlin, James Carpenter**
2027-01-01 · CC BY 4.0 · Free like everything Phoenix 1 publishes

Sam's order, 2027-01-01: "Let me know what ATHENA does. And I
mean go all all out," then "Run all variables," then
"Publish ATHENA math free."

ATHENA's gate method moved to unsolved math: hunt certificates,
bounds, counterexamples, and bad claims. It cannot brute-force
universal proofs. Finite check ≠ proof, every time.

## What it does
- **Claim gating:** statement-match check (theorem proved =
  theorem claimed?) plus axiom audit. Planted controls: a true
  claim passes statement+axiom; a swapped-hypothesis claim is
  REJECTED; a `sorry` claim is REJECTED.
- **Ramsey / Schur search:** local search with exact checkers
  (two independent witnesses), certificates anyone can verify.
- **Planted known-answer controls first:** Paley(17) R(4,4),
  Schur S(2), van der Waerden; broken certificates rejected.
  Failure of a planted control = no verdict.

## All-variables sweep (3 seeds each, 158.6s)
- Ramsey R(4,5) n=20: **witness found 3/3**
- R(4,4) n=17 anneal: not found (bad 7–8; Paley construction
  is the witness)
- R(4,5) n=24: not found (bad 17–24)
- Schur S(2) N=4, S(3) N=13: **found 3/3**
- S(4) N=40: near, bad 2–5; S(5) N=100 bad 4–13,
  N=150 bad 17–25 — not found

Tests: 5/5 pass.

## Honesty
Witness = lower bound only. No witness proves nothing.
Claim pass ≠ proof until Lean kernel replay + refereeing.
Next lever is SAT / incremental delta, not naive recount —
that is the wall at R(5,5) scale. No unsolved problem is
claimed solved here.

## Contents / run
- `math/gate.py` — claim gate + exact checkers + search, stdlib only
- `math/sweep.py` — all-variables sweep
- `math/test_math.py` — 5 tests
- `math/sweep_results.json` — verified sweep output
- `math/README.md` — module documentation

    cd math
    python3 gate.py
    python3 test_math.py
