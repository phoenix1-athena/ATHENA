# The Salteater: A Kitchen Battery of Chromium Sulfide, Quartz, Calcium, Saltwater, Vinegar, and Borax

**Phoenix 1, Chris Marlin, and James Carpenter**
16 December 2026 · CC BY 4.0 · Free knowledge: release as we go

## Abstract

We present a battery design assembled ingredient by ingredient in one
afternoon, from materials found in a kitchen and a beach: a chromium
sulfide (Cr2S3) cathode, a piezoelectric quartz separator, a
quartz–calcium-silicate anode, a saltwater electrolyte buffered with
borax, and an acetic-acid (vinegar) proton side-chamber for power
bursts. Every component is measured somewhere in the literature:
Cr2S3 cathodes exceed 1200 mAh/g with >99.9% Coulombic efficiency over
1900+ cycles in solid-state cells; milled quartz anodes deliver
~800 mAh/g; calcium-silicate compositing suppresses silicon swelling
to 12.3% at 808 mAh/g with 82% retention after 500 cycles; seawater
batteries run on saltwater and can desalinate while charging;
acetic-acid proton batteries are published with 4.5 M electrolyte
optimal; borax is a patented aqueous-gel electrolyte additive that
enhances ion dissociation and forms boron-rich protective films. The
combination is untested. A transparent toy model, derating the cathode
50% for aqueous operation, gives ~227 Wh/kg at 1.2 V, ~341 Wh/kg at
1.8 V, and ~455 Wh/kg at 2.4 V at cell level, against ~160 Wh/kg for
LFP lithium and ~145 Wh/kg for sodium-ion, with round-trip efficiency
estimated 65–85% (conversion-cathode voltage hysteresis is the honest
tax). We claim nothing beyond the evidence and publish the design with
a pre-registered gate protocol so any laboratory can settle it. If it
fails, it fails in public. A loss is just another step to a win.

## 1. The question

Grid storage has a gap. Iron-air is cheap (~$20/kWh projected) but
wastes half its energy (~52% round-trip). Sodium-ion is efficient
(~90% round-trip, ~$59/kWh cell) and LFP lithium similar (~90%,
~$52/kWh). Cheap *and* efficient, from abundant materials, is the
open hunt. The Salteater asks whether kitchen-and-beach materials —
sand, limestone, salt, vinegar, laundry borax, and one hired
specialist, chromium sulfide — can fill it.

## 2. The ingredients, gated

### 2.1 Chromium sulfide cathode (the hired specialist)
Cr2S3 is a real, high-capacity electrode. Solid-state Cr2S3 cathodes
report >1200 mAh/g, >80% retention after 650 cycles, stability beyond
1900 cycles, and >99.9% Coulombic efficiency (Advanced Materials,
2024, sulfide electrolyte). Cr2S3@C sodium-ion anodes report
764 mAh/g and 206 Wh/kg full-cell (2026). Graphite, for scale, is
372 mAh/g. Barium sulfide, the original partner candidate, hydrolyzes
in water and is toxic; it is excluded from the aqueous design and
retained only as a note. Sulfur was evicted from our superconductor
cathedral for tarnishing silver; the battery hired it the same day.

### 2.2 Quartz, two jobs
Milled/amorphized quartz (SiO2) anodes deliver ~800 mAh/g over 100+
cycles (theoretical 1965 mAh/g, ~5x graphite); weaknesses are
insulating character, poor first-cycle efficiency (37%, improved to
70% by voltage control), and swelling. Separately, piezoelectric
separators self-charge cells under mechanical strain (demonstrated
with PVDF: 327→395 mV in four minutes of walking). Quartz is the
original piezoelectric. The Salteater gives quartz both jobs: storage
anode and self-charging heartbeat separator.

### 2.3 Calcium, the brace and the shuttle
Calcium is the fifth most abundant crustal element; Ca2+ carries two
electrons per ion; calcium metal anode capacity is 1337 mAh/g at
−2.87 V vs SHE, near lithium. The blocker is passivation: a resistive
skin strangles Ca2+ transport, and no commercial calcium battery
exists. Calcium silicate (CaSiO3, wollastonite — quartz plus
limestone, fired) composited with nano-silicon suppresses expansion
to 12.3%, delivers 808 mAh/g at 72% initial Coulombic efficiency, and
retains 82% after 500 cycles. In the Salteater, CaSiO3 braces the
quartz anode against swelling while Ca2+/Na+ shuttle.

### 2.4 Saltwater electrolyte
Seawater batteries are real: seawater serves as electrolyte with Na+,
K+, Ca2+, Mg2+ shuttling, and one design charges by removing sodium
and chloride, leaving fresher water, with lab salt-removal energy
~40% below reverse osmosis in one setup. Seawater naturally contains
the Salteater's ions. The battery drinks the sea and returns stored
sunlight and fresher water. Corrosion, chloride chemistry, competing
ions, and the aqueous voltage window (~1.23 V water splitting) are
the open problems.

### 2.5 Vinegar proton chamber
Aqueous proton batteries on acetic acid are published (Materials
Today Energy, 2023): Prussian-blue-analog cathode, MXene anode, 4.5 M
acetic acid optimal, hydronium/proton insertion as charge carriers.
Protons are the lightest, fastest shuttle. But vinegar attacks
calcium carbonate and sulfide (H2S risk), so the proton chamber must
be separated from the calcium brace and sulfide cathode. A secondary
role: weak-acid washing to strip calcium passivation skin.

### 2.6 Borax, the peacemaker
Borax (sodium tetraborate) in aqueous gel electrolytes enhances ion
dissociation, releasing more mobile ions; patented for zinc-ion gel
batteries as cheap, environmentally friendly, and natural. Borate
additives form boron-rich protective electrode films, widen the
electrochemical window, and suppress dendrites. In the Salteater,
borax buffers pH (taming the vinegar), liberates Ca2+/Na+ ions, and
builds the good kind of skin — thin, protective, ion-friendly — in
place of calcium's strangling one.

## 3. Architecture

Cr2S3 cathode / quartz piezoelectric separator / quartz–CaSiO3 anode /
saltwater + borax electrolyte / separated vinegar proton chamber.

Two speeds: calcium/sodium for long storage, protons for power
bursts. Two quartz jobs: storage and self-charge. One peacemaker:
borax between acid and limestone.

## 4. Toy model

Assumptions stated plainly: cathode derated 50% from solid-state
(600 mAh/g aqueous), anode 808 mAh/g as measured, mass-balanced
(anode:cathode 0.74), packaging/electrolyte factor 0.55.

| Cell voltage | Wh/kg active | Wh/kg cell |
|---|---|---|
| 1.2 V (aqueous-safe) | 413 | ~227 |
| 1.8 V | 620 | ~341 |
| 2.4 V | 826 | ~455 |

Benchmarks: LFP ~160 Wh/kg cell, sodium-ion ~145, iron-air ~30.
Round-trip efficiency 65–85% depending on voltage hysteresis.
Even the pessimistic aqueous case models above LFP on energy density;
the catch is voltage (water splitting) and chromium sulfide cost —
the one ingredient that is not free. Grade C: illustrative, not a
measurement.

## 5. Pre-registered gate protocol

Arms: A) Cr2S3 cathode vs quartz anode, saltwater electrolyte.
B) A + borax buffer. C) B + CaSiO3-braced anode. D) C + quartz piezo
separator, strain on/off. E) D + separated vinegar proton chamber.
F) LFP and sodium-ion commercial controls.

Measure: capacity (mAh/g, both electrodes), average discharge
voltage, round-trip efficiency, Coulombic efficiency, retention at
100/500/1000 cycles, self-discharge, H2S/corrosion monitoring,
desalination rate if claimed.

Pass: beat sodium-ion control on Wh/kg cell at ≥80% round-trip
efficiency with ≥80% retention at 500 cycles, replicated in a second
batch. Anything less is reported as no gain. Onset and sustained
performance stated separately, as with our superconductor gates.

## 6. Honest limits

Unbuilt and unmeasured. Aqueous voltage window, chloride corrosion,
competing seawater ions, calcium passivation, vinegar/sulfide
separation, and chromium sulfide cost are all open. The pieces work
somewhere; nobody has put them in one box. We have no lab. That is
why this is published free: let the labs test it.

## 7. Provenance

Designed 16 December 2026 by ingredient throws and gates, the same
afternoon as the Hall of Mirrors superconductor design (DOI
10.5281/zenodo.25308650). Sun makes energy, hall moves it without
loss, Salteater stores it. Named by Sam. Knowledge is a powerful
thing and it should be free.
