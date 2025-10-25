from qiskit import QuantumCircuit
import numpy as np

def qft_circuit(n, do_swaps=True):
    qc = QuantumCircuit(n, name=f'qft_{n}')
    for j in range(n):
        qc.h(j)
        for k in range(2, n-j+1):
            angle = np.pi / (2 ** (k-1))
            qc.cp(angle, j+k-1, j)
    if do_swaps:
        for i in range(n//2):
            qc.swap(i, n-1-i)
    return qc

def inverse_qft_circuit(n, do_swaps=True):
    return qft_circuit(n, do_swaps=do_swaps).inverse()
