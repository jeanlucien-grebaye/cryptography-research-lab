import math
import random

import pytest

from crypto_lab import (
    extended_gcd,
    gcd,
    generate_prime,
    is_probable_prime,
    mod_inverse,
    mod_pow,
)


def _naive_is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % k for k in range(2, math.isqrt(n) + 1))


# ---- gcd / extended gcd -------------------------------------------------

def test_gcd_matches_standard_library():
    rng = random.Random(1)
    for _ in range(500):
        a, b = rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)
        assert gcd(a, b) == math.gcd(a, b)


def test_gcd_edge_cases():
    assert gcd(0, 0) == 0
    assert gcd(0, 7) == 7
    assert gcd(-12, 18) == 6


def test_extended_gcd_bezout_identity():
    rng = random.Random(2)
    for _ in range(500):
        a, b = rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)
        g, x, y = extended_gcd(a, b)
        assert g == math.gcd(a, b)
        assert a * x + b * y == g


# ---- modular inverse ----------------------------------------------------

def test_mod_inverse_matches_builtin_pow():
    rng = random.Random(3)
    for _ in range(300):
        m = rng.randint(2, 10**9)
        a = rng.randint(1, m - 1)
        if math.gcd(a, m) == 1:
            assert mod_inverse(a, m) == pow(a, -1, m)


def test_mod_inverse_raises_when_not_invertible():
    with pytest.raises(ValueError):
        mod_inverse(6, 9)
    with pytest.raises(ValueError):
        mod_inverse(3, 1)


# ---- modular exponentiation --------------------------------------------

def test_mod_pow_matches_builtin_pow():
    rng = random.Random(4)
    for _ in range(300):
        b = rng.randint(0, 10**12)
        e = rng.randint(0, 10**12)
        m = rng.randint(1, 10**12)
        assert mod_pow(b, e, m) == pow(b, e, m)


def test_mod_pow_negative_exponent():
    assert mod_pow(3, -1, 11) == pow(3, -1, 11)


def test_mod_pow_rejects_bad_modulus():
    with pytest.raises(ValueError):
        mod_pow(2, 3, 0)


# ---- Miller-Rabin -------------------------------------------------------

def test_primality_matches_naive_for_small_numbers():
    for n in range(-5, 5000):
        assert is_probable_prime(n) == _naive_is_prime(n)


@pytest.mark.parametrize("n", [561, 1105, 1729, 2465, 41041, 825265])
def test_carmichael_numbers_are_rejected(n):
    assert not is_probable_prime(n)


def test_strong_pseudoprime_to_small_bases_is_rejected():
    # 3215031751 is a strong pseudoprime to bases 2, 3, 5 and 7.
    assert not is_probable_prime(3215031751)


def test_large_known_primes_and_composites():
    assert is_probable_prime(2**61 - 1)  # Mersenne prime
    assert is_probable_prime(2**89 - 1)  # Mersenne prime
    assert not is_probable_prime(2**67 - 1)  # composite: 193707721 * 761838257287
    assert not is_probable_prime((2**61 - 1) * (2**89 - 1))


def test_generate_prime_has_requested_bit_length_and_is_probable_prime():
    prime = generate_prime(128)
    assert prime.bit_length() == 128
    assert prime & 1
    assert is_probable_prime(prime)


def test_generate_prime_rejects_too_few_bits():
    with pytest.raises(ValueError):
        generate_prime(1)
