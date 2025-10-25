from fractions import Fraction
from math import gcd

def continued_fraction(x, max_denominator=1024):
    frac = Fraction(x).limit_denominator(max_denominator)
    return frac.numerator, frac.denominator

def get_period_from_fraction(c, T, N):
    num, den = continued_fraction(c / T, max_denominator=N)
    return den

def get_period_and_factors(c, T, a, N):
    r_candidate = get_period_from_fraction(c, T, N)
    if r_candidate is None:
        return None, None
    r = r_candidate
    if r % 2 == 1:
        return None, None
    A = pow(a, r//2, N)
    if A == N - 1:
        return None, None
    p = gcd(A-1, N)
    q = gcd(A+1, N)
    if p in (1, N) or q in (1, N):
        return None, None
    return r, (p, q)
