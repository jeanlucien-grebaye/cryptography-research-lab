# Cryptography Research Lab

Educational implementations and mathematical analysis of public-key cryptography, written to document what I learn while preparing for graduate studies in cryptography.

> **Warning: educational code only.** Nothing here is constant-time, audited or suitable for protecting real data. The textbook RSA implementation is deterministic, malleable and unpadded; it is not secure. For real applications, use a vetted library such as [`cryptography`](https://cryptography.io/). See [`docs/threat-model.md`](docs/threat-model.md).

## Current content

| Module | Content | Status |
| ------ | ------- | ------ |
| `crypto_lab.number_theory` | gcd, extended Euclid, modular inverse, modular exponentiation, Miller-Rabin primality test | Done, tested |
| `crypto_lab.rsa` | Textbook RSA key generation, integer encryption/decryption, and CRT decryption | Done, tested; educational only |

## Roadmap

- [x] RSA (key generation, textbook encryption, and a written analysis of why textbook RSA is insecure)
- [ ] Diffie-Hellman key exchange and the discrete logarithm problem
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
