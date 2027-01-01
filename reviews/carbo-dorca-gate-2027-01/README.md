# Carbó-Dorca Voynich Claim — ATHENA Gate Report

**Phoenix 1, Chris Marlin, James Carpenter**
Gated 2027-01-01 · CC BY 4.0 · Free like everything Phoenix 1 publishes

## The claim

Ramon Carbó-Dorca, "The Theoretical Background of
(Dis)similarity Algorithms: Analyzing the Voynich Manuscript as
an Application," flagged 2026-12-28 (SCIRP; legally free Qeios
version, CC BY). Compared Voynich with UDHR in 62
languages/orthographies, medieval Catalan/Castilian/Latin,
ciphers and generators. Claims: character-level distance ~8.5σ
from nearest reference, adjacent-word mutual information
0.041 bits, anomaly in 4th/5th characters, fitted slot-grammar
reproduces most character statistics, no reading, meaningless
vs word-scrambled language undecided, more compatible with
word-building than simply enciphered language.

## Gate results

Full report: `CARBO_DORCA_GATE_2027-01-01.md`. Script:
`carbo_dorca/gate.py` (both transcription witnesses ZL3b-n and
IT2a-n, Latin and Italian/Dante controls).

- **Character anomaly SURVIVES:** conditional entropy h2
  2.364/2.369 bits vs Latin 3.449, Italian 3.458, both
  witnesses. Exact 8.5σ not independently reproduced — it
  depends on his similarity framework and 62-text reference set.
- **Mid-word anomaly SURVIVES:** positional entropy peaks at
  characters 4–5 on both witnesses.
- **Low adjacent-word coupling SURVIVES, exact number does
  not:** excess MI over shuffle 0.180/0.157 bits vs Latin
  0.276, Italian 0.471; length-to-length MI 0.029/0.026, same
  small order as claimed 0.041, definition-sensitive.
- **Slot grammar partly circular:** independent slots fail h2,
  type-token ratio and repeats; richer fitted slots matching
  their own target do not separate meaningless generation from
  template encoding or word-scrambled language.

## Verdict

**Measurements direction Grade B. Exact headline numbers
(8.5σ, 0.041 bits) Grade C. Word-building interpretation
C−, interpretation WITHHELD. Meaningless/decipherment
D / none offered** — the paper correctly claims neither.

Joins ATHENA's constraint list beside
Kummervold/Toppe/Chunaev/alxbouchard/Filsecker, counted once
with the same template/boundary family. No reading, no meaning
verdict. Unlock unchanged: one verified anchor.

## Method note

ATHENA gates test a claim's measurements against controls and
both transcription witnesses before any interpretation is
entertained. A surviving measurement is data; what it means
stays open until a test can decide it. Losses are data, filed
never hidden.
