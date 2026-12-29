---
title: "Ed25519: Fast, Deterministic EdDSA Signatures"
date: 2026-12-05 14:00:00 +0000
modified: 2026-12-29 13:40:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /ed25519-high-speed-eddsa-signatures/
url: /ed25519-high-speed-eddsa-signatures/
---

Ed25519 is the EdDSA signature scheme over the Curve25519 elliptic curve, specified in RFC 8032. It signs deterministically, verifies quickly, and has fixed 32-byte public keys and 64-byte signatures. Solana, OpenSSH, TLS 1.3, and a long list of modern protocols rely on it as a signature scheme.

## How it works

Ed25519 signs from a 32-byte seed. The seed is hashed once to derive both the signing scalar and a "prefix" used for nonce generation. The signature is computed as:

1. r = SHA-512(prefix, message), interpreted as a scalar
2. R = rB, a point on the curve
3. S = r + SHA-512(R, A, M) · a (mod L), the scalar challenge-response step

The signature is (R, S), 64 bytes. Verification checks the curve equation [S]B = R + [SHA-512(R, A, M)]A.

### The parameters

Curve25519 in twisted Edwards form is -x² + y² = 1 + d·x²·y² over the field of p = 2^255 - 19 elements, with d = -121665/121666. The base point B has prime order

    L = 2^252 + 27742317777372353535851937790883648493

and the curve has cofactor 8 (its quadratic twist has cofactor 4). Both constants are deliberately small and simple, which is the nothing-up-my-sleeve part of the design. Operationally, p = 2^255 - 19 makes reduction a multiply-by-19 and fits five 51-bit limbs (or ten 25.5-bit limbs) with room for carries, and L being about 2^252 means a 512-bit SHA-512 output is reduced mod L with negligible bias, so the nonce r and the challenge are effectively uniform.

### Key derivation and clamping

The 64-byte SHA-512(seed) output is split in half. The first 32 bytes become the secret scalar a after clamping: clear the lowest 3 bits, clear the top bit and set the second-top bit. The result is a multiple of 8 between 2^254 and 2^255, which does two things. Being a multiple of the cofactor means [a]P lies in the prime-order subgroup for any point P the signer might be tricked into multiplying, which closes off small-subgroup attacks on the secret key. Being of a fixed bit length means the scalar multiplication always runs the same number of iterations regardless of the seed, so timing leaks neither the Hamming weight nor the leading zeros of the key. The second 32 bytes are the prefix; the public key is A = [a]B.

### Verification, the cofactor equation, and strictness

RFC 8032 specifies the cofactored verification equation

    [8][S]B = [8]R + [8][k]A

and explicitly notes (Section 5.1.7) that it is sufficient, though not required, to instead check [S]B = R + [k]A. Section 8.8 explains that the cofactor multiplication is not needed for security; it exists so that implementations that check subgroup membership and those that do not agree on the exact set of valid signatures (avoiding fingerprinting). The cofactored check deliberately discards any small-subgroup component of R, and an outsider cannot exploit that to alter someone else's signature, because changing R changes the challenge k and the attacker cannot recompute S. Even under the non-cofactored equation, a dishonest signer can still produce arbitrarily many distinct valid signatures for the same message simply by picking a random nonce r instead of the deterministic hash. What strict verification (using the non-cofactored check and rejecting small-order A) actually prevents are consensus splits between cofactored and non-cofactored verifiers when a torsion point is added to R, and arbitrary forgeries under a malicious small-order public key A (where [8][k]A = 0). RFC 8032 separately requires rejecting S ≥ L and non-canonical encodings of R and A, which closes the only malleability available to outsiders: adding a multiple of L to S.

### Variants

RFC 8032 defines two more modes. Ed25519ctx binds a context string of up to 255 bytes into both hashes, so one key can be used in different protocols without signatures being interchangeable. Ed25519ph signs SHA-512(M) instead of M, which exists for hardware tokens that must not stream a large message through the signing circuit; it should not be used when streaming M is feasible, because pre-hashing loses collision resilience (RFC 8032 Section 8.5 warns that prehashing makes the scheme more vulnerable to hash weaknesses: a SHA-512 collision on M transfers a signature, whereas pure Ed25519 hashes R ‖ A ‖ M). The same document specifies Ed448 over the Goldilocks curve with SHAKE256 for a higher security level.

## Deterministic by design

The nonce r comes from hashing the prefix and the message, not from a random number generator. That removes the entire class of catastrophic nonce-reuse failures that plague [ECDSA](/ecdsa-elliptic-curve-digital-signature-algorithm/): no RNG, no bias, no repeated nonces. Two signatures of the same message are identical, which is also convenient for reproducible builds and tests.

Determinism has one cost worth knowing: because r is identical across two signing runs on the same message, a fault attacker who perturbs the second hash k = SHA-512(R, A, M) (or M or A after R has been computed) gets two equations S = r + k·a and S′ = r + k′·a with the same r and different challenges, recovering the secret scalar directly via a = (S - S′)·(k - k′)⁻¹ mod L. A signer that faces fault attacks should verify its own signature before releasing it, which is cheap and catches the standard fault patterns.

## Sizes and speed

- Signature: 64 bytes (R and S, 32 bytes each)
- Public key: 32 bytes
- Verification: fast, with batch verification support that speeds up checking many signatures
- The Edwards form of Curve25519 has complete addition formulas, which avoid the exceptional cases that made older curves branchy and timing-sensitive

Signing is one scalar multiplication and verification is a double scalar multiplication, so verification costs about twice signing; on a 2020s desktop core that is tens of microseconds to sign and roughly double that to verify. The complete, unified addition formulas on the Edwards curve mean the point arithmetic never has to branch on whether two points are equal, inverses, or the identity, which is what makes a constant-time implementation small enough to audit. Batch verification exploits the same linearity as BLS aggregation: for n signatures, pick random scalars cᵢ and check one combined equation, which trades a little randomness for several times the throughput.

## Where it is used

Solana signs every transaction with Ed25519. OpenSSH has generated Ed25519 keys by default since version 9.5 (2023). TLS 1.3, newer certificate transparency logs, and package managers adopted it for the same reasons: small, fast, and hard to misuse.

The same curve also serves as the Montgomery curve for X25519 key exchange (used by TLS 1.3 and WireGuard), which is why "Curve25519" appears in both contexts. The Montgomery shape gives the fast, constant-time x-only ladder that key exchange wants, and the Edwards shape gives the complete formulas that signatures want; they are the same group written in two coordinate systems.

## The post-quantum clock

Ed25519's security rests on the elliptic-curve discrete logarithm problem, so Shor's algorithm breaks it just as it breaks [ECDSA](/ecdsa-elliptic-curve-digital-signature-algorithm/). Chains built on Ed25519 need the same post-quantum migration as Bitcoin and Ethereum: new address types and signature agility, swapping in [ML-DSA](/ml-dsa-dilithium/), [FN-DSA (Falcon)](/falcon-fn-dsa/), or hash-based schemes as the chains adopt them.

## Further reading

- [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032): Ed25519, Ed25519ctx, Ed25519ph and Ed448, including the clamping and verification rules
- [The Ed25519 homepage](https://ed25519.cr.yp.to/): Bernstein's design notes on the curve, the twist and the rationale for every constant

## Related

- [ECDSA](/ecdsa-elliptic-curve-digital-signature-algorithm/): the scheme Ed25519 was designed to replace
- [BLS signatures](/bls-signatures/): the aggregating pairing-based scheme
- [ML-DSA (Dilithium)](/ml-dsa-dilithium/): the post-quantum replacement standard
- [Post-Quantum Solutions for Blockchains and Cryptocurrencies](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/)
