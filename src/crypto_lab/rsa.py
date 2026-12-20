"""Textbook RSA primitives for educational use only.

This implementation has no padding and is not suitable for protecting data.
See docs/threat-model.md and docs/rsa-analysis.md.
"""

from __future__ import annotations

from .number_theory import gcd, generate_prime, mod_inverse, mod_pow


def generate_keypair(
    bits: int = 1024, e: int = 65537
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Generate textbook RSA public and private keys.

    Returns `((n, e), (n, d))`, where `n` has exactly `bits` bits.
    Complexity: expected O(bits) prime candidates, each checked by Miller-Rabin.
    """
    if bits < 16:
        raise ValueError("bits must be at least 16")
    if e < 3 or e % 2 == 0:
        raise ValueError("e must be an odd integer greater than 1")

    p_bits = bits // 2
    q_bits = bits - p_bits
    while True:
        p = generate_prime(p_bits)
        q = generate_prime(q_bits)
        if p == q:
            continue
        n = p * q
        if n.bit_length() != bits:
            continue
        phi = (p - 1) * (q - 1)
        if gcd(e, phi) != 1:
            continue
        d = mod_inverse(e, phi)
        return (n, e), (n, d)


def encrypt(m: int, public_key: tuple[int, int]) -> int:
    """Encrypt an integer in [0, n) with textbook RSA.

    Complexity: O(log e) modular multiplications.
    """
    n, e = public_key
    if not 0 <= m < n:
        raise ValueError("message must be in [0, n)")
    return mod_pow(m, e, n)


def decrypt(c: int, private_key: tuple[int, int]) -> int:
    """Decrypt an integer ciphertext in [0, n) with textbook RSA.

    Complexity: O(log d) modular multiplications.
    """
    n, d = private_key
    if not 0 <= c < n:
        raise ValueError("ciphertext must be in [0, n)")
    return mod_pow(c, d, n)


def decrypt_crt(
    c: int, private_key: tuple[int, int], p: int, q: int
) -> int:
    """Decrypt with the Chinese remainder theorem using supplied factors.

    Complexity: O(log d) modular multiplications across the two prime factors.
    """
    n, d = private_key
    if not 0 <= c < n:
        raise ValueError("ciphertext must be in [0, n)")
    if p <= 1 or q <= 1 or p == q or p * q != n:
        raise ValueError("p and q must be distinct factors of the private modulus")
    m_p = mod_pow(c, d % (p - 1), p)
    m_q = mod_pow(c, d % (q - 1), q)
    q_inverse = mod_inverse(q, p)
    return m_q + q * ((q_inverse * (m_p - m_q)) % p)
