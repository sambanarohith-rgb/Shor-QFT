import argparse, math, numpy as np
from qiskit import QuantumCircuit, Aer, execute
from qiskit.circuit.library import UnitaryGate
from qft_circuit import inverse_qft_circuit
from postprocessing import get_period_and_factors

def is_coprime(a, N):
    from math import gcd
    return gcd(a, N) == 1

def build_modular_mul_unitary(a, N, n_function_qubits):
    dim = 2 ** n_function_qubits
    U = np.eye(dim, dtype=complex)
    for y in range(N):
        ay = (a * y) % N
        U[ay, y] = 1.0
        U[y, y] = 0.0
    return U

def build_and_run(a=7, N=15, t=9, shots=1000, backend_name='aer_simulator'):
    if not is_coprime(a, N):
        raise ValueError('a must be coprime with N')
    n_function_qubits = math.ceil(math.log2(N))
    U = build_modular_mul_unitary(a, N, n_function_qubits)
    powers = [np.linalg.matrix_power(U, 2**j) for j in range(t)]
    qc = QuantumCircuit(t + n_function_qubits, t)
    for i in range(t): qc.h(i)
    qc.x(t)
    for j in range(t):
        Uj = UnitaryGate(powers[j]); ctrl_Uj = Uj.control(1)
        ctrl = j; targets = [t + q for q in range(n_function_qubits)]
        qc.append(ctrl_Uj, [ctrl] + targets)
    iqft = inverse_qft_circuit(t, do_swaps=True); qc.compose(iqft, range(t), inplace=True)
    for i in range(t): qc.measure(i, i)
    backend = Aer.get_backend(backend_name)
    job = execute(qc, backend=backend, shots=shots)
    result = job.result(); counts = result.get_counts()
    max_key = max(counts.items(), key=lambda kv: kv[1])[0]; c = int(max_key[::-1], 2)
    T = 2 ** t; r, factors = get_period_and_factors(c, T, a, N)
    return {'counts': counts, 'c': c, 'r': r, 'factors': factors, 'bitstring': max_key}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('--a', type=int, default=7); parser.add_argument('--N', type=int, default=15); parser.add_argument('--t', type=int, default=9); parser.add_argument('--shots', type=int, default=1000); parser.add_argument('--backend', type=str, default='aer_simulator'); args = parser.parse_args()
    res = build_and_run(a=args.a, N=args.N, t=args.t, shots=args.shots, backend_name=args.backend)
    print('Measured c:', res['c'], 'r:', res['r'], 'factors:', res['factors'])
