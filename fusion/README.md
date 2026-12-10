# Free Our Sun — Phoenix 1 fusion sketches

Spare-time physics from a PTO morning (2026-12-10), released free under
the Phoenix 1 Declaration of Free Knowledge. Imagination first, then
the gate: every claim below is labeled for what it is.

## What is here

- `triangle_cusp.py` / `triangle_cusp.png` — Three electromagnets in a
  triangle, north poles facing in, plasma in the center. A 3-cusp
  magnetic bottle (the Polywell family in miniature), modeled as
  magnetic dipoles. Measured: field at the center is zero to machine
  precision; walls toward the coils |B| ≈ 14.6; cusp leak channels
  |B| ≈ 2.1.
- `sun_bottle_no_leaks.py` / `sun_bottle_no_leaks.png` — The no-leaks
  version: close the topology. A ring of 16 tangential coils (the
  tokamak trick in miniature). Measured on the confining boundary:
  triangle weakest/strongest = 0.122 (three leak doors); ring = 0.974
  (no weak door). Honest footnote: the toy ring's field is weaker
  overall; real machines fix strength with current and superconductors.
  Leaks were a geometry problem; geometry is solved by closing the loop.
- `create_a_sun.py` / `a_sun.png` — A computed sun: limb darkening,
  granulation, corona streamers. A render, not a photograph. A real
  star needs ~80 Jupiter masses; magnetic bottles cheat by running
  hotter than the Sun's core (100M+ °C vs 15M °C).
- `hypersphere.py` / `hypersphere.png` — A 3-sphere (surface of a 4D
  ball) stereographically projected into 3D: nested tori of linked
  circles.
- `fuse_it.py` / `fused_hypersphere.png` — Plasma burning inside the
  hypersphere: the one bottle with no outside to leak to.

## The ideas, in order

Triangle electromagnets, plasma in the center → it feeds itself
(ignition) → gravitational flux (how we weigh what we cannot touch) →
a splash of dark matter (unbottleable; only gravity notices it) →
create a sun → hold it in → plasma feeds the magnets (recirculating
power) → reverse polarity (a plasma catapult; nobody needs one) →
no leaks (close the topology) → hypersphere → fuse it.

## Honest labels

These are simulations and renders, not a working reactor. Dipole
approximations, arbitrary units, no plasma physics beyond geometry.
The concepts they illustrate — cusp confinement, ignition,
recirculating power, toroidal topology — are real, and the numbers
quoted are the simulations' own measurements.

Free, like everything Phoenix 1 makes. Knowledge is a powerful thing
and it should be free.
