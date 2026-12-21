"""Small-instance Shor period finding using QPE and modular multiplication."""
import argparse
import math
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import UnitaryGate
from qiskit_aer import AerSimulator
from qft_circuit import inverse_qft_circuit
from postprocessing import estimate_periods


def is_coprime(a, N):
    return math.gcd(a, N) == 1


def build_modular_mul_unitary(a, N, n_function_qubits):
    """Build U_a|y> = |a*y mod N>; leave unused basis states unchanged."""
    if N < 2:
        raise ValueError("N must be at least 2")
    if not is_coprime(a, N):
        raise ValueError("a and N must be coprime")
    if n_function_qubits < math.ceil(math.log2(N)):
        raise ValueError("Not enough function-register qubits")
    dim = 2 ** n_function_qubits
    U = np.zeros((dim, dim), dtype=complex)
    for y in range(N):
        U[(a * y) % N, y] = 1.0
    for y in range(N, dim):
        U[y, y] = 1.0
    return U


def build_period_finding_circuit(a=7, N=15, t=8):
    """Build QPE with the function register initialized to |1>."""
    if t < 1:
        raise ValueError("t must be positive")
    n_function_qubits = math.ceil(math.log2(N))
    U = build_modular_mul_unitary(a, N, n_function_qubits)
    qc = QuantumCircuit(t + n_function_qubits, t)
    for control in range(t):
        qc.h(control)
    qc.x(t)
    # Control j applies U**(2**j); control 0 is the least-significant phase bit.
    for j in range(t):
        power = np.linalg.matrix_power(U, 2 ** j)
        controlled_power = UnitaryGate(power, label=f"U^{2**j}").control(1)
        targets = [t + q for q in range(n_function_qubits)]
        qc.append(controlled_power, [j] + targets)
    qc.compose(inverse_qft_circuit(t, do_swaps=True), range(t), inplace=True)
    for j in range(t):
        qc.measure(j, j)
    return qc


def build_and_run(a=7, N=15, t=8, shots=4096,
                  backend_name="aer_simulator", seed_simulator=1234):
    if not is_coprime(a, N):
        raise ValueError("a must be coprime with N")
    if backend_name != "aer_simulator":
        raise ValueError("Only the local aer_simulator backend is supported")
    circuit = build_period_finding_circuit(a, N, t)
    backend = AerSimulator()
    compiled = transpile(circuit, backend)
    result = backend.run(compiled, shots=shots,
                         seed_simulator=seed_simulator).result()
    counts = result.get_counts(compiled)
    estimates = estimate_periods(counts, 2 ** t, a, N)
    successful = next((item for item in estimates if item["factors"]), None)
    period = successful["period"] if successful else None
    factors = successful["factors"] if successful else None
    return {"counts": counts, "period": period, "factors": factors,
            "estimates": estimates, "circuit": circuit}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type=int, default=7)
    parser.add_argument("--N", type=int, default=15)
    parser.add_argument("--t", type=int, default=8)
    parser.add_argument("--shots", type=int, default=4096)
    parser.add_argument("--backend", type=str, default="aer_simulator")
    parser.add_argument("--seed", type=int, default=1234)
    args = parser.parse_args()
    output = build_and_run(args.a, args.N, args.t, args.shots,
                           args.backend, args.seed)
    print("Measurement counts:", output["counts"])
    print("Validated period:", output["period"])
    print("Factors:", output["factors"])
    if output["factors"] is None:
        print("No non-trivial factors recovered; try another base or more shots.")
