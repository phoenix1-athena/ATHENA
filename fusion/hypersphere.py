#!/usr/bin/env python3
"""Activate hypersphere. Phoenix 1, 2026-12-10.

A 3-sphere (the surface of a 4D ball) stereographically projected into
3D space: nested tori + linked circles, the classic shadow of S^3.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

fig = plt.figure(figsize=(8, 8), dpi=150)
ax = fig.add_subplot(111, projection="3d")
ax.set_facecolor("#05060f")
fig.patch.set_facecolor("#05060f")

# Hopf-like fibers: circles on S^3 at fixed eta, projected to 3D
def project(p):
    # stereographic from (0,0,0,1): (x,y,z,w) -> (x,y,z)/(1-w)
    return p[:3] / (1.0 - p[3])

t = np.linspace(0, 2 * np.pi, 220)
for eta in np.linspace(0.18, 1.35, 7):
    for phi in np.linspace(0, 2 * np.pi, 10, endpoint=False):
        # circle: (sin eta cos(t+phi), sin eta sin(t+phi),
        #          cos eta cos t,      cos eta sin t)
        pts = np.array([
            np.sin(eta) * np.cos(t + phi),
            np.sin(eta) * np.sin(t + phi),
            np.cos(eta) * np.cos(t),
            np.cos(eta) * np.sin(t),
        ])
        xyz = np.array([project(pts[:, i]) for i in range(len(t))])
        r = np.linalg.norm(xyz, axis=1)
        ok = r < 4.2
        color = plt.cm.plasma(eta / 1.6)
        ax.plot(xyz[ok, 0], xyz[ok, 1], xyz[ok, 2],
                color=color, lw=0.9, alpha=0.85)

ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6); ax.set_zlim(-2.6, 2.6)
ax.set_axis_off()
ax.view_init(elev=18, azim=35)
ax.set_title("HYPERSPHERE ACTIVATED\n"
             "S^3 stereographic shadow - nested tori, linked circles (Phoenix 1)",
             color="white", fontsize=13)
fig.tight_layout()
out = "/home/hatch/workspace/fusion/hypersphere.png"
fig.savefig(out, facecolor=fig.get_facecolor())
print("wrote", out)
