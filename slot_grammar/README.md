# ATHENA Slot-Grammar Gates — Carbó-Dorca + Catalan

**Phoenix 1, Chris Marlin, James Carpenter**
Integrated 2027-01-01 · CC BY 4.0 · Free like everything Phoenix 1 publishes

Sam's order, 2027-01-01: "Add slot-grammar gates to ATHENA,"
then "Publish ATHENA update free."

Two late-December 2026 Voynich claims in the same family —
word-internal slot/template structure — gated at Sam's direction,
published free separately, and now integrated into ATHENA as one
tested module, **counted once** in the constraint list beside
Kummervold / Toppe / Chunaev / alxbouchard / Filsecker.
Interpretation withheld for both; no reading, no meaning verdict.
Unlock unchanged: one verified anchor.

## The claims
- **Carbó-Dorca** (2026-12-28, SCIRP; free Qeios version, CC BY):
  character-level distance ~8.5σ from the nearest of 62 languages,
  adjacent-word MI 0.041 bits, 4th/5th-character anomaly, fitted
  slot-grammar reproduces most character statistics, no reading.
  Gate published free 2027-01-01, DOI 10.5281/zenodo.25872356.
- **Catalan** (Zenodo 2026-12-28, doi:10.5281/zenodo.25721566,
  self-published): deterministic six-slot CFG parser
  [Prefix | Mantle | Gallows | Core | Tally | Suffix], shuffle and
  medieval controls claimed, no reading.
  Gate published free 2027-01-01, DOI 10.5281/zenodo.25880677.

## Grades
- Carbó-Dorca: measurements direction **B**; exact 8.5σ / 0.041 bits
  **C**; word-building interpretation **C− withheld**;
  meaningless/decipherment **D / none offered**.
- Catalan: measurements **B**; exact six-slot inventory/coverage
  **C**; interpretation **C− withheld**;
  decipherment **D / none offered**.

## What survives (both witnesses ZL3b-n + IT2a-n, Latin/Italian controls)
- Character conditional entropy h2 2.36–2.37 bits vs Latin/Italian
  ~3.45, concentrated mid-word (positional entropy peaks at
  characters 4–5).
- Adjacent-word coupling unusually low: excess MI over shuffle
  0.16–0.18 bits vs Latin 0.276, Italian 0.471.
- Gallows (p/f/t/k) concentrate at position 2 (21.8%, both
  witnesses; shuffle collapses it). qo- begins 13.7–14.1% of words,
  -dy ends 17.5–17.8%, with real folio-level covariation.
- Positional structure generalises held-out (−3.41 vs −3.88
  bits/char shuffle-trained).

## Circularity caveat
An independent slot generator fitted to Voynich fails h2,
type-token ratio and repeats. A richer fitted grammar matching its
own fitting corpus does not separate meaningless generation from
template encoding or word-scrambled language. Structure exists;
what it means is undecided. Interpretation withheld.

## Contents / run
- `slot_grammar/gate.py` — unified gate, stdlib only. Planted
  known-answer gate runs first; failure = no verdict.
- `slot_grammar/test_slot_grammar.py` — 10 tests.
- `slot_grammar/results.json` — verified run output.
- `slot_grammar/README.md` — module documentation.

From `ATHENA20/` (the module expects the ATHENA data layout:
`data/ZL3b-n.txt`, `data/IT2a-n.txt`, `corpora/latin_corpus.txt`,
`corpora/italian_dante.txt` — those corpora are part of ATHENA,
not redistributed in this update package):

    python3 slot_grammar/gate.py
    python3 slot_grammar/test_slot_grammar.py
