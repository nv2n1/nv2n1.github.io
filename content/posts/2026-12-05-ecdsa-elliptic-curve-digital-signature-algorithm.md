---
title: "ECDSA: The Elliptic Curve Digital Signature Algorithm"
date: 2026-12-05 13:00:00 +0000
modified: 2026-12-05 13:00:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /ecdsa-elliptic-curve-digital-signature-algorithm/
url: /ecdsa-elliptic-curve-digital-signature-algorithm/
---

ECDSA is the elliptic-curve variant of the Digital Signature Algorithm, standardized in FIPS 186-5 and SEC 1. It is the workhorse signature of Bitcoin and Ethereum (both use the secp256k1 curve), and of TLS certificates worldwide (mostly P-256). It is also the signature type with the most operational failure stories, and one of the classical algorithms on NIST's post-quantum deprecation schedule.

## How it works

The private key is a scalar d; the public key is the curve point Q = dG, where G is the curve's base point. To sign a message hash h:

1. Pick a secret, unpredictable nonce k
2. Compute r = (kG).x mod n (n is the curve order); reject r = 0
3. Compute s = k⁻¹(h + r·d) mod n; reject s = 0

The signature is the pair (r, s), 64 bytes for a 256-bit curve. Verification recomputes a point from Q, G, r, and s and checks its x-coordinate equals r.

## The nonce is the danger

If the nonce k is reused across two messages, simple algebra recovers the private key; if it is merely biased across many signatures, lattice attacks do the same. This is not hypothetical:

- The PlayStation 3 signing key was extracted from a fixed ECDSA nonce.
- In 2013, weak Android randomness leaked Bitcoin wallet keys through biased nonces.
- Partial nonce leakage across many signatures is enough for lattice attacks.

The modern mitigation is RFC 6979 deterministic nonces, which derive k from the key and message hash, eliminating randomness failures. [Ed25519](/ed25519-high-speed-eddsa-signatures/) builds determinism into the scheme itself.

## Sizes and malleability

A secp256k1 signature is 64 bytes (two 32-byte scalars), and the compressed public key is 33 bytes. The raw scheme is malleable: (r, s) and (r, n−s) are both valid signatures for the same message, which let third parties mutate Bitcoin transaction IDs until Bitcoin Core adopted the low-s rule, first proposed in BIP 62, as a relay policy in 2015 (SegWit later took signatures out of the transaction ID entirely).

## The post-quantum clock

ECDSA's security rests on the elliptic-curve discrete logarithm problem, which Shor's algorithm solves on a sufficiently large quantum computer. NIST plans to deprecate ECDSA by 2030 and disallow it by 2035. Its replacements are the lattice and hash-based schemes: [ML-DSA](/ml-dsa-dilithium/), [FN-DSA (Falcon)](/falcon-fn-dsa/), and [SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/). For blockchains, the migration path runs through new address types and signature agility rather than in-place replacement.

## Related

- [Generating ECDSA keys with OpenSSL](/generating-ecdsa-keys-using-openssl-in-linux/): the hands-on counterpart
- [Ed25519](/ed25519-high-speed-eddsa-signatures/): the deterministic, nonce-safe modern alternative
- [BLS signatures](/bls-signatures/): the aggregating pairing-based scheme
- [ML-DSA (Dilithium)](/ml-dsa-dilithium/): the post-quantum replacement
