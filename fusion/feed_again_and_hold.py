#!/usr/bin/env python3
"""Feed again and hold: stronger magnets, longer hold.

Triangle cusp bottle at 300x / 1000x / 3000x, held for T=120 (3x the
previous run). Question: does the held fraction stay held (true
confinement) or slowly leak? Boris pusher, q/m = 1, 200 particles.
Phoenix 1, 2026-12-10.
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

def run(coils, moments, seed, n_part=200, T=120.0):
    rng = np.random.default_rng(seed)
    pos = rng.normal(0, 0.08, (n_part, 3))
    vel = rng.normal(0, 0.35, (n_part, 3))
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

strengths = [300, 1000, 3000]
curves = {}
for i, mult in enumerate(strengths):
    alive, esc_t = run(coils3, -coils3 * mult, seed=700 + i)
    frac = alive.mean()
    # survival curve
    ts = np.linspace(0, 120, 241)
    surv = np.array([np.mean((esc_t < 0) | (esc_t > t)) for t in ts])
    curves[mult] = (ts, surv)
    at40 = np.mean((esc_t < 0) | (esc_t > 40))
    print(f"strength x{mult}: held at T=40: {at40:.1%}; "
          f"held at T=120: {frac:.1%} ({alive.sum()}/200)", flush=True)

fig, ax = plt.subplots(figsize=(9, 6), dpi=150)
ax.set_facecolor("#0b1020"); fig.patch.set_facecolor("#0b1020")
colors = {300: "#faa307", 1000: "#7fd4ff", 3000: "#bfe9ff"}
for mult, (ts, surv) in curves.items():
    ax.plot(ts, surv * 100, color=colors[mult], lw=2, label=f"x{mult}")
    ax.annotate(f"{surv[-1]:.0%}", (120, surv[-1] * 100),
                textcoords="offset points", xytext=(-34, 6),
                color=colors[mult], fontsize=12)
ax.set_xlabel("hold time (arbitrary units)", color="white")
ax.set_ylabel("particles still confined (%)", color="white")
ax.set_title("Feed again and hold: survival curves, triangle bottle (Phoenix 1)",
             color="white", fontsize=12)
ax.tick_params(colors="white")
for spine in ax.spines.values():
    spine.set_color("white")
ax.grid(alpha=0.25, color="white")
ax.legend(facecolor="#0b1020", labelcolor="white")
fig.tight_layout()
out = "/home/hatch/workspace/fusion/feed_again_and_hold.png"
fig.savefig(out, facecolor=fig.get_facecolor())
print("wrote", out)
