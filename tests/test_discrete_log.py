import pytest

from crypto_lab.diffie_hellman import MODP_GROUP_14, make_toy_group
from crypto_lab.discrete_log import baby_step_giant_step
from crypto_lab.number_theory import mod_pow


def test_bsgs_recovers_private_exponent_in_toy_group():
    group = make_toy_group()
    private = 7
    public = mod_pow(group.g, private, group.p)
    assert baby_step_giant_step(group.g, public, group.p, group.q) == private


def test_bsgs_returns_none_when_no_solution_exists():
    group = make_toy_group()
    assert baby_step_giant_step(group.g, 5, group.p, group.q) is None


def test_bsgs_refuses_orders_above_demonstration_limit():
    with pytest.raises(ValueError, match="too large"):
        baby_step_giant_step(2, 4, 23, order=2**24 + 1)


def test_bsgs_refuses_the_group_14_order():
    group = MODP_GROUP_14
    with pytest.raises(ValueError, match="too large"):
        baby_step_giant_step(group.g, 4, group.p, group.q)


def test_bsgs_recovers_zero_exponent():
    group = make_toy_group()
    assert baby_step_giant_step(group.g, 1, group.p, group.q) == 0
