---
title: "BLS Signatures: Short, Pairing-Based, Aggregatable Signatures"
date: 2026-12-05 15:00:00 +0000
modified: 2026-12-05 15:00:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /bls-signatures/
url: /bls-signatures/
---

BLS (Boneh-Lynn-Shacham) signatures, introduced in 2001, turn a bilinear pairing into a signature scheme with one property no other practical signature has: many signatures can be **aggregated into one**. That property is why Ethereum's entire consensus layer runs on BLS: tens of thousands of validator attestations per epoch collapse into a single 96-byte aggregate.

## How it works

BLS works in two elliptic-curve groups, G1 and G2, connected by a bilinear pairing e: signatures live in one group, public keys in the other, and the pairing equates multiplication across them.

- Signing: σ = sk · H(m)
- Verifying: check e(σ, G) = e(H(m), pk)

The signature is just a curve point, deterministic, and shorter than a public key. On the BLS12-381 curve that Ethereum standardized, a signature is 96 bytes (in G2) and a compressed public key is 48 bytes (in G1).

## Aggregation

Because pairing verification is multiplicative, signatures add:

- σ₁ + σ₂ + … + σₙ verifies as one pairing check against the summed public keys and the summed messages

This turns thousands of signatures per block into one. Ethereum's beacon chain aggregates validator attestations exactly this way; Chia, Dfinity, and threshold-signing protocols (drand and friends) use BLS for the same reason. Post-quantum schemes have no equivalent aggregation with anything near this efficiency, which is why Ethereum pairs BLS with a hash-based migration plan rather than a drop-in replacement.

## The rogue-key caveat

Aggregation has a cost: an attacker can craft a public key that makes a forged aggregate verify. BLS deployments therefore require **proofs of possession** of secret keys at registration, or message augmentation that binds each signature to its owner's key. Every production system using aggregate BLS includes one of these.

## Sizes and performance

- Signature: 96 bytes (BLS12-381, G2); 48 bytes if signatures sit in G1
- Public key: 48 bytes (G1 compressed)
- Verification is pairings, on the order of milliseconds each: heavier than ECDSA or [Ed25519](/ed25519-high-speed-eddsa-signatures/), with batch-verification tricks to soften it

## The post-quantum clock

BLS's pairing-friendly curves fall to Shor's algorithm like every other elliptic-curve scheme. Ethereum's December 2029 quantum-resistance deadline targets exactly these BLS credentials first, planning to replace them with hash-based signatures plus zero-knowledge aggregation rather than another pairing scheme.

## Related

- [Ed25519](/ed25519-high-speed-eddsa-signatures/): the non-aggregating fast alternative
- [ECDSA](/ecdsa-elliptic-curve-digital-signature-algorithm/): the classical workhorse BLS often replaces
- [ML-DSA (Dilithium)](/ml-dsa-dilithium/): the post-quantum replacement standard
- [Post-Quantum Development in Bitcoin, Ethereum, and Solana](/post-quantum-development-in-bitcoin-ethereum-and-solana/)
