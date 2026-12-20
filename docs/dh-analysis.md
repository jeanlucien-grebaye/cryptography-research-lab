# Diffie-Hellman and the discrete logarithm

> **Educational code only.** This implementation is unauthenticated and omits
> key derivation; it is not suitable for protecting real data. See
> [the threat model](threat-model.md).

Diffie-Hellman publishes `g**a mod p` and `g**b mod p`; both parties compute
`g**(a*b) mod p`. Recovering a private exponent from a public value is a
discrete-logarithm problem. Baby-step giant-step takes O(sqrt(q)) time and
memory, so it breaks the tiny demonstration group quickly. For the subgroup
in a 2048-bit MODP prime group, that method would require around 2**1023
operations and stored entries, which is out of reach. This repository's BSGS
helper deliberately refuses orders above 2**24.

Run the demonstrations with
`pytest -q tests/test_diffie_hellman.py tests/test_discrete_log.py`.

## No peer authentication

The exchange does not prove who sent a public value. Mallory can replace
Alice's value with a value she chose for Alice and replace Bob's value with a
different value she chose for Bob. She then derives one secret with Alice and
another with Bob, while each honest party believes it is talking directly to
the other. The test `test_toy_group_exchange_is_unauthenticated_mitm_demo`
reproduces this with `p=23`, `g=2`.

## Validate public values

For the toy safe prime `p=23`, the value `p-1=22` has order 2. Accepting it as
a peer key makes the raw shared value depend only on whether the private
exponent is even or odd: `22**3 mod 23 = 22`, while `22**4 mod 23 = 1`.
Protocols that reveal information about that result can leak the exponent's
parity. `validate_public_key` rejects this value and checks that accepted
values lie in the subgroup of order `q`.

The raw shared integer is not an application key: it must be processed by a
key derivation function. Real protocols authenticate the exchange, validate
parameters and public values, and use vetted cryptographic libraries.

## References

- T. Kivinen and M. Kojo, [RFC 3526: More Modular Exponential (MODP) Diffie-Hellman groups for Internet Key Exchange (IKE)](https://www.rfc-editor.org/rfc/rfc3526), section 3.
- W. Diffie and M. E. Hellman, “New Directions in Cryptography,”
  *IEEE Transactions on Information Theory*, 22(6), 644–654 (1976).
- A. J. Menezes, P. C. van Oorschot, and S. A. Vanstone,
  *Handbook of Applied Cryptography*, CRC Press, 1996, chapters 3 and 12.
