#!/usr/bin/env python3
"""Fuse it: plasma burning inside the hypersphere. Phoenix 1, 2026-12-10."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

fig = plt.figure(figsize=(8, 8), dpi=150)
ax = fig.add_subplot(111, projection="3d")
ax.set_facecolor("#05060f")
fig.patch.set_facecolor("#05060f")

def project(p):
    return p[:3] / (1.0 - p[3])

t = np.linspace(0, 2 * np.pi, 220)
for eta in np.linspace(0.18, 1.35, 7):
    for phi in np.linspace(0, 2 * np.pi, 10, endpoint=False):
        pts = np.array([
            np.sin(eta) * np.cos(t + phi),
            np.sin(eta) * np.sin(t + phi),
            np.cos(eta) * np.cos(t),
            np.cos(eta) * np.sin(t),
        ])
        xyz = np.array([project(pts[:, i]) for i in range(len(t))])
        r = np.linalg.norm(xyz, axis=1)
        ok = r < 4.2
        ax.plot(xyz[ok, 0], xyz[ok, 1], xyz[ok, 2],
                color=plt.cm.plasma(eta / 1.6), lw=0.8, alpha=0.55)

# the plasma core: layered glowing spheres
u = np.linspace(0, 2 * np.pi, 60)
v = np.linspace(0, np.pi, 40)
for radius, color, alpha in [(0.95, "#e85d04", 0.16), (0.7, "#faa307", 0.22),
                             (0.48, "#ffcf56", 0.35), (0.3, "#fff3d6", 0.6)]:
    x = radius * np.outer(np.cos(u), np.sin(v))
    y = radius * np.outer(np.sin(u), np.sin(v))
    z = radius * np.outer(np.ones_like(u), np.cos(v))
    ax.plot_surface(x, y, z, color=color, alpha=alpha, linewidth=0,
                    shade=False)

ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6); ax.set_zlim(-2.6, 2.6)
ax.set_axis_off()
ax.view_init(elev=18, azim=35)
ax.set_title("FUSED - plasma burning in the hypersphere bottle\n"
             "no cusps, no ends, no out (Phoenix 1)",
             color="white", fontsize=13)
fig.tight_layout()
out = "/home/hatch/workspace/fusion/fused_hypersphere.png"
fig.savefig(out, facecolor=fig.get_facecolor())
print("wrote", out)
