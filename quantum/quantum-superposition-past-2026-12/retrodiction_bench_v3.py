#!/usr/bin/env python3
"""Bench v3: environment-fragment records.

Target qubit (random pure past) interacts with 8 environment qubits.
Two dynamics:
  pointer    - each env qubit conditionally rotates on target |1>:
               redundant classical record of the Z observable.
  scrambling - random circuit layers entangle target+env: record spread
               into correlations, no single fragment holds it plainly.

Reconstruction: ridge regression from exact fragment density-matrix
features (Pauli expectations) to the past Bloch vector, train/test split,
projected physical, fidelity vs hidden past. Controls: shuffled training
labels. Fragment sizes 1, 2, 4 env qubits.

Pre-registered expectations:
  - pointer fragments recover Z well, phase poorly: fidelity ceiling.
  - scrambling fragments improve with fragment size but stay below pointer
    at small fragments.
  - shuffled-label control collapses toward chance (~0.5-0.65 fidelity
    for a prior-only guess; exact value reported, not assumed).
"""
import itertools
import json
import numpy as np

rng = np.random.default_rng(20261219)
N_ENV = 8
N_Q = 1 + N_ENV
DIM = 2 ** N_Q
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
PAULIS = [I2, X, Y, Z]


def random_pure_vec():
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    return v / np.linalg.norm(v)


def bloch_of_vec(v):
    rho = np.outer(v, v.conj())
    return np.array([np.trace(rho @ p).real for p in [X, Y, Z]])


def from_bloch(r):
    rho = (I2 + sum(r[i] * [X, Y, Z][i] for i in range(3))) / 2
    w, v = np.linalg.eigh((rho + rho.conj().T) / 2)
    w = np.clip(w, 0, None); w = w / w.sum()
    return v @ np.diag(w) @ v.conj().T


def fidelity(rho, sigma):
    w, v = np.linalg.eigh((rho + rho.conj().T) / 2)
    sr = v @ np.diag(np.sqrt(np.clip(w, 0, None))) @ v.conj().T
    ew = np.linalg.eigvalsh((sr @ sigma @ sr + (sr @ sigma @ sr).conj().T) / 2)
    return float(np.sum(np.sqrt(np.clip(ew, 0, None))) ** 2)


def apply_1q(state, gate, qubit):
    t = state.reshape([2] * N_Q)
    t = np.tensordot(gate, t, axes=([1], [qubit]))
    t = np.moveaxis(t, 0, qubit)
    return t.reshape(DIM)


def apply_cnot(state, control, target):
    t = state.reshape([2] * N_Q).copy()
    idx = [slice(None)] * N_Q
    idx[control] = 1
    sub = t[tuple(idx)]
    sub = np.flip(sub, axis=target - (1 if target > control else 0))
    t[tuple(idx)] = sub
    return t.reshape(DIM)


def ry(theta):
    return np.array([[np.cos(theta / 2), -np.sin(theta / 2)],
                     [np.sin(theta / 2), np.cos(theta / 2)]], dtype=complex)


def pointer_dynamics(state, theta=1.1):
    # env qubit e rotates by theta only if target is |1>
    t = state.reshape([2] * N_Q).copy()
    for e in range(1, N_Q):
        idx = [slice(None)] * N_Q
        idx[0] = 1
        sub = t[tuple(idx)]
        axis = e - 1
        sub = np.tensordot(ry(theta), sub, axes=([1], [axis]))
        sub = np.moveaxis(sub, 0, axis)
        t[tuple(idx)] = sub
    return t.reshape(DIM)


def random_1q():
    a, b, c = rng.uniform(0, 2 * np.pi, 3)
    rz = lambda p: np.diag([np.exp(-1j * p / 2), np.exp(1j * p / 2)])
    return rz(a) @ ry(b) @ rz(c)


_FIXED_CIRCUIT = None

def scrambling_dynamics(state, depth=3):
    # Fixed known circuit, generated once: dynamics are known, state is not.
    global _FIXED_CIRCUIT
    if _FIXED_CIRCUIT is None:
        _FIXED_CIRCUIT = [[random_1q() for _ in range(N_Q)] for _ in range(depth)]
    for layer in _FIXED_CIRCUIT:
        for q in range(N_Q):
            state = apply_1q(state, layer[q], q)
        for q in range(N_Q - 1):
            state = apply_cnot(state, q, q + 1)
    return state


def fragment_features(state, frag_qubits):
    """Pauli expectations of the fragment reduced state."""
    t = state.reshape([2] * N_Q)
    keep = list(frag_qubits)
    trace_out = [q for q in range(N_Q) if q not in keep]
    rho = np.tensordot(t, t.conj(), axes=(trace_out, trace_out))
    # rho axes: keep..., keep...
    k = len(keep)
    rho = rho.reshape(2 ** k, 2 ** k)
    feats = []
    for combo in itertools.product(range(4), repeat=k):
        if all(c == 0 for c in combo):
            continue
        op = PAULIS[combo[0]]
        for c in combo[1:]:
            op = np.kron(op, PAULIS[c])
        feats.append(np.trace(rho @ op).real)
    return np.array(feats)


def dataset(dynamics, n):
    pasts, states = [], []
    for _ in range(n):
        v = random_pure_vec()
        pasts.append(v)
        state = np.zeros(DIM, dtype=complex)
        state[:2] = v  # target qubit most significant, env |0...0>
        # build properly: kron target with env zeros
        state = np.kron(v, np.eye(2 ** N_ENV, dtype=complex)[0])
        states.append(dynamics(state))
    return pasts, states


def ridge_fit(Xtr, Ytr, lam=1.0):
    Xb = np.hstack([Xtr, np.ones((len(Xtr), 1))])
    A = Xb.T @ Xb + lam * np.eye(Xb.shape[1])
    return np.linalg.solve(A, Xb.T @ Ytr)


def ridge_predict(W, Xte):
    Xb = np.hstack([Xte, np.ones((len(Xte), 1))])
    return Xb @ W


def run():
    results = {}
    for name, dyn in [("pointer", pointer_dynamics),
                      ("scrambling", scrambling_dynamics)]:
        pasts, states = dataset(dyn, 1600)
        blochs = np.array([bloch_of_vec(v) for v in pasts])
        results[name] = {}
        for k in [1, 2, 4]:
            frag = list(range(1, 1 + k))
            feats = np.array([fragment_features(s, frag) for s in states])
            Xtr, Xte = feats[:1200], feats[1200:]
            Ytr, Yte = blochs[:1200], blochs[1200:]
            W = ridge_fit(Xtr, Ytr)
            pred = ridge_predict(W, Xte)
            fids = [fidelity(np.outer(pasts[1200 + i], pasts[1200 + i].conj()),
                             from_bloch(pred[i])) for i in range(len(pred))]
            # shuffled-label control
            perm = rng.permutation(len(Ytr))
            Wsh = ridge_fit(Xtr, Ytr[perm])
            pred_sh = ridge_predict(Wsh, Xte)
            fids_sh = [fidelity(np.outer(pasts[1200 + i], pasts[1200 + i].conj()),
                                from_bloch(pred_sh[i])) for i in range(len(pred_sh))]
            # Z-component recovery correlation
            z_corr = float(np.corrcoef(pred[:, 2], Yte[:, 2])[0, 1])
            results[name][f"fragment_{k}"] = {
                "recovered_fidelity": round(float(np.mean(fids)), 4),
                "shuffled_control": round(float(np.mean(fids_sh)), 4),
                "z_correlation": round(z_corr, 4),
            }
    return results


if __name__ == "__main__":
    results = run()
    print(json.dumps(results, indent=2))
    with open(__file__.rsplit("/", 1)[0] + "/bench_v3_results.json", "w") as fh:
        json.dump(results, fh, indent=2)
