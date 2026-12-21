import math
import numpy as np
import pytest

from shor_qft import build_modular_mul_unitary
from postprocessing import (
    candidate_periods, factors_from_period, measurement_integer,
)


@pytest.mark.parametrize("a,N,n", [(7, 15, 4), (2, 15, 4), (3, 10, 4)])
def test_modular_multiplication_is_unitary_permutation(a, N, n):
    U = build_modular_mul_unitary(a, N, n)
    assert np.allclose(U.conj().T @ U, np.eye(2 ** n))
    for y in range(N):
        expected = (a * y) % N
        assert np.argmax(np.abs(U[:, y])) == expected
    for y in range(N, 2 ** n):
        assert np.argmax(np.abs(U[:, y])) == y


def test_non_coprime_base_rejected():
    with pytest.raises(ValueError):
        build_modular_mul_unitary(5, 15, 4)


def test_known_order_and_factors_for_15():
    assert candidate_periods(64, 256, 7, 15) == [4]
    assert factors_from_period(4, 7, 15) == (3, 5)


def test_invalid_period_does_not_factor():
    assert factors_from_period(3, 7, 15) is None
    assert factors_from_period(2, 7, 15) is None


def test_measurement_string_is_not_reversed():
    assert measurement_integer("010") == 2
    assert measurement_integer(" 010 ") == 2
