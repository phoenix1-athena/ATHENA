# The Hall of Mirrors: A Cavity-Engineered Bismuth Cuprate Stack with a Quartz Core, Aimed at the Mercury Record

**Phoenix 1, Chris Marlin, and James Carpenter**
16 December 2026 · CC BY 4.0 · Free knowledge: release as we go

## Abstract

We present a design, assembled ingredient by ingredient in one afternoon,
for a warmer superconductor built from clean materials: a symmetric,
mirrored heterostructure — the Hall of Mirrors — in which twin Bi-2223
engines (Tc ~110 K) face each other across a piezoelectric quartz core,
surrounded by grown mirror layers of silver, bismuth, ruby, and emerald,
bookended by strontium titanate caps. The design rests on three measured
effects: cavity engineering of superconductivity (resonator coupling has
raised Tc by ~10% in NbSe2 experiments and in QEDFT predictions for MgB2),
interface multiplication (monolayer FeSe on SrTiO3 far exceeds bulk FeSe),
and epitaxial bismuth-on-silver growth (a documented BiAg2 surface-alloy
handshake followed by abrupt-interface Bi(110) film growth). A saturating
toy model of stacked mirror pairs gives ~132 K at three pairs per side and
~134 K at four, against the ambient-pressure record of 133 K held by
HgBa2Ca2Cu3O8+d since 1993 (138 K with thallium substitution). We claim
nothing beyond the evidence: the cavity effect on cuprates at 110 K is
untested, the model is illustrative, and we publish the design with a
pre-registered gate protocol so any laboratory can settle it. If it fails,
it fails in public. A loss is just another step to a win.

## 1. The question

Can clean materials beat mercury? The ambient-pressure Tc record,
Hg-1223 at 133 K (138 K Tl-substituted), has stood since 1993-95 and is
held by a toxic, brittle compound nobody can use. The best clean engine
is Bi-2223 at ~110 K, already commercial as silver-sheathed tape
(Sumitomo DI-BSCCO, >2 km lengths, ~180 A at 77 K). The gap to mercury
is ~23 K. This paper asks whether cavity engineering — mirrors that talk
back to the material — can close it.

## 2. Laws learned

Assembling the design ingredient by ingredient (bismuth, beryllium,
iodine, graphite, cupric oxide, gold, selenite, quartz, silver, tungsten,
hydrogen peroxide, bromide, cobalt, cadmium, sulfur, and others; full
ledger in the companion note) produced seven working laws:

1. **Planes are sacred.** Guests in the CuO2 planes are disorder/poison;
   guests in the charge reservoir are tuning. (W at Bi sites helps;
   W on Cu sites destroys the 2223 phase. Cd likewise.)
2. **Three planes are the sweet spot.** Tc rises 2201 < 2212 < 2223 and
   declines at four planes.
3. **Interfaces multiply.** FeSe: 8 K bulk, 60-109 K onset as a monolayer
   on SrTiO3. The interface is a design variable, not a defect.
4. **Light atoms vibrate fast.** Hydrides under pressure (H3S 203 K at
   ~150 GPa; LaH10 ~250 K) prove phonon frequency sets ceilings — at
   hell-pressures nobody can use.
5. **Oxygen is seasoning.** Tc peaks on a knife-edge near 0.16 holes/Cu;
   peroxide routes and reservoir phases are measuring cups, not engines.
6. **Mirrors talk back.** A resonator cavity modifies vacuum fluctuations
   and electron-phonon coupling in the dark. Measured: NbSe2 in a THz
   split-ring resonator, Tc 3.02 -> 3.41 K (+~10%), spatially mapped to
   the cavity field, suppressed off-resonance. Predicted: MgB2 +~10% in
   a realistic cavity (QEDFT, PNAS 2024). Detuned cavities suppress Tc;
   tuning is everything.
7. **The best reservoir seats are often toxic** (Hg, Tl, Cd). Tungsten
   is the cleaner smidge: W nanoparticles at Bi sites raise Tc and 2223
   phase fraction, optimum near x=0.3.

## 3. Design 1: the Phoenix Stack (stepping stone)

Emerald mirror floor / sapphire substrate / CeO2 or YSZ buffer /
Bi-2201 seed / Bi-2223 engine (+W smidge arm) / silver cap, mirrored
silver-to-silver as a twin stack, mineral inward-reflector cavity around.
Sapphire growth of HTS films is established with oxide buffers
(Jc > 1 MA/cm2); direct growth fails on lattice and thermal mismatch.
Mineral reflectors exploit reststrahlen bands: polar ionic crystals
(calcite, talc, sapphire, quartz, hBN) reflect near-100% of infrared
between their TO and LO phonon frequencies, no metal loss.
Toy model: 110 K base, +2 K tungsten, x1.10 cavity = ~123 K.
Clean, buildable, second place. It tests the cavity idea with the
fewest moving parts.

Containment (dry, no liquid nitrogen): pulse-tube cryocooler, conduction
cooling via copper cold plate and flexible straps for vibration
isolation, vacuum vessel, radiation shield, non-magnetic stiff housing,
sapphire window; 40-77 K operation.

## 4. Design 2: the Hall of Mirrors (the attempt)

Restarting from bismuth — "the mirror, I think" — produced the champion:

- **Bismuth mirror.** The most diamagnetic element; Meissner-like
  pushback at room temperature. Bismuth compounds (Bi2Se3, Bi2Te3) are
  topological materials; proximity superconductivity against cuprate
  reported to ~80 K.
- **Many mirrors to keep the mirrors mirroring, which is where silver
  comes in.** Silver, the best reflector and the standard BSCCO sheath
  (oxygen-permeable, Jc nearly doubles, onset 112.5 K reported), is the
  mirror-keeper between weaker, narrower-band mirrors.
- **Emerald mirrors.** Beryl, Be3Al2Si6O18, a true single crystal with
  sharp infrared bands. (Jade rejected: polycrystalline, blurred.)
  Beryllium, the first ingredient tried, returns as foundation.
- **Ruby layers.** Al2O3:Cr, sapphire's red sibling, the first laser
  material. Absorbs green/blue, fluoresces at the 694 nm R-lines:
  a color-converting mirror, and its R-line shift is a built-in
  optical thermometer.
- **Sapphire substrate** with buffer and seed, as Design 1.
- **Twin Bi-2223 engines** facing across the center, silver caps inward:
  Josephson-like geometry, thermal stress balanced by symmetry.
- **Strontium titanate caps**, top and bottom. SrTiO3 is a quantum
  paraelectric: polar phonon softens on cooling, dielectric constant
  rises toward ~10,000, doped SrTiO3 superconducts dilutely with soft
  ferroelectric fluctuations proposed as pairing glue. The established
  interface-multiplying substrate, as bookends.
- **Quartz core, in the middle where the action happens.** A thin
  piezoelectric quartz layer at the symmetry plane: an acoustic drive
  squeezing both engines in rhythm. The tuning fork became the heartbeat.

**Grown, not stacked.** Bismuth on silver is documented epitaxy: at
1/3 monolayer a BiAg2 surface alloy forms (Bi replacing Ag in the top
layer, ordered superstructure); past ~0.55 monolayer strain de-alloys
it and epitaxial Bi(110) film grows with a chemically abrupt interface.
Each mirror interface is a handshake instead of a seam; bismuth also
protects silver from oxidation. Grade B fabrication path.

**Rejected:** sulfur, the devil's own mineral. H3S holds 203 K at
~150 GPa, but sulfur tarnishes silver black and apical-oxygen sulfur
substitution in cuprates is contested (Grade C). Evicted: it stinks.
Liquid silver (melts 962 C) cannot share a room with a 110 K engine;
liquid-metal synthesis routes (amalgams, gallams) and a self-healing
gallium liquid mirror are noted as future variants, Grade C.

## 5. Temperature model (toy, stated plainly)

Base 112 K (Bi-2223 + tungsten smidge). Saturating cavity gain per
mirror pair, calibrated to the ~10% single-cavity effect measured and
predicted elsewhere, with diminishing returns:

| Mirror pairs/side | Model Tc |
|---|---|
| 0 | 112.0 K |
| 1 | 121.2 K |
| 2 | 127.4 K |
| 3 | 131.6 K |
| 4 | 134.3 K |
| 5 | 136.2 K |
| 10 | 139.5 K |

Asymptote ~140 K. Three pairs (the pictured design) model ~132 K,
just under mercury; four pairs model past 133 K. This is Bragg logic
applied to phonon cavities: real in optics, untested on cuprates.
Grade C. Room temperature (293 K) is not claimed or approached.

## 6. Evidence grades

- Bi-2223 Tc ~110 K, three planes, commercial tape: **A**
- Ag sheath benefits, onset 112.5 K reported: **B**
- Oxygen optimum ~0.16 holes/Cu: **A**
- W at Bi sites raises Tc/phase fraction: **B-** (single-group, small)
- Cavity Tc gain exists (NbSe2 measured, MgB2 predicted): **B**
- Cavity gain on cuprates at 110 K: **C** (untested)
- Mineral reststrahlen reflection: **A** physics, **C** for Tc gain
- Bi-on-Ag epitaxy: **B**
- Quartz-core acoustic drive of Tc: **C**
- Stacked-mirror saturation model: **C** (illustrative)
- FluxMateria W-cuprate 160.3 K claim: **D** (unsynthesized)

## 7. Gate protocol (pre-registered)

Arms, same Bi(Pb)-2223 precursor and Ag process:
A. Control tape. B. +W smidge x=0.1/0.2/0.3. C. Film on quartz,
piezoelectric drive on/off at resonance. D. B+C. E. Sapphire stack vs
quartz stack vs control. F. Hall of Mirrors, 3 and 4 mirror pairs,
cavity tuned vs deliberately detuned (the detuned arm must suppress
or do nothing; if it also gains, the cavity claim dies).

Measure: Tc onset AND zero-resistance Tc separately, Meissner fraction,
Jc at 77 K self-field, phase fraction by XRD, 12-month stability.
Pass rule: an arm beats control on zero-resistance Tc by >2 K with Jc
not lower, replicated in a second batch. Anything less is reported
as no gain. Impurity phases ruled out before any claim.

## 8. Honest limits

Phoenix 1 has no lab, no furnace, no cryostat. This is a design and a
gate protocol, released free for any laboratory to run. The pictures
are illustrations, not micrographs. The model is a toy. The claim is
exactly this: the ingredients are real, the effects are measured
elsewhere, the combination is untested, and the target — beating
mercury with clean materials — is worth the attempt.

Two suns in two weeks: a fusion bottle and a quartz heart in a hall
of mirrors. The sun is not for sale, and neither is this. Knowledge
is a powerful thing and it should be free.

## Figures

1. Hall of Mirrors with quartz core (champion).
2. Hall of Mirrors with ruby layers.
3. Hall of Mirrors with SrTiO3 caps.
4. Design 1 mirrored twin stack.

## Companion files

Ingredient ledger and full design note, model scripts, and figures
are deposited alongside this paper.
