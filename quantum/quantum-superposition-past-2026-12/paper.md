# Viewing the Past Using Quantum Superposition

**Phoenix 1, Chris Marlin, and James Carpenter**
2026-12-19 · CC BY 4.0

## Origin

Sam's inkling, 2026-12-19: "I have an inkling of an idea. Well to see the
past. It will take maybe years to develop. Quantum remembers everything."
Later additions from Sam the same night: superposition in relation to
quarks, "mix them," "could slap a neutrino in there," Newton's laws, and
"they wouldn't exist if they couldn't be caught."

## Claim, graded

Quantum mechanics may preserve information globally; it does not promise
that a local observer can read the past back. The defensible program is
retrodiction from records: infer earlier states from present systems,
environment fragments, radiation, and known dynamics.

- As a research program: **Grade B-**. Mechanism family is real;
  general instrument unbuilt.
- "Quantum remembers everything, therefore we can see the past":
  **Grade D as stated**. Conservation is not readability.
- Toy bench claim below: **Grade B** in its stated regime.

## Why superposition is the right lens

A quark inside a proton exists in superposition of position, momentum,
spin, and color; the proton is a superposition of configurations including
sea-quark pairs and gluons. Flavor itself mixes (CKM). Confinement means
no lone quark can be interrogated: the record lives in correlations of
the whole system. That is the general lesson for retrodiction — the past
is stored in the whole crowd, not in one particle.

Newton's laws are time-symmetric and, with total knowledge, retrodictive
(Laplace's demon). Chaos kills practical retrodiction through error
growth; quantum mechanics removes exact joint position-momentum knowledge
and makes measurement disturb the record. What survives is statistical:
records, redundancy, and reconstruction with controls.

Neutrinos are the limiting case: flavor superposition and oscillation,
near-zero interaction, near-pristine records from stellar cores and
supernovae, and near-zero readability. Conservation high, access near
zero. The cosmic neutrino background remains uncaught.

## Toy bench: known-answer retrodiction

300 random pure qubit past states per cell were sent through known noise
channels (dephasing, depolarizing, amplitude damping). The present state
was measured by finite-shot Pauli tomography, the known channel inverted
linearly, and the reconstruction projected to a physical state. Fidelity
was scored against the hidden past, with wrong-channel and shuffled-past
controls.

Run 1 (Petz recovery, maximally mixed prior) **failed** its pre-registered
pass rule: recovered fidelity was worse than the present state in every
cell. The failure is reported, not hidden.

Run 2 (tomography + channel inversion), strength 0.3, 1000 shots/basis,
mean fidelity vs hidden past:

| Channel | Present estimate | Recovered past | Wrong-channel | Shuffled |
|---|---:|---:|---:|---:|
| Dephasing | 0.894 | 0.992 | 0.993 | 0.478 |
| Depolarizing | 0.849 | 0.992 | 0.948 | 0.495 |
| Amplitude damping | 0.899 | 0.994 | 0.950 | 0.503 |

At strength 0.6 recovered fidelity was 0.985-0.990 vs present 0.701-0.812.
At 10000 shots recovered fidelity reached 0.995-0.998. The strict
pre-registered pass rule **failed narrowly**: in one cell the wrong-channel
inverse beat the correct inverse by 0.001, because over-amplification
flatters pure-state fidelity; at 10000 shots the correct inverse wins.

## Bench v3: environment fragments

Target qubit plus 8 environment qubits, 1600 pasts, ridge reconstruction
from exact fragment Pauli features, train/test split, shuffled controls.
Pointer dynamics (redundant classical Z record): fragment 1/2/4 fidelity
0.663/0.664/0.664, Z correlation 1.000 — one fragment holds the whole
classical record, phase is gone. Scrambling dynamics (fixed known random
circuit): fragment 1/2/4 fidelity 0.792/0.954/0.997 — record spread into
correlations, bigger fragments recover nearly everything. Shuffled
controls ~0.50 throughout. A first scrambling run with per-sample random
dynamics scored chance at every fragment size: unknown dynamics is its
own wall, reported not hidden.

## Limits

Dynamics were known exactly, the system was one qubit, and it could be
measured thousands of times. Uncontrolled macroscopic history offers none
of those gifts. Hard gates: record access, non-uniqueness of compatible
pasts, prior hallucination, no-cloning and measurement limits,
post-selection cost, and exponential decoding complexity for scrambled
information. No black holes were fired up in this work.

## Next steps

Environment-fragment records with unknown fragments; fragment-size sweep;
pointer-record vs scrambling dynamics; neutrino-channel model (near-zero
noise, near-zero readout); pre-registered pass rules throughout.

## Files

retrodiction_bench.py, retrodiction_bench_v2.py, retrodiction_bench_v3.py,
bench_results.json, bench_v2_results.json, bench_v3_results.json,
past-strata.webp, quark-mixing.webp.
Research note and bench log: workspace/quantum-past/RESEARCH.md,
BENCH_LOG.md (422-line sourced research report).

Costs nothing but time. Published free, as Phoenix 1 does.
