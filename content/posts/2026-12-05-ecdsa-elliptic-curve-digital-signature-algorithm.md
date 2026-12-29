---
title: "ECDSA: The Elliptic Curve Digital Signature Algorithm"
date: 2026-12-05 13:00:00 +0000
modified: 2026-12-29 13:40:00 +0000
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

In full, verification first checks that 1 ≤ r, s < n (rejecting out-of-range or zero values before inverting), then computes w = s⁻¹ mod n, u₁ = h·w mod n, u₂ = r·w mod n, the point X = u₁G + u₂Q, and accepts if X ≠ ∞ and X.x mod n = r. The algebra behind it: from s = k⁻¹(h + rd) we get k = s⁻¹(h + rd) = u₁ + u₂d, so u₁G + u₂Q = (u₁ + u₂d)G = kG, the same point the signer started from.

Two details the shorthand hides:

- **Hash truncation.** h is the leftmost ⌈log₂ n⌉ bits of the hash (when the digest is longer than the bit length of n), not the full digest reduced mod n. FIPS 186-5 specifies the truncation. Bitcoin hashes the serialized transaction with double SHA-256 and Ethereum uses Keccak-256, but the signature arithmetic is the same.
- **The inverse.** Signing needs one modular inversion (k⁻¹) per signature, which is why ECDSA signing is slower than EdDSA signing on comparable curves. Verification needs another inversion (s⁻¹) and two scalar multiplications, which the standard trick computes as one interleaved double-scalar multiplication.

### Why a reused nonce reveals the key

Two signatures with the same k give two equations in two unknowns:

    s₁ = k⁻¹(h₁ + r·d)     s₂ = k⁻¹(h₂ + r·d)
    k = (h₁ - h₂) / (s₁ - s₂) mod n
    d = (s₁·k - h₁) / r mod n

Nothing about the curve matters here; it is linear algebra on public values. The same r in both signatures is the tell, and the recovery is exact, not a search.

## The nonce is the danger

If the nonce k is reused across two messages, simple algebra recovers the private key; if it is merely biased across many signatures, lattice attacks do the same. This is not hypothetical:

- The PlayStation 3 signing key was extracted from a fixed ECDSA nonce.
- In 2013, weak Android randomness leaked Bitcoin wallet keys through biased nonces.
- Partial nonce leakage across many signatures is enough for lattice attacks.

The modern mitigation is RFC 6979 deterministic nonces, which derive k from the key and message hash, eliminating randomness failures. [Ed25519](/ed25519-high-speed-eddsa-signatures/) builds determinism into the scheme itself.

### How the lattice attacks work

Knowing the top few bits of k for a handful of signatures is a Hidden Number Problem. Each signature gives the relation sᵢ·kᵢ ≡ hᵢ + rᵢ·d (mod n) in which kᵢ = bᵢ·2^ℓ + aᵢ with bᵢ known and aᵢ bounded by B = 2^ℓ (small relative to n). The private key d itself is not small relative to n, so the lattice scales the d column by B/n; then (a₁, …, a_m, d·B/n, B) is a short vector in the lattice spanned by these relations, which LLL or BKZ will find. Nguyen and Shparlinski formalized the attack in 2003. Breitner and Heninger's 2019 "Biased Nonce Sense" recovered hundreds of Bitcoin private keys and dozens of Ethereum, Ripple, SSH and HTTPS keys from blockchains and Internet-wide scans where buggy implementations produced short or shared-prefix nonces; later work (such as Albrecht and Heninger, 2021) pushed lattice attacks down to a few leaked bits per nonce. The lesson is that the nonce must be not only unreused but unbiased, and that no deterministic derivation should be weakened to save randomness.

### RFC 6979 in one paragraph

RFC 6979 turns HMAC with the chosen hash (for example, HMAC-SHA-256) into a deterministic generator seeded with the private key and the message hash. It loops: compute a candidate k, accept it if it lies in [1, n - 1], otherwise update the HMAC state and try again. The result is indistinguishable from a random nonce to anyone without the key, and identical for the same key and message. libsecp256k1, used by Bitcoin Core, follows RFC 6979 and additionally mixes in auxiliary randomness when the caller provides it, so that a fault in the deterministic path cannot produce two related nonces.

## Sizes and malleability

A secp256k1 signature is 64 bytes (two 32-byte scalars), and the compressed public key is 33 bytes. The raw scheme is malleable: (r, s) and (r, n−s) are both valid signatures for the same message, which let third parties mutate Bitcoin transaction IDs until Bitcoin Core adopted the low-s rule, first proposed in BIP 62, as a relay policy in 2015 (SegWit later took signatures out of the transaction ID entirely). Ethereum's EIP-2 adopted the same low-s rule at Homestead in 2016.

On the wire the two scalars usually travel DER-encoded, which adds 6 to 8 bytes of ASN.1 structure and makes the signature 70 to 72 bytes; that is the "signature length" one sees in Bitcoin transactions and TLS. The recovery identifier (one or two bits) that Ethereum appends tells `ecrecover` which of the candidate curve points R was used, so a verifier directly reconstructs the single public key (and derives the sender address) from a signature without needing a separate account record.

### Curves

Two curves carry almost all ECDSA traffic. P-256 (secp256r1) is the NIST curve in TLS and most enterprise uses; secp256k1 is the Koblitz curve in Bitcoin and Ethereum, chosen for faster arithmetic (it has an efficiently computable endomorphism) and for parameters with no unexplained constants. Both have a 256-bit prime order and cofactor 1, so there is no small-subgroup handling to get wrong; the differences are implementation speed and trust in how the parameters were generated.

## The post-quantum clock

ECDSA's security rests on the elliptic-curve discrete logarithm problem, which Shor's algorithm solves on a sufficiently large quantum computer. NIST plans to deprecate ECDSA by 2030 and disallow it by 2035. Its replacements are the lattice and hash-based schemes: [ML-DSA](/ml-dsa-dilithium/), [FN-DSA (Falcon)](/falcon-fn-dsa/), and [SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/). For blockchains, the migration path runs through new address types and signature agility rather than in-place replacement.

## Further reading

- [FIPS 186-5](https://csrc.nist.gov/pubs/fips/186-5/final): the current standard, including the hash truncation rules
- [RFC 6979](https://www.rfc-editor.org/rfc/rfc6979): deterministic ECDSA nonces
- [Biased Nonce Sense: Lattice Attacks against Weak ECDSA Signatures in Cryptocurrencies](https://eprint.iacr.org/2019/023): how partial nonce leakage becomes key recovery

## Related

- [Generating ECDSA keys with OpenSSL](/generating-ecdsa-keys-using-openssl-in-linux/): the hands-on counterpart
- [Ed25519](/ed25519-high-speed-eddsa-signatures/): the deterministic, nonce-safe modern alternative
- [BLS signatures](/bls-signatures/): the aggregating pairing-based scheme
- [ML-DSA (Dilithium)](/ml-dsa-dilithium/): the post-quantum replacement
