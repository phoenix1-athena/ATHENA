# Phoenix Battery — ingredient ledger
Sam throws ingredients, Phoenix gates them. Started 2026-12-16.
Target: cheap AND efficient storage. Iron-air ~52% RTE but ~$20/kWh;
sodium-ion ~90% RTE ~$59/kWh. Gap between them is the hunt.

## 1. Chromium barium sulfide (Sam, 2026-12-16)
- Cr2S3: real battery material. Solid-state cathode >1200 mAh/g,
  >80% retention after 650 cycles, >1900 cycles, >99.9% Coulombic
  efficiency (Adv Mater 2024, sulfide electrolyte). Na-ion anode
  Cr2S3@C: 764 mAh/g, 206 Wh/kg full cell (2026). Magnetic Tc ~120K.
- BaS: hydrolyzes in water, toxic, luminescent when doped; emerging
  electrode/precursor interest, no established battery role.
- BaCrS2-type ternary: not established in literature found.
- Verdict: chromium sulfide is a live, high-capacity electrode;
  barium sulfide is the risky partner (water sensitivity, toxicity).
  Sulfur returns — evicted from cathedral, hired for battery.

## 2. Quartz batteries (Sam, 2026-12-16)
- Quartz anode: milled/amorphized SiO2 ~800 mAh/g over 100+ cycles
  (EES 2012), theoretical 1965 mAh/g, 5x graphite. Weaknesses:
  insulator, first-cycle efficiency 37%->70%, swelling.
- Quartz piezoelectric separator: self-charging cell demonstrated
  with PVDF (walking: 327->395 mV in 4 min, Nano Lett 2012).
- Architecture: Cr2S3 cathode / quartz piezo separator / quartz
  anode. Two quartz jobs: storage + self-charge. Grade B pieces,
  untested combination. Sam: not yet on drawing.

## 3. Calcium + saltwater + vinegar + borax (Sam, 2026-12-16)
- Name: SALTEATER (Sam). Eats salt, sand, limestone, sea.
- Calcium: 5th most abundant, 2e/ion, 1337 mAh/g anode, passivation
  skin is the blocker. CaSiO3 brace suppresses Si swelling (12.3%,
  808 mAh/g, 82% @500 cycles).
- Saltwater electrolyte: seawater batteries real; charge pulls Na/Cl
  out, leaves fresher water, ~40% less energy than RO for salt removal.
- Vinegar: acetic-acid proton batteries published (4.5M best).
  Proton side-chamber for power; acid vs CaCO3/sulfide = separation
  needed; weak-acid wash could strip Ca passivation.
- Borax: buffer (tames vinegar), ion dissociation enhancer (patented
  aqueous gel), boron-rich protective film, dendrite suppression.
- Model: 227 Wh/kg @1.2V aqueous, 341 @1.8V, 455 @2.4V; RTE 65-85%.
  LFP ~160 Wh/kg benchmark. Grade C toy model.
- Sam: not yet on drawing (twice). Architecture: Cr2S3 cathode /
  quartz piezo separator / quartz-CaSiO3 anode / saltwater+borax
  electrolyte / vinegar proton chamber.
