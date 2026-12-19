#!/usr/bin/env python3
"""IBM Quantum retrodiction circuit sketch (Qiskit).

Prepare a known past state, let real hardware noise be the channel,
tomograph the present in X/Y/Z bases, invert the estimated channel
offline, score fidelity vs the known past. Run on phoenix-1 instance
once sign-in works. Nothing here has been run on hardware yet.
"""
from qiskit import QuantumCircuit

# Past state: Ry(0.9) Rz(0.4) |0>  (known answer)
# Present: same circuit, hardware noise does the scrambling.
# Three tomography variants append basis rotations before measurement.

def past_circuit(basis="Z"):
    qc = QuantumCircuit(1, 1)
    qc.ry(0.9, 0)
    qc.rz(0.4, 0)
    if basis == "X":
        qc.h(0)
    elif basis == "Y":
        qc.sdg(0)
        qc.h(0)
    qc.measure(0, 0)
    return qc

if __name__ == "__main__":
    for basis in ["X", "Y", "Z"]:
        print(basis)
        print(past_circuit(basis).draw())
