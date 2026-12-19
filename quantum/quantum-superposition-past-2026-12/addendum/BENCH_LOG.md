# Retrodiction Bench Log

## Run 1 — 2026-12-19, Petz recovery (v1)

300 random pure qubit pasts per cell, known noise channel, Petz recovery
with maximally mixed prior, exact present state.

Result: **FAIL** against pre-registered pass rule. Recovered fidelity was
worse than the present state in every cell (e.g. dephasing 0.3: present
0.903, recovered 0.835, shuffled control 0.517). Lesson: Petz with a
maximally mixed prior shrinks toward the prior; it is Bayesian, not
fidelity-optimal for pure pasts. Failure kept, not hidden.
Files: retrodiction_bench.py, bench_results.json.

## Run 2 — 2026-12-19, finite-shot tomography + channel inversion (v2)

300 random pure pasts per cell. Present state measured by Pauli tomography
(finite shots/basis), known channel inverted linearly, projected physical.

Headline cells (strength 0.3, 1000 shots/basis), mean fidelity vs hidden past:
- Dephasing: present estimate 0.894, recovered past 0.992, wrong-channel
  control 0.993, shuffled 0.478.
- Depolarizing: present 0.849, recovered 0.992, wrong 0.948, shuffled 0.495.
- Amplitude damping: present 0.899, recovered 0.994, wrong 0.950, shuffled 0.503.

At strength 0.6, 1000 shots: recovered 0.985-0.990 vs present 0.701-0.812.
At 10000 shots recovered reaches 0.995-0.998.

Pre-registered pass rule: **FAIL, narrowly** — in the dephasing 0.3/1000
cell the wrong-channel (depolarizing) inverse scored 0.9933 vs correct
0.9922, because over-amplifying the Bloch vector helps pure-state fidelity.
At 10000 shots the correct inverse wins that cell too (0.998 vs 0.995).

## Honest verdict

Grade B for the toy claim: with known dynamics and enough measurement
shots, a qubit's past state is recoverable from its noisy present far
better than the present resembles the past, and controls collapse to
chance (~0.50). Grade D for extrapolating this to uncontrolled
macroscopic history: here dynamics were known exactly, the system was
one qubit, and we could measure it thousands of times. The real past
offers none of those gifts. Next bench: environment-fragment records
with unknown fragments, per RESEARCH.md.
Files: retrodiction_bench_v2.py, bench_v2_results.json.

## Run 3 — 2026-12-19, environment fragments (v3)

Target qubit + 8 environment qubits, 1600 pasts, ridge reconstruction from
exact fragment Pauli features, train/test split, shuffled-label controls.

Pointer dynamics (redundant Z record): fragment 1/2/4 fidelity
0.663/0.664/0.664, Z correlation 1.000, shuffled ~0.50. One fragment
already holds the whole classical record; phase is gone, fidelity ceilings.

Scrambling dynamics (fixed known random circuit): fragment 1/2/4 fidelity
0.792/0.954/0.997, shuffled ~0.50. Record spread into correlations;
bigger fragments recover nearly everything.

Bug caught and kept: first scrambling run regenerated random gates per
sample (unknown varying dynamics) and scored chance 0.499 at every
fragment size. Fixed circuit = known dynamics. Lesson: retrodiction
needs known dynamics; unknown dynamics is its own wall.

Verdict: Grade B toy. Classical records are redundant and phase-blind;
scrambled records are complete but fragment-hungry. Both controls chance.
Files: retrodiction_bench_v3.py, bench_v3_results.json.

## Run 4 — neutrino channel + unknown dynamics (2026-12-19)
Sam: "And go." Neutrino: noise p=0.001, present fidelity 1.000,
recovered 0.675 / 0.948 / 0.995 / 1.000 at readout prob
q=0.001/0.01/0.1/1.0 per attempt (1000 attempts). Conservation
perfect, readability is the whole price.
Unknown dynamics: true dephasing p uniform 0-0.8, present 0.868,
known-p recovery 1.000, assume-p=0.3 recovery 0.992. Wrong
assumed dynamics costs little here because direction survives;
magnitude error only. Files: retrodiction_bench_v4.py.

## Run 5 — orb-weaver web bench (2026-12-19)
Sam: "Orb weavers build the best webs" / "Use that. Build"
33 nodes, 64 threads, past diffused over graph, readout noise 0.02.
ORB fidelity read 1/4/9/17/33 nodes: 0.748/0.977/0.978/0.982/0.989.
RANDOM same nodes/threads: 0.750/0.996/0.998/0.998/0.998.
Shuffled ~0.50 both. Honest result: random web beats orb here —
orb symmetry makes threads carry near-identical signals
(degeneracy), random breaks symmetry so each node says something
new. Orb wins in nature at localization + catching, not at
reconstructing a diffused signal under symmetric readout.
File: orb_weaver_bench.py.

## Run 6 — pi phase sweep + tensioned orb (2026-12-19)
Sam: "Add pi" / "Run it". Phase offset fidelity (1+cos phi)/2:
0deg 1.000, 90deg 0.500, 180deg (pi) 0.000 exact mirror.
Tensioned orb (random thread weights): 0.991/0.990/0.996 at
4/9/33 nodes vs symmetric 0.974/0.979/0.988.
Wayback snapshots saved: Zenodo record + GitHub folder.
