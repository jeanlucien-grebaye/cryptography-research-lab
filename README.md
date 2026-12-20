# Cryptography Research Lab

Educational implementations and mathematical analysis of public-key cryptography, written to document what I learn while preparing for graduate studies in cryptography.

> **Warning: educational code only.** Nothing here is constant-time, audited or suitable for protecting real data. Textbook RSA is deterministic, malleable and unpadded; Diffie-Hellman here is unauthenticated and its raw secret is not a derived key. These implementations are not secure. For real applications, use a vetted library such as [`cryptography`](https://cryptography.io/). See [`docs/threat-model.md`](docs/threat-model.md).

## Current content

| Module | Content | Status |
| ------ | ------- | ------ |
| `crypto_lab.number_theory` | gcd, extended Euclid, modular inverse, modular exponentiation, Miller-Rabin primality test | Done, tested |
| `crypto_lab.rsa` | Textbook RSA key generation, integer encryption/decryption, and CRT decryption | Done, tested; educational only |
| `crypto_lab.diffie_hellman` | Finite-field key exchange, RFC 3526 group 14, and public-key validation | Done, tested; unauthenticated |
| `crypto_lab.discrete_log` | Baby-step giant-step discrete-logarithm demonstration | Done, tested; resource-limited |

## Roadmap

- [x] RSA (key generation, textbook encryption, and a written analysis of why textbook RSA is insecure)
- [x] Diffie-Hellman key exchange and the discrete logarithm problem
- [ ] Elliptic-curve arithmetic over prime fields
- [ ] Benchmarks and complexity comparisons
- [ ] Study notes on NIST post-quantum standards

Items are ticked only when the code, tests and documentation are published.

## Installation

```bash
git clone https://github.com/jeanlucien-grebaye/cryptography-research-lab.git
cd cryptography-research-lab
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1   |   Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
```

## Usage

```python
from crypto_lab import mod_inverse, mod_pow, is_probable_prime

mod_inverse(3, 11)             # 4, because 3 * 4 = 12 = 1 (mod 11)
mod_pow(7, 560, 561)           # square-and-multiply in O(log exponent) steps
is_probable_prime(2**61 - 1)   # True (Mersenne prime)
```

## Tests and quality

```bash
pytest        # unit tests, cross-checked against Python's built-in pow() and math.gcd
ruff check .  # linting
```

Continuous integration runs both on Python 3.10 to 3.12 for every push.

## Design notes

- `is_probable_prime` is a **proof** of primality below about 3.3 x 10^24 (fixed prime bases) and a probabilistic test above that bound.
- Each function documents its complexity in its docstring.

## References

- A. Menezes, P. van Oorschot, S. Vanstone, *Handbook of Applied Cryptography*, CRC Press, 1996.
- J. Sorenson, J. Webster, "Strong pseudoprimes to twelve prime bases", *Mathematics of Computation*, 2017.

## License

MIT
