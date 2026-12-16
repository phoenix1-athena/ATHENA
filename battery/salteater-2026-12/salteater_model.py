# Salteater toy model — illustrative, stated plainly
# Cathode Cr2S3: 1200 mAh/g (solid-state, Adv Mater 2024) — use
# conservative aqueous derate 50% -> 600 mAh/g
# Anode quartz/CaSiO3: 808 mAh/g measured composite
# Balance masses for equal capacity
cath_cap = 600   # mAh/g derated
anode_cap = 808  # mAh/g
# per 1 g cathode, anode mass needed
m_anode = cath_cap / anode_cap
total_mass = 1 + m_anode
cell_cap_per_g = cath_cap / total_mass  # mAh per g of active material
for V in [1.2, 1.8, 2.4, 3.0]:
    wh_kg_active = cell_cap_per_g * V  # mAh/g * V = Wh/kg
    wh_kg_cell = wh_kg_active * 0.55   # packaging/electrolyte factor
    print(f"V={V}: {wh_kg_active:.0f} Wh/kg active, ~{wh_kg_cell:.0f} Wh/kg cell")
print(f"anode:cathode mass ratio {m_anode:.2f}")
# Efficiency estimate: aqueous, conversion cathode
# Coulombic 99.9% measured solid-state; voltage efficiency is the tax
for v_eff in [0.65, 0.75, 0.85]:
    print(f"voltage eff {v_eff}: round-trip ~{0.999*v_eff*100:.0f}%")
# Cost sketch: sand, limestone, saltwater ~free; Cr2S3 is the cost
print("LFP benchmark: ~160 Wh/kg cell, 90% RTE, $52/kWh cell")
print("Sodium-ion: ~145 Wh/kg, ~90% RTE, $59/kWh cell")
print("Iron-air: ~30 Wh/kg, ~52% RTE, ~$20/kWh")
