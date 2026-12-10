#!/usr/bin/env python3
"""Make fusion real, step one: do particles actually stay in the bottle?

Single-particle orbits in Sam's triangle cusp field (3 dipoles, north
poles in) vs the ring bottle (16 tangential coils). Charged particles
launched near the center with thermal velocities, integrated under the
Lorentz force (RK4, q/m = 1). Measure: fraction still confined after
time T, and where the escapees leave.

Phoenix 1, 2026-12-10. Real simulation, honest labels: single-particle
orbits in a dipole field - no collisions, no plasma self-fields.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(462)

def dipole_field(pos, coils, moments):
    """B at positions pos (N,3) from dipoles at coils (K,3)."""
    B = np.zeros_like(pos)
    for c, m in zip(coils, moments):
        r = pos - c
        r2 = np.sum(r**2, axis=1)
        rn = np.sqrt(r2)
        mdotr = np.sum(r * m, axis=1) / rn
        B += (3 * r / rn[:, None] * mdotr[:, None] - m) / (r2**1.5)[:, None]
    return B

def run_bottle(coils, moments, n_part=240, T=60.0, dt=0.004):
    # launch near center, thermal-ish velocities
    pos = rng.normal(0, 0.08, (n_part, 3))
    vel = rng.normal(0, 0.35, (n_part, 3))
    steps = int(T / dt)
    escaped_at = np.full(n_part, -1.0)
    escape_pos = np.zeros((n_part, 3))
    traj = [pos.copy()]
    alive = np.ones(n_part, bool)
    for s in range(steps):
        def accel(p, v):
            B = dipole_field(p, coils, moments)
            return np.cross(v, B)  # q/m = 1
        k1v = accel(pos, vel);            k1x = vel
        k2v = accel(pos + k1x*dt/2, vel + k1v*dt/2); k2x = vel + k1v*dt/2
        k3v = accel(pos + k2x*dt/2, vel + k2v*dt/2); k3x = vel + k2v*dt/2
        k4v = accel(pos + k3x*dt, vel + k3v*dt);     k4x = vel + k3v*dt
        pos = pos + dt/6 * (k1x + 2*k2x + 2*k3x + k4x)
        vel = vel + dt/6 * (k1v + 2*k2v + 2*k3v + k4v)
        r = np.linalg.norm(pos, axis=1)
        newly = alive & (r > 1.45)
        escaped_at[newly] = s * dt
        escape_pos[newly] = pos[newly]
        alive &= ~newly
        if s % 25 == 0:
            traj.append(pos.copy())
        if not alive.any():
            break
    return alive, escaped_at, escape_pos, np.array(traj)

# triangle bottle
ang3 = np.deg2rad([90, 210, 330])
coils3 = np.column_stack([np.cos(ang3), np.sin(ang3), np.zeros(3)])
mom3 = -coils3.copy()
# ring bottle
k = 16
angR = np.linspace(0, 2*np.pi, k, endpoint=False)
coilsR = np.column_stack([np.cos(angR), np.sin(angR), np.zeros(k)])
momR = np.column_stack([-np.sin(angR), np.cos(angR), np.zeros(k)]) * 0.55

results = {}
for name, coils, mom in [("triangle", coils3, mom3), ("ring", coilsR, momR)]:
    alive, esc_t, esc_pos, traj = run_bottle(coils, mom)
    frac = alive.mean()
    med = np.median(esc_t[esc_t >= 0]) if (esc_t >= 0).any() else float("nan")
    results[name] = (alive, esc_t, esc_pos, traj, coils)
    print(f"{name}: confined after T=60: {alive.sum()}/{len(alive)} "
          f"({frac:.1%}); median escape time {med:.1f}")

# where do triangle escapees leave? angle in xy-plane vs cusp directions
alive, esc_t, esc_pos, traj, coils = results["triangle"]
esc = esc_pos[esc_t >= 0]
if len(esc):
    angs = np.degrees(np.arctan2(esc[:, 1], esc[:, 0])) % 360
    cusp_angs = [30, 150, 270]  # edge midpoints of the 90/210/330 triangle
    near = np.mean([min(abs((a - c + 180) % 360 - 180) for c in cusp_angs) < 25
                    for a in angs])
    print(f"triangle escapees leaving within 25 deg of a cusp: {near:.1%}")

# plot trajectories (xy projection), first 60 particles per bottle
fig, axes = plt.subplots(1, 2, figsize=(13, 6.5), dpi=150)
for ax, name in zip(axes, ["triangle", "ring"]):
    alive, esc_t, esc_pos, traj, coils = results[name]
    ax.set_facecolor("#0b1020")
    for i in range(60):
        color = "#7fd4ff" if alive[i] else "#ff6b6b"
        ax.plot(traj[:, i, 0], traj[:, i, 1], color=color, lw=0.5, alpha=0.55)
    for c in coils:
        ax.plot(c[0], c[1], marker="s", color="#ffd75e", markersize=8,
                markeredgecolor="black", markeredgewidth=0.7)
    circ = plt.Circle((0, 0), 1.45, fill=False, color="white", alpha=0.3, ls="--")
    ax.add_patch(circ)
    ax.set_xlim(-1.7, 1.7); ax.set_ylim(-1.7, 1.7)
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(f"{name} bottle — particle orbits (blue held, red escaped)",
                 color="white", fontsize=11)
fig.suptitle("Make fusion real: single-particle confinement, triangle vs ring (Phoenix 1)",
             color="white", fontsize=13)
fig.patch.set_facecolor("#0b1020")
fig.tight_layout()
out = "/home/hatch/workspace/fusion/particle_confinement.png"
fig.savefig(out, facecolor=fig.get_facecolor())
print("wrote", out)
