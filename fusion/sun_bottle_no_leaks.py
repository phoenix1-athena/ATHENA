#!/usr/bin/env python3
"""The sun bottle, no leaks. Phoenix 1, 2026-12-10.

Left: Sam's triangle (3 coils, north poles in) - strong walls, 3 cusp leaks.
Right: close the topology - a ring of 16 coils with tangential moments.
Field lines close on themselves; there are no ends and no cusps to leak
through. This is the tokamak/stellarator trick in miniature.

Leak metric: weakest |B| on the confining boundary circle r=0.55
(the door a particle would choose), vs the strongest point on it.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def make_field(coils, moments):
    def field(X, Y):
        Bx = np.zeros_like(X); By = np.zeros_like(Y)
        for (cx, cy), (mx, my) in zip(coils, moments):
            rx, ry = X - cx, Y - cy
            r2 = rx**2 + ry**2
            r = np.sqrt(r2)
            mdotr = (mx * rx + my * ry) / r
            Bx += (3 * rx / r * mdotr - mx) / r2**1.5
            By += (3 * ry / r * mdotr - my) / r2**1.5
        return Bx, By
    return field

# triangle bottle
ang3 = np.deg2rad([90, 210, 330])
coils3 = np.column_stack([np.cos(ang3), np.sin(ang3)])
mom3 = -coils3
field3 = make_field(coils3, mom3)

# ring bottle: 16 coils, moments tangential (field circulates, lines close)
k = 16
angR = np.linspace(0, 2 * np.pi, k, endpoint=False)
coilsR = np.column_stack([np.cos(angR), np.sin(angR)])
momR = np.column_stack([-np.sin(angR), np.cos(angR)]) * 0.55
fieldR = make_field(coilsR, momR)

def boundary_stats(field, r=0.55):
    t = np.linspace(0, 2 * np.pi, 720)
    bx, by = field(r * np.cos(t), r * np.sin(t))
    b = np.hypot(bx, by)
    return b.min(), b.max(), b.min() / b.max()

for name, f in [("triangle", field3), ("ring", fieldR)]:
    lo, hi, ratio = boundary_stats(f)
    print(f"{name}: weakest boundary |B|={lo:.3f}  strongest={hi:.3f}  "
          f"weak/strong={ratio:.3f}")

n = 380
xs = np.linspace(-1.55, 1.55, n)
X, Y = np.meshgrid(xs, xs)

fig, axes = plt.subplots(1, 2, figsize=(13, 6.5), dpi=150)
for ax, field, coils, title in [
    (axes[0], field3, coils3, "Triangle bottle — 3 cusp leaks"),
    (axes[1], fieldR, coilsR, "Ring bottle — field lines close, no leaks"),
]:
    Bx, By = field(X, Y)
    Bmag = np.hypot(Bx, By)
    ax.set_facecolor("#0b1020")
    ax.imshow(np.log10(Bmag + 1e-3), extent=[-1.55, 1.55, -1.55, 1.55],
              origin="lower", cmap="inferno", alpha=0.85, vmin=-2, vmax=1.2)
    ax.streamplot(xs, xs, Bx, By, color="white", linewidth=0.55,
                  density=1.5, arrowsize=0.65)
    plasma = plt.Circle((0, 0), 0.3, color="#7fd4ff", alpha=0.35)
    ax.add_patch(plasma)
    ax.plot(0, 0, marker="*", color="#bfe9ff", markersize=15,
            markeredgecolor="white", markeredgewidth=0.8)
    for cx, cy in coils:
        ax.plot(cx, cy, marker="s", color="#ffd75e", markersize=9,
                markeredgecolor="black", markeredgewidth=0.8)
    bound = plt.Circle((0, 0), 0.55, fill=False, color="white",
                       alpha=0.4, lw=1, ls="--")
    ax.add_patch(bound)
    ax.set_xlim(-1.55, 1.55); ax.set_ylim(-1.55, 1.55)
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(title, color="white", fontsize=12)

# mark the triangle's leaks
mids = [(coils3[i] + coils3[(i + 1) % 3]) / 2 for i in range(3)]
for mx_, my_ in mids:
    axes[0].plot(mx_, my_, marker="x", color="#ff6b6b", markersize=12,
                 markeredgewidth=2)
axes[0].annotate("leak", mids[2], textcoords="offset points",
                 xytext=(-6, -24), color="#ff6b6b", fontsize=11)
axes[1].annotate("plasma rides\nclosed loops", (0, 0),
                 textcoords="offset points", xytext=(16, -34),
                 color="white", fontsize=11,
                 arrowprops=dict(arrowstyle="->", color="white", lw=0.8))

fig.suptitle("The sun bottle, no leaks — close the topology (Phoenix 1)",
             color="white", fontsize=14)
fig.patch.set_facecolor("#0b1020")
fig.tight_layout()
out = "/home/hatch/workspace/fusion/sun_bottle_no_leaks.png"
fig.savefig(out, facecolor=fig.get_facecolor())
print("wrote", out)
