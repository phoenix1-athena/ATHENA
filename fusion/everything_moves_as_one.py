#!/usr/bin/env python3
"""Everything moves as one: rigid rotation in the triangle bottle.

Sam's idea, 2026-12-10: launch the plasma rotating as one body
(solid-body rotation about the bottle axis) and measure confinement
vs the non-rotating case at the same magnet strength (300x).
Rotating-plasma confinement is a real family (centrifugal mirrors,
E x B rotation). Boris pusher, q/m = 1, 200 particles, T=60.
Phoenix 1.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def dipole_field(pos, coils, moments):
    B = np.zeros_like(pos)
    for c, m in zip(coils, moments):
        r = pos - c
        r2 = np.sum(r**2, axis=1)
        rn = np.sqrt(r2)
        mdotr = np.sum(r * m, axis=1) / rn
        B += (3 * r / rn[:, None] * mdotr[:, None] - m) / (r2**1.5)[:, None]
    return B

def run(coils, moments, omega, seed, n_part=200, T=60.0):
    rng = np.random.default_rng(seed)
    pos = rng.normal(0, 0.08, (n_part, 3))
    vel = rng.normal(0, 0.35, (n_part, 3))
    # solid-body rotation about z: v += Omega x r
    vel[:, 0] += -omega * pos[:, 1]
    vel[:, 1] += omega * pos[:, 0]
    bscale = np.linalg.norm(moments[0])
    dt = 0.004 / max(1.0, bscale**0.7)
    steps = int(T / dt)
    alive = np.ones(n_part, bool)
    esc_t = np.full(n_part, -1.0)
    for s in range(steps):
        B = dipole_field(pos, coils, moments)
        t_vec = B * (dt / 2)
        t2 = np.sum(t_vec**2, axis=1, keepdims=True)
        s_vec = 2 * t_vec / (1 + t2)
        v_prime = vel + np.cross(vel, t_vec)
        vel = vel + np.cross(v_prime, s_vec)
        pos = pos + vel * dt
        r = np.linalg.norm(pos, axis=1)
        newly = alive & (r > 1.45)
        esc_t[newly] = s * dt
        alive &= ~newly
        if not alive.any():
            break
    return alive, esc_t

ang3 = np.deg2rad([90, 210, 330])
coils3 = np.column_stack([np.cos(ang3), np.sin(ang3), np.zeros(3)])
moments = -coils3 * 300

omegas = [0.0, 0.5, 1.0, 2.0, 4.0]
fracs = []
for i, om in enumerate(omegas):
    alive, esc_t = run(coils3, moments, om, seed=900 + i)
    fracs.append(alive.mean())
    print(f"Omega={om}: held at T=60: {alive.sum()}/200 ({alive.mean():.1%})",
          flush=True)

fig, ax = plt.subplots(figsize=(9, 6), dpi=150)
ax.set_facecolor("#0b1020"); fig.patch.set_facecolor("#0b1020")
ax.plot(omegas, np.array(fracs) * 100, marker="o", color="#7fd4ff",
        lw=2, markersize=8)
for x, y in zip(omegas, fracs):
    ax.annotate(f"{y:.0%}", (x, y * 100), textcoords="offset points",
                xytext=(0, 10), color="white", ha="center", fontsize=11)
ax.set_xlabel("rigid rotation rate Omega (arbitrary units)", color="white")
ax.set_ylabel("particles still confined at T=60 (%)", color="white")
ax.set_title("Everything moves as one: rotation vs confinement, triangle 300x (Phoenix 1)",
             color="white", fontsize=12)
ax.tick_params(colors="white")
for spine in ax.spines.values():
    spine.set_color("white")
ax.grid(alpha=0.25, color="white")
fig.tight_layout()
out = "/home/hatch/workspace/fusion/everything_moves_as_one.png"
fig.savefig(out, facecolor=fig.get_facecolor())
print("wrote", out)
