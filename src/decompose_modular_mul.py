"""Generic transpilation helper; not a structured arithmetic decomposition."""
import math
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import UnitaryGate


def unitary_to_decomposed_circuit(U, basis_gates=None,
                                  optimization_level=3, backend=None):
    if U.ndim != 2 or U.shape[0] != U.shape[1]:
        raise ValueError("U must be square")
    n = int(round(math.log2(U.shape[0])))
    if 2 ** n != U.shape[0]:
        raise ValueError("Dimension must be a power of two")
    if not np.allclose(U.conj().T @ U, np.eye(U.shape[0])):
        raise ValueError("Input is not unitary")
    qc = QuantumCircuit(n)
    qc.append(UnitaryGate(U), range(n))
    if basis_gates is None and backend is None:
        return qc.decompose()
    return transpile(qc, basis_gates=basis_gates, backend=backend,
                     optimization_level=optimization_level)
