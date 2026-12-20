# Threat model and limitations

## Purpose

This repository exists for learning and for documenting mathematical ideas. It is **not** a security product.

## Out of scope

- Protection against side-channel attacks (timing, cache, power). Python integers are not constant-time.
- Secure random number generation for key material beyond the use of `secrets` in the primality test.
- Padding schemes, authenticated encryption, protocol design and key management.

## Consequences

- Do not encrypt, sign or authenticate real data with this code.
- Textbook constructions implemented here (for example plain RSA, once added) are deliberately simple and have known weaknesses. These weaknesses will be documented next to the code.

## Recommended alternatives for real use

Use maintained, audited libraries such as `cryptography` (Python), libsodium or OpenSSL.
