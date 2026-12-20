"""Discrete-logarithm demonstrations."""

from __future__ import annotations

from math import isqrt

from .number_theory import mod_inverse, mod_pow

_MAX_BSGS_ORDER = 1 << 24


def baby_step_giant_step(
    g: int, h: int, p: int, order: int | None = None
) -> int | None:
    """Find x in [0, order) such that g**x = h (mod p), if one exists.

    Complexity: O(sqrt(order)) time and memory. This educational
    implementation refuses orders above 2**24 to keep resource use bounded.
    """
    if p < 2:
        raise ValueError("modulus p must be at least 2")
    if order is None:
        order = p - 1
    if order < 1:
        raise ValueError("order must be positive")
    if order > _MAX_BSGS_ORDER:
        raise ValueError("order is too large for this BSGS demonstration")

    target = h % p
    width = isqrt(order - 1) + 1
    baby_steps: dict[int, int] = {}
    value = 1
    for exponent in range(width):
        baby_steps.setdefault(value, exponent)
        value = (value * g) % p

    giant_step = mod_pow(mod_inverse(g, p), width, p)
    value = target
    for giant_exponent in range(width + 1):
        baby_exponent = baby_steps.get(value)
        if baby_exponent is not None:
            exponent = giant_exponent * width + baby_exponent
            if exponent < order:
                return exponent
        value = (value * giant_step) % p
    return None
