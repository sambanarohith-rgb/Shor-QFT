import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import UnitaryGate

def unitary_to_decomposed_circuit(U, basis_gates=None, optimization_level=3, backend=None):
    n = int(np.log2(U.shape[0]))
    u_gate = UnitaryGate(U)
    qc = QuantumCircuit(n)
    qc.append(u_gate, list(range(n)))
    if basis_gates is None:
        return qc.decompose()
    else:
        transpiled = transpile(qc, basis_gates=basis_gates, optimization_level=optimization_level, backend=backend)
        return transpiled
