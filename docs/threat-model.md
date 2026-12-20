# Threat model and limitations

## Purpose

This repository exists for learning and for documenting mathematical ideas. It is **not** a security product.

## Out of scope

- Protection against side-channel attacks (timing, cache, power). Python integers are not constant-time.
- Production assurance for key generation, despite use of Python's `secrets` module.
- Padding schemes, key derivation, authenticated exchanges, protocol design and key management.

## Consequences

- Do not encrypt, sign or authenticate real data with this code.
- Textbook constructions implemented here (including plain RSA and unauthenticated Diffie-Hellman) are deliberately simple and have known weaknesses. These weaknesses are documented next to the code.

## Recommended alternatives for real use

Use maintained, audited libraries such as `cryptography` (Python), libsodium or OpenSSL.
