import argparse, math, numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import UnitaryGate

def build_modular_mul_unitary(a, N, n_function_qubits):
    dim = 2 ** n_function_qubits
    U = np.eye(dim, dtype=complex)
    for y in range(N):
        ay = (a * y) % N
        U[ay, y] = 1.0
        U[y, y] = 0.0
    return U

def decompose_unitary_to_toffoli(U, basis_gates=['ccx','cx','u3'], optimization_level=3):
    n = int(math.log2(U.shape[0]))
    u_gate = UnitaryGate(U, label='U_mod')
    qc = QuantumCircuit(n)
    qc.append(u_gate, list(range(n)))
    transpiled = transpile(qc, basis_gates=basis_gates, optimization_level=optimization_level)
    return transpiled

def save_circuit_outputs(qc, out_prefix='results/decomposed_U'):
    qasm_path = out_prefix + '.qasm'
    with open(qasm_path, 'w') as f:
        f.write(qc.qasm())
    txt_path = out_prefix + '.txt'
    with open(txt_path, 'w') as f:
        f.write(qc.decompose().draw(output='text'))
    print('Saved QASM to', qasm_path); print('Saved text diagram to', txt_path)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('--a', type=int, default=7); parser.add_argument('--N', type=int, default=15); parser.add_argument('--n', type=int, default=None); parser.add_argument('--save', type=str, default='qasm'); args = parser.parse_args()
    n_function_qubits = args.n if args.n is not None else math.ceil(math.log2(args.N))
    U = build_modular_mul_unitary(args.a, args.N, n_function_qubits)
    qc = decompose_unitary_to_toffoli(U)
    print('Decomposed circuit depth:', qc.depth())
    if args.save == 'qasm':
        save_circuit_outputs(qc, out_prefix=f'results/decomposed_U_a{args.a}_N{args.N}')
