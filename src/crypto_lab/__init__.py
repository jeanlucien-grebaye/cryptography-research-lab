"""crypto_lab: educational number theory and cryptography.

This package is for learning and research documentation only.
It must not be used to protect real data.
"""

from .number_theory import (
    extended_gcd,
    gcd,
    generate_prime,
    is_probable_prime,
    mod_inverse,
    mod_pow,
)

__all__ = [
    "gcd",
    "extended_gcd",
    "mod_inverse",
    "mod_pow",
    "is_probable_prime",
    "generate_prime",
]
__version__ = "0.1.0"
