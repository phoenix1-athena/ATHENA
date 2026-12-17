"""Toy sizing model for Phoenix water-from-air pot. Grade C, unbuilt.
Gross = dry_kg * uptake_g_per_g * squeeze_recovery (litres, ~1 kg/L).
Drinking = min(gross, sheet_area_m2 * still_yield_L_per_m2_day)."""
for dry, uptake, rec in [(5,0.25,0.50),(5,0.60,0.65),(5,1.20,0.80)]:
    gross = dry*uptake*rec
    print(f"{dry}kg uptake {uptake} recovery {rec:.0%}: gross {gross:.2f} L/day")
    for area in (0.07,0.25,1.0,2.0):
        lo,hi = min(gross,area*0.5), min(gross,area*2.0)
        print(f"  sheet {area:.2f} m2: drinking {lo:.2f}-{hi:.2f} L/day")
