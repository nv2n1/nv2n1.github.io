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

BLS (Boneh-Lynn-Shacham) signatures, introduced in 2001, turn a bilinear pairing into a signature scheme with one property ECDSA and Ed25519 lack: many signatures can be **aggregated into one**. That property is why Ethereum's entire consensus layer runs on BLS: hundreds of thousands of validator attestations per epoch collapse into 96-byte aggregates, one per committee.

## How it works

BLS works in two elliptic-curve groups, G1 and G2, connected by a bilinear pairing e. Public keys sit in G1 and signatures in G2 (Ethereum's arrangement), and bilinearity lets a scalar pass from one group to the other: e(aP, Q) = e(P, Q)^a = e(P, aQ).

- Signing: σ = sk · H(m)
- Verifying: check e(G, σ) = e(pk, H(m)), where G generates G1

The signature is a single curve point, and signing is deterministic: each message has exactly one valid signature per key. On the BLS12-381 curve that Ethereum adopted, a signature is 96 bytes (in G2) and a compressed public key is 48 bytes (in G1).

## Aggregation

Because pairing verification is multiplicative, signatures add:

- For signatures over the same message, σ₁ + σ₂ + ... + σₙ verifies as one pairing check: e(G, Σσᵢ) = e(Σpkᵢ, H(m))
- For distinct messages, the sum still verifies, but the check becomes e(G, Σσᵢ) = Π e(pkᵢ, H(mᵢ)), one pairing per message

This turns hundreds of signatures per committee into one. Ethereum's beacon chain aggregates validator attestations exactly this way; Chia and DFINITY (the Internet Computer) rely on BLS as well; drand builds threshold BLS on the same math for a different property, splitting one key across many nodes. Post-quantum schemes have no equivalent aggregation with anything near this efficiency, which is why Ethereum pairs BLS with a hash-based migration plan rather than a drop-in replacement.

## The rogue-key caveat

Aggregation has a cost: an attacker can craft a public key that makes a forged aggregate verify. BLS deployments therefore require **proofs of possession** of secret keys at registration, or message augmentation that binds each signature to its owner's key. Any production system that aggregates BLS signatures must use one of these.

## Sizes and performance

- Signature: 96 bytes (BLS12-381, G2); 48 bytes if signatures sit in G1
- Public key: 48 bytes (G1 compressed)
- Verification is pairings, on the order of milliseconds each: heavier than ECDSA or [Ed25519](/ed25519-high-speed-eddsa-signatures/), with batch-verification tricks to soften it

## The post-quantum clock

BLS's pairing-friendly curves fall to Shor's algorithm like every other elliptic-curve scheme. Ethereum's December 2029 quantum-resistance deadline targets exactly these BLS credentials first, planning to replace them with hash-based signatures plus zero-knowledge aggregation rather than another pairing scheme.

## Related

- [Ed25519](/ed25519-high-speed-eddsa-signatures/): the non-aggregating fast alternative
- [ECDSA](/ecdsa-elliptic-curve-digital-signature-algorithm/): the classical workhorse BLS often replaces
- [ML-DSA (Dilithium)](/ml-dsa-dilithium/): the post-quantum signature standard, which has no aggregation of its own
- [Post-Quantum Development in Bitcoin, Ethereum, and Solana](/post-quantum-development-in-bitcoin-ethereum-and-solana/)
