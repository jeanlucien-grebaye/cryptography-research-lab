import random

import pytest

from crypto_lab.number_theory import mod_inverse
from crypto_lab.rsa import decrypt, decrypt_crt, encrypt, generate_keypair


@pytest.fixture(scope="module")
def keypair():
    return generate_keypair(256)


def test_keypair_has_expected_modulus_bit_length_and_inverse(keypair):
    public_key, private_key = keypair
    n, e = public_key
    private_n, d = private_key
    assert n.bit_length() == 256
    assert private_n == n
    assert e == 65537
    assert d > 0
    assert pow(2, e * d, n) == 2


def test_random_messages_round_trip(keypair):
    public_key, private_key = keypair
    n, _ = public_key
    rng = random.Random(5)
    for _ in range(10):
        message = rng.randrange(n)
        assert decrypt(encrypt(message, public_key), private_key) == message


@pytest.mark.parametrize("message", [0, 1])
def test_edge_messages_round_trip(keypair, message):
    public_key, private_key = keypair
    assert decrypt(encrypt(message, public_key), private_key) == message


def test_largest_valid_message_round_trip(keypair):
    public_key, private_key = keypair
    n, _ = public_key
    message = n - 1
    assert decrypt(encrypt(message, public_key), private_key) == message


def test_encrypt_rejects_messages_outside_modulus(keypair):
    public_key, _ = keypair
    n, _ = public_key
    for invalid_message in (-1, n):
        with pytest.raises(ValueError):
            encrypt(invalid_message, public_key)


def test_decrypt_rejects_ciphertexts_outside_modulus(keypair):
    _, private_key = keypair
    n, _ = private_key
    with pytest.raises(ValueError):
        decrypt(n, private_key)
    with pytest.raises(ValueError):
        decrypt(-1, private_key)


def test_wrong_key_does_not_recover_message(keypair):
    public_key, _ = keypair
    _, wrong_private = generate_keypair(256)
    message = 42
    assert decrypt(encrypt(message, public_key), wrong_private) != message


def test_crt_decryption_matches_plain_decryption():
    p, q, e = 61, 53, 17
    n = p * q
    private_key = (n, mod_inverse(e, (p - 1) * (q - 1)))
    public_key = (n, e)
    message = 1234
    ciphertext = encrypt(message, public_key)
    assert decrypt_crt(ciphertext, private_key, p, q) == decrypt(
        ciphertext, private_key
    )
