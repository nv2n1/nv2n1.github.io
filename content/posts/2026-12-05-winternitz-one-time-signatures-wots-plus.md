---
title: "WOTS+ (Winternitz One-Time Signatures)"
date: 2026-12-05 11:00:00 +0000
modified: 2026-12-29 13:40:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /winternitz-one-time-signatures-wots-plus/
url: /winternitz-one-time-signatures-wots-plus/
---

WOTS+ (Winternitz One-Time Signature Plus) is the hash-based one-time signature scheme inside [XMSS](/xmss-stateful-hash-based-signatures/) and [SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/), and the scheme some blockchains use directly: Solana's quantum-resistant vault program signs with it, and IOTA has used Winternitz signatures since its 2016 genesis.

## How it works

WOTS+ signs by publishing intermediate values from hash chains. From a secret seed, the signer computes chains of iterated hash function calls; the public key is the end of each chain; a signature reveals the chain values at positions determined by the message digits. Verification walks each published value forward the remaining steps and checks it lands on the public chain end.

### The chains in detail

Take a hash with n-byte outputs (n = 32 in XMSS, 16 to 32 in SLH-DSA) and the Winternitz parameter w (16 in every standardized parameter set). The message digest is the n-byte string to sign, processed as follows:

1. Convert the digest to base w: ℓ₁ = ⌈8n / log₂ w⌉ digits b₁, …, b_{ℓ₁}. For n = 32, w = 16 that is 64 digits of 4 bits each.
2. Compute the checksum c = Σ (w - 1 - bᵢ) over the ℓ₁ message digits and encode it in base w as ℓ₂ more digits. ℓ₂ = 3 for every standardized parameter set, since the largest possible checksum, ℓ₁·(w - 1), is below w³. Set ℓ = ℓ₁ + ℓ₂; for n = 32 that is 67.
3. The private key is ℓ random n-byte strings x₁, …, x_ℓ, derived from a seed with a PRF. The public key is pkᵢ = F^{w-1}(xᵢ), the result of pushing xᵢ through the chain function F exactly w - 1 = 15 times.
4. To sign, reveal σᵢ = F^{bᵢ}(xᵢ) for each of the ℓ digits, checksum digits included. The signature is the ℓ n-byte values, 67·32 = 2,144 bytes at n = 32.
5. To verify, push each σᵢ through the remaining w - 1 - bᵢ steps and compare with pkᵢ.

Signing and verifying each cost at most 15 hash calls per chain, about 1,000 per signature at n = 32, and about half that on average because the digits are spread uniformly.

### The chain function and the "+"

In WOTS+ the chain function is not a bare hash. Each step hashes the current value together with a position-dependent tweak: in XMSS (RFC 8391) the tweak uses PK.seed and a 32-byte address naming the layer, tree, key pair, chain and step (fed through PRF to derive per-step keys and bitmasks); in SLH-DSA it is a similar address plus PK.seed. The tweak makes every link of every chain a different function. This is the "+" over the original WOTS, and it is not cosmetic: with the tweak, the security proof needs only second-preimage resistance of the hash (in a multi-target, multi-function form), whereas the untweaked scheme needed collision resistance. That matters post-quantum, because quantum attacks cut collision resistance to the cube root of the output size but second-preimage resistance only to the square root.

### Why the checksum makes it sound

Hash chains only walk forward, so an attacker who sees a signature for digits b can hash their way to any message whose digits b′ satisfy b′ᵢ ≥ bᵢ for every chain. The checksum blocks that. Raising any message digit lowers the checksum as a number, and a smaller number cannot have every base-w digit larger than before, so at least one checksum digit must shrink. Producing a smaller value on a chain means walking backward, which means inverting the hash. The checksum is therefore not an integrity check in the usual sense; it is what turns 67 forward-only chains into a one-time signature.

The **Winternitz parameter w** controls the trade-off:

- Larger w means fewer, longer chains: smaller signatures, more hashing per signature
- Smaller w means more, shorter chains: bigger signatures, faster signing

The standardized sets pick w = 16. Going to w = 256 would shrink the 67 chains to 34 but make each chain 255 steps long, so a signature would be about half the size at roughly nine times the hashing.

## The one-time constraint

The name says it: a WOTS+ key pair must sign **one** message. Each signature publishes chain values that sit "partway up" the chains; an attacker collecting two signatures over different messages can combine the intermediate values and from them forge signatures for messages the owner never signed.

Concretely, after seeing signatures for digit vectors b and b′, the attacker holds position bᵢ of chain i from the first signature and position b′ᵢ from the second, and can hash forward from either. Every message whose digits are all at least min(bᵢ, b′ᵢ), checksum digits included, is now signable. With 64 free message digits and a checksum that only has to land on the right side of the minimum, such a message is easy to construct. The security of a WOTS+ key therefore drops from about 2^{8n} hash evaluations against one signature to a far easier target after the second.

Blockchains are unusual in that they can enforce the constraint on-chain. A vault program can reject a second use of the same signing leaf, or require the whole leaf to be consumed and replaced, which turns a cryptographic footgun into a protocol rule. That is the pattern Solana's Winternitz Vault uses.

## Size and speed

At 32-byte hashes and w = 16, a WOTS+ signature is about 2.1 KB (67 chain values); the public key is the same order. Larger w shrinks signatures and increases hashing time. Both key and signature are a few kilobytes at practical parameters, roughly thirty times the size of an ECDSA signature, but built from nothing but a hash function: the same conservative assumption as [SLH-DSA](/slh-dsa-sphincs-plus/) and [XMSS](/xmss-stateful-hash-based-signatures/).

What the standardized users actually run:

| User | n | ℓ₁ | ℓ | Signature | Chain steps |
|---|---|---|---|---|---|
| XMSS (RFC 8391) | 32 B | 64 | 67 | 2,144 B | 15 |
| SLH-DSA-128s / 128f | 16 B | 32 | 35 | 560 B | 15 |
| SLH-DSA-192s / 192f | 24 B | 48 | 51 | 1,224 B | 15 |
| SLH-DSA-256s / 256f | 32 B | 64 | 67 | 2,144 B | 15 |

## Composing into many-time schemes

One key pair, one message. The standard way out is a Merkle tree: generate many WOTS+ leaves, certify each leaf's public key in a tree, and sign each message with one leaf plus the authentication path. That construction is XMSS (stateful, fixed order) and, with a pseudo-random leaf choice and FORS, SLH-DSA (stateless). WOTS+ is the leaf-level workhorse of the whole hash-based family.

In SLH-DSA it is even one layer removed from the message: a few-time scheme called FORS signs the message digest, and WOTS+ signs FORS roots and the roots of the Merkle tree layers above them. In XMSS, WOTS+ signs the message digest directly. In both, the one-time nature is handled by the composition: XMSS by a counter, SLH-DSA by pseudo-random selection that makes reuse a negligible-probability event.

## Further reading

- [WOTS+: Shorter Signatures for Hash-Based Signature Schemes](https://eprint.iacr.org/2017/965): Hülsing's paper introducing the tweakable chain and the security reduction
- [RFC 8391](https://www.rfc-editor.org/rfc/rfc8391): XMSS, which specifies one concrete WOTS+ chain function with 32-byte addresses
- [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final): SLH-DSA, which specifies the other

## Related

- [XMSS](/xmss-stateful-hash-based-signatures/): WOTS+ composed into a stateful many-time scheme
- [SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/): the stateless composition
- [Post-Quantum Solutions for Blockchains and Cryptocurrencies](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/)
