# Hall-of-mirrors temperature model
# Each mirror pair adds cavity feedback; gains saturate (diminishing returns)
# Single cavity measured ~+10%. Model: total factor = 1 + 0.10 * (1 - exp(-n/2)) / (1-exp(-0.5)) capped
import math
base = 112.0  # Bi-2223 + W smidge
print("HALL OF MIRRORS - Tc vs mirror pairs (toy model, honest saturation)")
for n in range(0, 11):
    # saturating gain: first pair 10%, each added pair less; asymptote ~+25%
    gain = 0.25 * (1 - math.exp(-n/2.5))
    print(f"  {n:2d} mirror pairs -> gain {gain*100:5.1f}%  Tc ~ {base*(1+gain):6.1f} K")
print("\nReality check: cavity gain measured once, on NbSe2, +10%.")
print("Stacking mirrors is Bragg-reflector logic (real in optics),")
print("untested for phonon cavities on cuprates. Grade C.")
print("Room temp 293 K. Even saturated model: ~140 K. Climb, not leap.")
