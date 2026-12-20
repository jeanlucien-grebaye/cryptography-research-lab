"""crypto_lab: educational number theory and cryptography.

This package is for learning and research documentation only.
It must not be used to protect real data.
"""

from .diffie_hellman import (
    MODP_GROUP_14,
    DHGroup,
    compute_public_key,
    compute_shared_secret,
    generate_private_key,
    make_toy_group,
    validate_public_key,
)
from .discrete_log import baby_step_giant_step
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
    "DHGroup",
    "MODP_GROUP_14",
    "generate_private_key",
    "compute_public_key",
    "validate_public_key",
    "compute_shared_secret",
    "make_toy_group",
    "baby_step_giant_step",
]
__version__ = "0.1.0"
