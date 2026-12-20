from crypto_lab.rsa import decrypt, encrypt


def test_textbook_rsa_is_deterministic_for_the_same_message():
    public_key = (3233, 17)
    message = 42
    assert encrypt(message, public_key) == encrypt(message, public_key)


def test_textbook_rsa_is_malleable_under_ciphertext_multiplication():
    public_key = (3233, 17)
    private_key = (3233, 2753)
    left, right = 12, 23
    product_ciphertext = (
        encrypt(left, public_key) * encrypt(right, public_key)
    ) % public_key[0]
    assert decrypt(product_ciphertext, private_key) == (left * right) % public_key[0]


def _integer_cube_root(value: int) -> int:
    low, high = 0, value + 1
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**3 <= value:
            low = middle
        else:
            high = middle
    return low


def test_small_exponent_unpadded_message_is_recovered_by_cube_root():
    modulus, exponent = 101 * 113, 3
    message = 10
    ciphertext = encrypt(message, (modulus, exponent))
    recovered = _integer_cube_root(ciphertext)
    assert message**3 < modulus
    assert recovered**3 == ciphertext
    assert recovered == message
