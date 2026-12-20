# Textbook RSA: analysis and demonstrations

> **Educational code only.** These examples use tiny or deliberately unpadded
> RSA values to illustrate failures. Do not use this implementation to protect
> real data; see [the threat model](threat-model.md).

RSA encryption is `c = m**e mod n`. With textbook RSA, the same message and
public key always produce the same ciphertext, so an observer can recognize
repeated messages and compare ciphertexts against guesses. This determinism
prevents semantic security.

The following tiny-key example is reproducible with
`pytest -q tests/test_rsa_analysis.py`:

```python
from crypto_lab.rsa import encrypt

public_key = (3233, 17)
assert encrypt(42, public_key) == encrypt(42, public_key)
```

Textbook RSA is multiplicatively malleable: multiplying ciphertexts modulo
`n` yields a ciphertext of the product of the corresponding messages modulo
`n`. For example, with `n = 3233`, `e = 17` and `d = 2753`:

```python
from crypto_lab.rsa import decrypt, encrypt

public_key = (3233, 17)
private_key = (3233, 2753)
left, right = 12, 23
combined = encrypt(left, public_key) * encrypt(right, public_key) % 3233
assert decrypt(combined, private_key) == left * right % 3233
```

Small public exponents are also unsafe without padding. With `e = 3` and
`m**3 < n`, the modular reduction does not wrap: the ciphertext is exactly
`m**3`, and an integer cube root recovers `m`. Here `n = 101 * 113 = 11413`
and `m = 10`:

```python
from crypto_lab.rsa import encrypt

n, e, message = 101 * 113, 3, 10
ciphertext = encrypt(message, (n, e))
assert message**3 < n
assert ciphertext == message**3
```

The accompanying test uses integer binary search to compute the cube root and
asserts that it recovers the message. Real systems use RSA-OAEP to add
randomized, structured encoding and avoid textbook RSA's deterministic
encryption; use a vetted cryptographic library rather than implementing OAEP
here.
