"""Continued-fraction postprocessing for small-instance Shor period finding."""
from fractions import Fraction
from math import gcd


def continued_fraction(x, max_denominator=1024):
    f = Fraction(x).limit_denominator(max_denominator)
    return f.numerator, f.denominator


def measurement_integer(bitstring):
    """Qiskit prints c[n-1]...c[0]; no reversal is needed."""
    return int(bitstring.replace(" ", ""), 2)


def candidate_periods(c, T, a, N):
    """Infer and validate a small multiple of a CF denominator."""
    if T <= 0 or N < 2:
        raise ValueError("T must be positive and N must be at least 2")
    if c == 0:
        return []
    numerator, denominator = continued_fraction(c / T, max_denominator=N)
    if numerator == 0:
        return []
    for multiplier in range(1, N // denominator + 1):
        r = denominator * multiplier
        if pow(a, r, N) == 1:
            return [r]
    return []


def factors_from_period(r, a, N):
    if r is None or r <= 0 or r % 2 or pow(a, r, N) != 1:
        return None
    x = pow(a, r // 2, N)
    if x == N - 1:
        return None
    p, q = gcd(x - 1, N), gcd(x + 1, N)
    if p in (1, N) or q in (1, N):
        return None
    return tuple(sorted((p, q)))


def estimate_periods(counts, T, a, N):
    """Try all measured outcomes in descending frequency order."""
    records = []
    for bits, count in sorted(counts.items(), key=lambda item: item[1], reverse=True):
        c = measurement_integer(bits)
        periods = candidate_periods(c, T, a, N)
        for r in periods:
            records.append({"bitstring": bits, "c": c, "count": count,
                            "period": r, "factors": factors_from_period(r, a, N)})
    return records


def get_period_from_fraction(c, T, N):
    return continued_fraction(c / T, max_denominator=N)[1]


def get_period_and_factors(c, T, a, N):
    periods = candidate_periods(c, T, a, N)
    if not periods:
        return None, None
    r = periods[0]
    return r, factors_from_period(r, a, N)
