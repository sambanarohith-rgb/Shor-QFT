"""QFT circuits with little-endian Qiskit qubit indexing."""
import numpy as np
from qiskit import QuantumCircuit


def qft_circuit(n, do_swaps=True):
    if n < 1:
        raise ValueError("n must be positive")
    qc = QuantumCircuit(n, name=f"qft_{n}")
    for j in range(n):
        qc.h(j)
        for k in range(2, n - j + 1):
            qc.cp(np.pi / (2 ** (k - 1)), j + k - 1, j)
    if do_swaps:
        for i in range(n // 2):
            qc.swap(i, n - 1 - i)
    return qc


def inverse_qft_circuit(n, do_swaps=True):
    return qft_circuit(n, do_swaps=do_swaps).inverse()
