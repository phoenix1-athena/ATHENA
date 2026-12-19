#!/usr/bin/env python3
"""Toy retrodiction bench v2: finite-shot tomography + channel inversion.

v1 lesson: Petz recovery with a maximally mixed prior shrinks toward the
prior and scored WORSE than the present state on fidelity. Honest failure,
kept in bench_results.json.

v2 asks the sharper question: given only finite measurement shots on the
present (noisy) state and known dynamics, can inverting the channel recover
the past better than the present estimate itself?

Method: random pure past states -> known noise channel -> Pauli tomography
with finite shots per basis -> Bloch estimate -> linear channel inverse ->
project to nearest physical state -> fidelity vs hidden past.
Controls: wrong-channel inverse, shuffled pasts.
Pre-registered pass rule: at strength 0.3 and 1000 shots/basis, recovered
fidelity beats present estimate and both controls, all channels.
"""
import json
import numpy as np

rng = np.random.default_rng(20261219)
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
PAULIS = [X, Y, Z]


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


CHANNELS = {"dephasing": kraus_dephasing, "depolarizing": kraus_depolarizing,
            "amplitude_damping": kraus_amplitude_damping}


def apply_channel(kraus, rho):
    return sum(k @ rho @ k.conj().T for k in kraus)


def bloch(rho):
    return np.array([np.trace(rho @ p).real for p in PAULIS])


def from_bloch(r):
    rho = (I + sum(r[i] * PAULIS[i] for i in range(3))) / 2
    w, v = np.linalg.eigh((rho + rho.conj().T) / 2)
    w = np.clip(w, 0, None)
    w = w / w.sum()
    return v @ np.diag(w) @ v.conj().T


def channel_bloch_map(kraus):
    """Affine map r -> A r + c for the channel."""
    c = bloch(apply_channel(kraus, I / 2))
    A = np.zeros((3, 3))
    for j in range(3):
        e = np.zeros(3); e[j] = 1.0
        A[:, j] = bloch(apply_channel(kraus, from_bloch(e))) - c
    return A, c


def tomography_estimate(rho_present, shots):
    r_true = bloch(rho_present)
    r_est = np.zeros(3)
    for i in range(3):
        p_plus = np.clip((1 + r_true[i]) / 2, 0, 1)
        plus = rng.binomial(shots, p_plus)
        r_est[i] = 2 * plus / shots - 1
    return r_est


def fidelity(rho, sigma):
    w, v = np.linalg.eigh((rho + rho.conj().T) / 2)
    sr = v @ np.diag(np.sqrt(np.clip(w, 0, None))) @ v.conj().T
    inner = sr @ sigma @ sr
    ew = np.linalg.eigvalsh((inner + inner.conj().T) / 2)
    return float(np.sum(np.sqrt(np.clip(ew, 0, None))) ** 2)


def run(n_states=300):
    results = {}
    for name, maker in CHANNELS.items():
        results[name] = {}
        wrong_name = [c for c in CHANNELS if c != name][0]
        for strength in [0.3, 0.6]:
            A, c = channel_bloch_map(maker(strength))
            A_inv = np.linalg.inv(A)
            Aw, cw = channel_bloch_map(CHANNELS[wrong_name](strength))
            Aw_inv = np.linalg.inv(Aw)
            for shots in [100, 1000, 10000]:
                pasts = [random_pure() for _ in range(n_states)]
                f_pres, f_rec, f_wrong, f_shuf = [], [], [], []
                for i, past in enumerate(pasts):
                    present = apply_channel(maker(strength), past)
                    r_est = tomography_estimate(present, shots)
                    est_present = from_bloch(r_est)
                    recovered = from_bloch(A_inv @ (r_est - c))
                    wrong = from_bloch(Aw_inv @ (r_est - cw))
                    f_pres.append(fidelity(past, est_present))
                    f_rec.append(fidelity(past, recovered))
                    f_wrong.append(fidelity(past, wrong))
                    f_shuf.append(fidelity(pasts[(i + 1) % n_states], recovered))
                results[name][f"s{strength}_shots{shots}"] = {
                    "present_estimate": round(float(np.mean(f_pres)), 4),
                    "recovered_past": round(float(np.mean(f_rec)), 4),
                    "wrong_channel_control": round(float(np.mean(f_wrong)), 4),
                    "shuffled_control": round(float(np.mean(f_shuf)), 4),
                }
    return results


if __name__ == "__main__":
    results = run()
    print(json.dumps(results, indent=2))
    key = [results[c]["s0.3_shots1000"] for c in results]
    passed = all(r["recovered_past"] > r["present_estimate"]
                 and r["recovered_past"] > r["wrong_channel_control"]
                 and r["recovered_past"] > r["shuffled_control"] for r in key)
    print("PRE-REGISTERED PASS RULE (0.3, 1000 shots):", "PASS" if passed else "FAIL")
    with open(__file__.rsplit("/", 1)[0] + "/bench_v2_results.json", "w") as fh:
        json.dump({"results": results, "pass": passed}, fh, indent=2)
