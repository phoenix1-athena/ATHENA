#!/usr/bin/env python3
"""Toy retrodiction bench: can a known quantum channel be run backward?

Known-answer test. Random pure qubit states are sent through a known noise
channel (the "present"). A Petz recovery map (quantum Bayes, maximally mixed
prior) reconstructs an estimate of the past state. Fidelity of the
reconstruction is scored against the hidden original, and compared with:
  - the present (noisy) state itself,
  - a wrong-channel recovery control,
  - a shuffled-states control (reconstruct, score against a different past).

Pre-registered pass rule: at moderate noise, mean recovered fidelity must
beat both the present state and both controls.
"""
import json
import numpy as np

rng = np.random.default_rng(20261219)

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def random_pure():
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    v /= np.linalg.norm(v)
    return np.outer(v, v.conj())


def kraus_dephasing(p):
    return [np.sqrt(1 - p / 2) * I, np.sqrt(p / 2) * Z]


def kraus_depolarizing(p):
    return [np.sqrt(1 - 3 * p / 4) * I, np.sqrt(p / 4) * X,
            np.sqrt(p / 4) * Y, np.sqrt(p / 4) * Z]


def kraus_amplitude_damping(g):
    return [np.array([[1, 0], [0, np.sqrt(1 - g)]], dtype=complex),
            np.array([[0, np.sqrt(g)], [0, 0]], dtype=complex)]


CHANNELS = {
    "dephasing": kraus_dephasing,
    "depolarizing": kraus_depolarizing,
    "amplitude_damping": kraus_amplitude_damping,
}


def apply_channel(kraus, rho):
    return sum(k @ rho @ k.conj().T for k in kraus)


def apply_adjoint(kraus, rho):
    return sum(k.conj().T @ rho @ k for k in kraus)


def mat_pow(m, power):
    w, v = np.linalg.eigh((m + m.conj().T) / 2)
    w = np.clip(w, 1e-12, None)
    return v @ np.diag(w ** power) @ v.conj().T


def petz_recovery(kraus, rho_present):
    """Petz map with maximally mixed prior sigma = I/2."""
    sigma = I / 2
    n_sigma = apply_channel(kraus, sigma)
    inner = mat_pow(n_sigma, -0.5) @ rho_present @ mat_pow(n_sigma, -0.5)
    recovered = mat_pow(sigma, 0.5) @ apply_adjoint(kraus, inner) @ mat_pow(sigma, 0.5)
    recovered = (recovered + recovered.conj().T) / 2
    return recovered / np.trace(recovered)


def fidelity(rho, sigma):
    """Uhlmann fidelity (squared convention)."""
    sr = mat_pow(rho, 0.5)
    inner = sr @ sigma @ sr
    w = np.linalg.eigvalsh((inner + inner.conj().T) / 2)
    return float(np.sum(np.sqrt(np.clip(w, 0, None))) ** 2)


def run(n_states=300):
    results = {}
    for name, maker in CHANNELS.items():
        results[name] = {}
        wrong_name = [c for c in CHANNELS if c != name][0]
        for strength in [0.1, 0.3, 0.5, 0.8]:
            kraus = maker(strength)
            wrong_kraus = CHANNELS[wrong_name](strength)
            pasts = [random_pure() for _ in range(n_states)]
            f_present, f_recovered, f_wrong, f_shuffled = [], [], [], []
            for i, past in enumerate(pasts):
                present = apply_channel(kraus, past)
                recovered = petz_recovery(kraus, present)
                wrong = petz_recovery(wrong_kraus, present)
                f_present.append(fidelity(past, present))
                f_recovered.append(fidelity(past, recovered))
                f_wrong.append(fidelity(past, wrong))
                f_shuffled.append(fidelity(pasts[(i + 1) % n_states], recovered))
            results[name][str(strength)] = {
                "present": round(float(np.mean(f_present)), 4),
                "recovered": round(float(np.mean(f_recovered)), 4),
                "wrong_channel_control": round(float(np.mean(f_wrong)), 4),
                "shuffled_control": round(float(np.mean(f_shuffled)), 4),
            }
    return results


if __name__ == "__main__":
    results = run()
    print(json.dumps(results, indent=2))
    moderate = [results[c]["0.3"] for c in results]
    passed = all(
        r["recovered"] > r["present"]
        and r["recovered"] > r["wrong_channel_control"]
        and r["recovered"] > r["shuffled_control"]
        for r in moderate
    )
    print("PRE-REGISTERED PASS RULE (strength 0.3, all channels):",
          "PASS" if passed else "FAIL")
    with open(__file__.rsplit("/", 1)[0] + "/bench_results.json", "w") as fh:
        json.dump({"results": results, "pass_rule_strength_0.3": passed}, fh, indent=2)
