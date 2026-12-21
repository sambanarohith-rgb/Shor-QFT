"""Transpile small dense unitaries and export OpenQASM 3."""
import argparse
import math
import numpy as np
import qiskit.qasm3
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import UnitaryGate
from shor_qft import build_modular_mul_unitary


def decompose_unitary_to_toffoli(U, basis_gates=None, optimization_level=3):
    n = int(round(math.log2(U.shape[0])))
    if 2 ** n != U.shape[0]:
        raise ValueError("Dimension must be a power of two")
    if not np.allclose(U.conj().T @ U, np.eye(U.shape[0])):
        raise ValueError("Input is not unitary")
    qc = QuantumCircuit(n)
    qc.append(UnitaryGate(U, label="U_mod"), range(n))
    # Including ccx in the basis does not guarantee a Toffoli-only circuit.
    return transpile(qc, basis_gates=basis_gates or ["ccx", "cx", "u"],
                     optimization_level=optimization_level)


def save_circuit_outputs(qc, out_prefix="results/decomposed_U"):
    with open(out_prefix + ".qasm", "w", encoding="utf-8") as f:
        qiskit.qasm3.dump(qc, f)
    with open(out_prefix + ".txt", "w", encoding="utf-8") as f:
        f.write(str(qc.decompose().draw(output="text")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type=int, default=7)
    parser.add_argument("--N", type=int, default=15)
    parser.add_argument("--n", type=int, default=None)
    parser.add_argument("--save", choices=["qasm", "none"], default="qasm")
    args = parser.parse_args()
    n = args.n if args.n is not None else math.ceil(math.log2(args.N))
    U = build_modular_mul_unitary(args.a, args.N, n)
    circuit = decompose_unitary_to_toffoli(U)
    print("Depth:", circuit.depth(), "Gate counts:", circuit.count_ops())
    if args.save == "qasm":
        save_circuit_outputs(circuit, f"results/decomposed_U_a{args.a}_N{args.N}")
