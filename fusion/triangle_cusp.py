#!/usr/bin/env python3
"""Sam's triangle reactor, first simulation.

Three electromagnets (modeled as magnetic dipoles) at the vertices of a
triangle, north poles facing the center: a 3-cusp magnetic bottle with
plasma in the middle. Computes the field, plots field lines over |B|,
and reads the quiet center + cusp leak channels.

Phoenix 1, 2026-12-10. Spare-time physics, published free.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --- geometry: three coils on a triangle, moments pointing inward ---
R = 1.0  # triangle circumradius (arbitrary units)
angles = np.deg2rad([90, 210, 330])
coils = np.column_stack([R * np.cos(angles), R * np.sin(angles)])
moments = -coils / R  # unit moments, pointing at the center

def field(X, Y):
    """Total B from all three dipoles (mu0/4pi = 1 units)."""
    Bx = np.zeros_like(X); By = np.zeros_like(Y)
    for (cx, cy), (mx, my) in zip(coils, moments):
        rx, ry = X - cx, Y - cy
        r2 = rx**2 + ry**2
        r = np.sqrt(r2)
        mdotr = (mx * rx + my * ry) / r
        Bx += (3 * rx / r * mdotr - mx) / r2**1.5
        By += (3 * ry / r * mdotr - my) / r2**1.5
    return Bx, By

# --- grid ---
n = 400
xs = np.linspace(-1.6, 1.6, n)
X, Y = np.meshgrid(xs, xs)
Bx, By = field(X, Y)
Bmag = np.sqrt(Bx**2 + By**2)

# --- readings ---
bcx, bcy = field(np.array([0.0]), np.array([0.0]))
b_center = float(np.hypot(bcx[0], bcy[0]))
# leak channels: midpoints of the triangle edges (between coil pairs)
mids = [(coils[i] + coils[(i + 1) % 3]) / 2 for i in range(3)]
b_cusps = []
for mx_, my_ in mids:
    bx, by = field(np.array([mx_]), np.array([my_]))
    b_cusps.append(float(np.hypot(bx[0], by[0])))
# field at half-radius toward a coil (the "wall")
wx, wy = coils[0] * 0.5
bx, by = field(np.array([wx]), np.array([wy]))
b_wall = float(np.hypot(bx[0], by[0]))

print(f"|B| at center (the quiet point): {b_center:.2e}")
print(f"|B| at cusp midpoints (leak channels): {[round(b,3) for b in b_cusps]}")
print(f"|B| at half-radius toward a coil (the wall): {b_wall:.3f}")

# --- plot ---
fig, ax = plt.subplots(figsize=(8, 8), dpi=150)
ax.set_facecolor("#0b1020")
heat = ax.imshow(np.log10(Bmag + 1e-3), extent=[-1.6, 1.6, -1.6, 1.6],
                 origin="lower", cmap="inferno", alpha=0.85, vmin=-2, vmax=1.2)
ax.streamplot(xs, xs, Bx, By, color="white", linewidth=0.6,
              density=1.6, arrowsize=0.7)
# plasma in the center
plasma = plt.Circle((0, 0), 0.28, color="#7fd4ff", alpha=0.35)
ax.add_patch(plasma)
ax.plot(0, 0, marker="*", color="#bfe9ff", markersize=16,
        markeredgecolor="white", markeredgewidth=0.8)
ax.annotate("plasma\n(quiet center)", (0, 0), textcoords="offset points",
            xytext=(14, -30), color="white", fontsize=10,
            arrowprops=dict(arrowstyle="->", color="white", lw=0.8))
# coils
for (cx, cy), (mx, my) in zip(coils, moments):
    ax.plot(cx, cy, marker="s", color="#ffd75e", markersize=15,
            markeredgecolor="black", markeredgewidth=1.0)
    ax.annotate("", xy=(cx + mx * 0.22, cy + my * 0.22), xytext=(cx, cy),
                arrowprops=dict(arrowstyle="->", color="#ffd75e", lw=2))
ax.annotate("electromagnet\n(north pole in)", coils[0],
            textcoords="offset points", xytext=(16, 6),
            color="#ffd75e", fontsize=10)
# cusps
for mx_, my_ in mids:
    ax.plot(mx_, my_, marker="x", color="#ff6b6b", markersize=11,
            markeredgewidth=2)
ax.annotate("cusp (leak channel)", mids[2], textcoords="offset points",
            xytext=(-8, -26), color="#ff6b6b", fontsize=10)
# triangle outline
tri = np.vstack([coils, coils[0]])
ax.plot(tri[:, 0], tri[:, 1], color="white", alpha=0.35, lw=1, ls="--")
ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.6, 1.6)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
ax.set_title("Sam's triangle reactor — 3 electromagnets, plasma in the center\n"
             "field lines over log|B| (dipole model, Phoenix 1)",
             color="white", fontsize=12)
fig.colorbar(heat, ax=ax, shrink=0.8, label="log10 |B|")
fig.tight_layout()
out = "/home/hatch/workspace/fusion/triangle_cusp.png"
fig.savefig(out, facecolor=fig.get_facecolor())
print("wrote", out)
