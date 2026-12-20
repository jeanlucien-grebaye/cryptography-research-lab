import hashlib

import pytest

from crypto_lab.diffie_hellman import (
    MODP_GROUP_14,
    compute_public_key,
    compute_shared_secret,
    generate_private_key,
    make_toy_group,
    validate_public_key,
)
from crypto_lab.number_theory import is_probable_prime, mod_pow


def test_modp_group_14_parameters():
    group = MODP_GROUP_14
    assert group.p.bit_length() == 2048
    assert hashlib.sha256(group.p.to_bytes(256, "big")).hexdigest() == (
        "d66436f79bbd6b2e38c0ffbd079be904"
        "d2641415e2e67140e09448be9a60890e"
    )
    assert group.q == (group.p - 1) // 2
    assert is_probable_prime(group.p)
    assert is_probable_prime(group.q)
    assert mod_pow(group.g, group.q, group.p) == 1
    assert group.g != 1


def test_alice_and_bob_derive_same_secret_with_toy_group():
    group = make_toy_group()
    alice_private = generate_private_key(group)
    bob_private = generate_private_key(group)
    alice_public = compute_public_key(group, alice_private)
    bob_public = compute_public_key(group, bob_private)

    assert 2 <= alice_private <= group.q - 1
    assert 2 <= bob_private <= group.q - 1
    assert compute_shared_secret(group, alice_private, bob_public) == (
        compute_shared_secret(group, bob_private, alice_public)
    )


def test_alice_and_bob_derive_same_secret_with_group_14():
    group = MODP_GROUP_14
    alice_private = generate_private_key(group)
    bob_private = generate_private_key(group)
    alice_public = compute_public_key(group, alice_private)
    bob_public = compute_public_key(group, bob_private)

    assert compute_shared_secret(group, alice_private, bob_public) == (
        compute_shared_secret(group, bob_private, alice_public)
    )


def test_public_key_validation_rejects_out_of_range_values():
    group = make_toy_group()
    for invalid_public in (0, 1, group.p - 1, group.p):
        with pytest.raises(ValueError):
            validate_public_key(group, invalid_public)


def test_public_key_validation_rejects_order_two_and_wrong_subgroup():
    group = make_toy_group()
    order_two = group.p - 1
    assert mod_pow(order_two, 2, group.p) == 1
    with pytest.raises(ValueError):
        validate_public_key(group, order_two)

    non_subgroup_value = 5
    assert mod_pow(non_subgroup_value, group.q, group.p) != 1
    with pytest.raises(ValueError, match="subgroup"):
        validate_public_key(group, non_subgroup_value)


def test_shared_secret_validation_rejects_invalid_peer_first():
    group = make_toy_group()
    with pytest.raises(ValueError, match="public key"):
        compute_shared_secret(group, 1, group.p - 1)


def test_toy_group_exchange_is_unauthenticated_mitm_demo():
    group = make_toy_group()
    alice_private, bob_private = 3, 7
    mallory_for_alice, mallory_for_bob = 5, 4
    alice_public = compute_public_key(group, alice_private)
    bob_public = compute_public_key(group, bob_private)
    alice_receives = compute_public_key(group, mallory_for_alice)
    bob_receives = compute_public_key(group, mallory_for_bob)

    alice_secret = compute_shared_secret(group, alice_private, alice_receives)
    bob_secret = compute_shared_secret(group, bob_private, bob_receives)
    mallory_alice_secret = compute_shared_secret(
        group, mallory_for_alice, alice_public
    )
    mallory_bob_secret = compute_shared_secret(group, mallory_for_bob, bob_public)

    assert alice_secret == mallory_alice_secret
    assert bob_secret == mallory_bob_secret
    assert alice_secret != bob_secret


def test_toy_group_small_subgroup_input_exposes_private_parity():
    group = make_toy_group()
    order_two = group.p - 1
    assert mod_pow(order_two, 3, group.p) == order_two
    assert mod_pow(order_two, 4, group.p) == 1
    with pytest.raises(ValueError):
        compute_shared_secret(group, 3, order_two)
