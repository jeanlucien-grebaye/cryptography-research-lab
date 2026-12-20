"""Number-theoretic primitives used throughout the lab.

Educational code. It is not constant-time and must not be used to
protect real data (see docs/threat-model.md).
"""

from __future__ import annotations

import secrets

# Deterministic Miller-Rabin: testing these 13 prime bases is a proof of
# primality for every n < 3_317_044_064_679_887_385_961_981 (Sorenson & Webster).
_DETERMINISTIC_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
_DETERMINISTIC_LIMIT = 3_317_044_064_679_887_385_961_981


def gcd(a: int, b: int) -> int:
    """Greatest common divisor by the Euclidean algorithm.

    Complexity: O(log(min(|a|, |b|))) division steps.
    The result is always non-negative; gcd(0, 0) = 0.
    """
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Extended Euclidean algorithm.

    Returns (g, x, y) such that a*x + b*y = g = gcd(a, b).
    Complexity: O(log(min(|a|, |b|))) steps.
    """
    old_r, r = a, b
    old_x, x = 1, 0
    old_y, y = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y
    if old_r < 0:  # normalise so that g >= 0
        old_r, old_x, old_y = -old_r, -old_x, -old_y
    return old_r, old_x, old_y


def mod_inverse(a: int, m: int) -> int:
    """Multiplicative inverse of a modulo m, in the range [0, m).

    Raises ValueError if m < 2 or if gcd(a, m) != 1 (no inverse exists).
    """
    if m < 2:
        raise ValueError("modulus must be at least 2")
    g, x, _ = extended_gcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse modulo {m} (gcd = {g})")
    return x % m


def mod_pow(base: int, exponent: int, modulus: int) -> int:
    """Modular exponentiation by square-and-multiply.

    Complexity: O(log exponent) modular multiplications.
    Negative exponents use the modular inverse of the base.
    """
    if modulus < 1:
        raise ValueError("modulus must be positive")
    if modulus == 1:
        return 0
    if exponent < 0:
        base = mod_inverse(base, modulus)
        exponent = -exponent
    result = 1
    base %= modulus
    while exponent:
        if exponent & 1:
            result = (result * base) % modulus
        base = (base * base) % modulus
        exponent >>= 1
    return result


def _is_strong_probable_prime(n: int, a: int, d: int, s: int) -> bool:
    """One Miller-Rabin round: n - 1 = d * 2**s with d odd, witness a."""
    x = mod_pow(a, d, n)
    if x in (1, n - 1):
        return True
    for _ in range(s - 1):
        x = (x * x) % n
        if x == n - 1:
            return True
    return False


def is_probable_prime(n: int, rounds: int = 40) -> bool:
    """Miller-Rabin primality test.

    Deterministic (a proof) for n < 3.3e24. Above that bound it uses
    `rounds` random bases; a composite then passes with probability at
    most 4**(-rounds).
    """
    if n < 2:
        return False
    for p in _DETERMINISTIC_BASES:
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    if n < _DETERMINISTIC_LIMIT:
        bases = _DETERMINISTIC_BASES
    else:
        bases = tuple(2 + secrets.randbelow(n - 3) for _ in range(rounds))
    return all(_is_strong_probable_prime(n, a, d, s) for a in bases)


def generate_prime(bits: int) -> int:
    """Generate an odd probable prime with exactly `bits` bits.

    Complexity: expected O(bits) candidate tests, based on the density of primes.
    """
    if bits < 2:
        raise ValueError("bits must be at least 2")
    while True:
        candidate = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(candidate):
            return candidate
