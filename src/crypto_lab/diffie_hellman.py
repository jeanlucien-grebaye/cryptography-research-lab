"""Educational finite-field Diffie-Hellman key exchange.

This code does not authenticate peers, derive keys, or provide constant-time
operations. It is not suitable for protecting real data.
"""

from __future__ import annotations

import secrets
from dataclasses import dataclass

from .number_theory import mod_pow


@dataclass(frozen=True)
class DHGroup:
    """Finite-field subgroup parameters with safe prime p and order q."""

    p: int
    g: int
    q: int


_MODP_GROUP_14_PRIME = int(
    "".join(
        """
        FFFFFFFF FFFFFFFF C90FDAA2 2168C234 C4C6628B 80DC1CD1
        29024E08 8A67CC74 020BBEA6 3B139B22 514A0879 8E3404DD
        EF9519B3 CD3A431B 302B0A6D F25F1437 4FE1356D 6D51C245
        E485B576 625E7EC6 F44C42E9 A637ED6B 0BFF5CB6 F406B7ED
        EE386BFB 5A899FA5 AE9F2411 7C4B1FE6 49286651 ECE45B3D
        C2007CB8 A163BF05 98DA4836 1C55D39A 69163FA8 FD24CF5F
        83655D23 DCA3AD96 1C62F356 208552BB 9ED52907 7096966D
        670C354E 4ABC9804 F1746C08 CA18217C 32905E46 2E36CE3B
        E39E772C 180E8603 9B2783A2 EC07A28F B5C55DF0 6F4C52C9
        DE2BCBF6 95581718 3995497C EA956AE5 15D22618 98FA0510
        15728E5A 8AACAA68 FFFFFFFF FFFFFFFF
        """.split()
    ),
    16,
)

# RFC 3526, section 3: 2048-bit MODP group 14, generator 2.
MODP_GROUP_14 = DHGroup(
    p=_MODP_GROUP_14_PRIME,
    g=2,
    q=(_MODP_GROUP_14_PRIME - 1) // 2,
)


def generate_private_key(group: DHGroup) -> int:
    """Return a uniformly selected private exponent in [2, q - 1].

    Complexity: O(1) random sampling operations.
    """
    if group.q < 3:
        raise ValueError("group order q must be at least 3")
    return secrets.randbelow(group.q - 2) + 2


def _validate_private_key(group: DHGroup, private: int) -> None:
    if not 2 <= private <= group.q - 1:
        raise ValueError("private key must be in [2, q - 1]")


def compute_public_key(group: DHGroup, private: int) -> int:
    """Compute g**private mod p.

    Complexity: O(log private) modular multiplications.
    """
    _validate_private_key(group, private)
    return mod_pow(group.g, private, group.p)


def validate_public_key(group: DHGroup, y: int) -> None:
    """Raise ValueError unless y is in the subgroup of order q.

    Complexity: O(log q) modular multiplications.
    """
    if not 2 <= y <= group.p - 2:
        raise ValueError("public key must be in [2, p - 2]")
    if mod_pow(y, group.q, group.p) != 1:
        raise ValueError("public key must belong to the subgroup of order q")


def compute_shared_secret(
    group: DHGroup, own_private: int, peer_public: int
) -> int:
    """Validate a peer key and compute the raw shared secret.

    Complexity: O(log own_private) modular multiplications.
    """
    validate_public_key(group, peer_public)
    _validate_private_key(group, own_private)
    return mod_pow(peer_public, own_private, group.p)


def make_toy_group() -> DHGroup:
    """Return the documented safe-prime demonstration group (p=23, q=11).

    Complexity: O(1).
    """
    return DHGroup(p=23, g=2, q=11)
