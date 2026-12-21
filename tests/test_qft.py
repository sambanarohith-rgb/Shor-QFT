import numpy as np
from qiskit.quantum_info import Operator

from qft_circuit import qft_circuit, inverse_qft_circuit


def test_qft_is_unitary():
    for n in (1, 2, 3, 4):
        matrix = Operator(qft_circuit(n)).data
        assert np.allclose(matrix.conj().T @ matrix, np.eye(2 ** n))


def test_qft_followed_by_inverse_is_identity():
    for n in (1, 2, 3, 4):
        circuit = qft_circuit(n).compose(inverse_qft_circuit(n))
        assert np.allclose(Operator(circuit).data, np.eye(2 ** n))
