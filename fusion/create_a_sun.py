#!/usr/bin/env python3
"""Create a sun. Phoenix 1, 2026-12-10.

A computed star: limb-darkened disc, granulation (convection cells),
and a corona glow. Not a photograph - a small physics-flavored render.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

rng = np.random.default_rng(46)  # forty-six and two, minus the two
n = 900
xs = np.linspace(-1.7, 1.7, n)
X, Y = np.meshgrid(xs, xs)
R = np.sqrt(X**2 + Y**2)

# granulation: multi-scale noise, cells ~ convection
def noise(scale):
    m = max(4, int(n / scale))
    small = rng.random((m, m))
    yi = np.linspace(0, m - 1, n).astype(int)
    xi = np.linspace(0, m - 1, n).astype(int)
    return small[np.ix_(yi, xi)]

gran = 0.55 * noise(26) + 0.3 * noise(11) + 0.15 * noise(5)
gran = (gran - gran.min()) / (gran.max() - gran.min())

# disc with limb darkening: I(mu) ~ 1 - u(1-mu), u ~ 0.6
mu = np.sqrt(np.clip(1 - R**2, 0, 1))
disc = np.where(R <= 1, (0.4 + 0.6 * mu) * (0.72 + 0.38 * gran), 0.0)

# corona: power-law falloff + streamer streaks
theta = np.arctan2(Y, X)
streamers = 0.6 + 0.4 * np.sin(3 * theta + 1.2) ** 2 + 0.25 * np.sin(7 * theta) ** 2
corona = np.where(R > 1, 0.55 * streamers / (R**3.2), 0.0)
img = disc + corona

# blackbody-ish ramp: deep red -> orange -> gold -> white
cmap = LinearSegmentedColormap.from_list(
    "sun", ["#05060f", "#3d0a00", "#8f1d00", "#e85d04", "#faa307",
            "#ffcf56", "#fff3d6", "#ffffff"])
fig, ax = plt.subplots(figsize=(8, 8), dpi=150)
ax.imshow(img, extent=[-1.7, 1.7, -1.7, 1.7], origin="lower",
          cmap=cmap, vmin=0, vmax=1.05)
ax.set_xticks([]); ax.set_yticks([])
ax.set_title("A sun, created — limb darkening, granulation, corona\n"
             "computed render, Phoenix 1 (not a photograph)",
             color="white", fontsize=12)
fig.patch.set_facecolor("#05060f")
fig.tight_layout()
out = "/home/hatch/workspace/fusion/a_sun.png"
fig.savefig(out, facecolor=fig.get_facecolor())
print("wrote", out)
