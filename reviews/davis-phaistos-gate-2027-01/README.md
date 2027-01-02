# Davis Phaistos Syllabotactics — ATHENA Gate Report

**Phoenix 1, Chris Marlin, James Carpenter**
Gated 2027-01-01 · CC BY 4.0 · Free like everything Phoenix 1 publishes

## The claim

Brent Davis, "Syllabotactic investigation into the text on the
Phaistos Disk", Annual of the British School at Athens, online
2026-12-02, doi:10.1017/S0068245426100446. Peer-reviewed.
Starting from 15 Phaistos/Linear A homomorphs, experimental
values assigned to all 45 signs maximising word-internal pairs
attested in Linear A: 108/115 distinct pairs attested. Davis
warns throughout: artificial exercise, circularity danger, no
decipherment offered. That honesty is part of the claim.

Controls already out: Belhassen (Zenodo 2026-12-13,
doi:10.5281/zenodo.25138679) and Correll (Zenodo 2026-12-27,
doi:10.5281/zenodo.25675597).

## Gate results

Full report: `DAVIS_PHAISTOS_GATE_2027-01-01.md`. Script:
`davis_phaistos/gate.py`, output `davis_phaistos/results.json`.

- **Counts replicate exactly:** 61 word tokens, 53 types, 115
  distinct word-internal pairs, 45 values.
- **Exact 108/115 does not transfer:** ATHENA's Linear A corpus
  gives 101/115 (87.8%) — corpus-definition sensitive.
  0/53 word types identical to a Linear A type.
- **Optimiser control, no anchors:** hill-climbing the same 45
  values reached 108–113/115 in 10/10 runs — beating Davis
  every time. Shuffled nonsense text optimised to ~91%
  attested. Converges with Belhassen and Correll, counted once.
- **What survives:** Davis's stated capability claim and his
  honesty about circularity; the 2018 +2.2σ homomorph signal
  stays open at B−. Non-refutation is not evidence.

## Verdict

**Capability measurements Grade B. Exact 108/115 Grade C.
Same-language interpretation C−, interpretation WITHHELD.
Secret-script conjecture D as stated. Decipherment D / none
offered** — Davis offers none.

No reading, no meaning verdict. Unlock unchanged: one verified
anchor outside the fitting loop.

## Method note

ATHENA gates test a claim's measurements against controls
before any interpretation is entertained. A surviving
measurement is data; what it means stays open until a test can
decide it. Losses are data, filed never hidden.
