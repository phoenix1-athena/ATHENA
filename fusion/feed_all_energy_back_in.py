#!/usr/bin/env python3
"""Feed all energy back in: the recirculating-power loop, toy model.

Uses the MEASURED confinement fractions from feed_it.py (triangle bottle,
200 particles each): fusion power scales with confined density squared;
magnet power cost scales with strength (resistive coils) or sqrt
(superconducting-ish). Where does the loop close - net power out?

Toy units, labeled as such. Phoenix 1, 2026-12-10.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# measured confinement (feed_it.py, 2026-12-10)
strength_meas = np.array([1, 3, 10, 30, 100, 300], float)
conf_meas = np.array([0.015, 0.04, 0.04, 0.14, 0.35, 0.62])

s = np.logspace(0, 3.5, 400)
conf = np.interp(np.log10(s), np.log10(strength_meas), conf_meas)
conf = np.clip(conf, 0, 0.95)

# toy power balance (arbitrary units, tuned so the crossing is visible)
P_fusion = 900 * conf**2                 # density-squared burn
P_mag_resistive = 0.9 * s                # copper coils gulp
P_mag_super = 2.5 * np.sqrt(s)            # superconductors sip
net_res = P_fusion - P_mag_resistive
net_sup = P_fusion - P_mag_super

for name, net in [("resistive", net_res), ("superconducting", net_sup)]:
    cross = s[np.argmax(net > 0)] if (net > 0).any() else None
    peak = s[np.argmax(net)]
    print(f"{name}: breakeven at strength ~{cross:.0f}x" if cross
          else f"{name}: no breakeven in range",
          f"| peak net at ~{peak:.0f}x")

fig, ax = plt.subplots(figsize=(9, 6), dpi=150)
ax.set_facecolor("#0b1020"); fig.patch.set_facecolor("#0b1020")
ax.plot(s, P_fusion, color="#faa307", lw=2, label="fusion power (confined density^2)")
ax.plot(s, P_mag_resistive, color="#ff6b6b", lw=2, label="magnet cost, resistive coils")
ax.plot(s, P_mag_super, color="#7fd4ff", lw=2, label="magnet cost, superconducting")
ax.plot(s, net_sup, color="#bfe9ff", lw=2.5, ls="--", label="NET (superconducting)")
ax.axhline(0, color="white", alpha=0.5, lw=1)
ax.scatter(strength_meas, 900 * conf_meas**2, color="#ffd75e", zorder=5,
           label="measured confinement points")
ax.set_xscale("log")
ax.set_xlabel("magnet strength (x baseline)", color="white")
ax.set_ylabel("power (toy units)", color="white")
ax.set_title("Feed all energy back in: where the loop closes (Phoenix 1, toy model)",
             color="white", fontsize=12)
ax.tick_params(colors="white")
for spine in ax.spines.values():
    spine.set_color("white")
ax.grid(alpha=0.25, color="white")
ax.legend(facecolor="#0b1020", labelcolor="white", fontsize=9)
fig.tight_layout()
out = "/home/hatch/workspace/fusion/feed_all_energy_back_in.png"
fig.savefig(out, facecolor=fig.get_facecolor())
print("wrote", out)
