---
title: "BLS Signatures: Short, Pairing-Based, Aggregatable Signatures"
date: 2026-12-05 15:00:00 +0000
modified: 2026-12-29 13:40:00 +0000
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

### The pairing

A pairing is a map e: G1 × G2 → GT into a third group GT, a multiplicative subgroup of a finite field, that is bilinear, e(aP, bQ) = e(P, Q)^{ab}, and non-degenerate. BLS12-381 is a "pairing-friendly" curve constructed so that this map is efficiently computable (the optimal ate pairing) while the discrete logarithm problems in G1 and G2 cost about 2^128 and GT around 2^120 to 2^126 under exTNFS. The name encodes the parameters: embedding degree 12, and a 381-bit base field. G1 lives in E(F_p), G2 in E′(F_p²) over a quadratic extension, and GT in F_p^12, which is why G2 points are large and pairings are expensive: a pairing is a Miller loop over elements of F_p^12 followed by a final exponentiation, and the exponentiation is the dominant cost.

Verification is written as a product of pairings so that it needs one final exponentiation instead of two: e(-G, σ)·e(pk, H(m)) = 1. In practice the two Miller loops are interleaved into a multi-pairing (sharing the F_p^12 squarings) and multiplied before a single final exponentiation, and the whole check takes on the order of a millisecond on a desktop core, roughly ten times an Ed25519 verification.

### Hashing to the curve

BLS needs H(m) to be a point in G2, not a scalar. The ciphersuite Ethereum uses is `BLS12381G2_XMD:SHA-256_SSWU_RO_` (`_RO_` selects `hash_to_curve` in RFC 9380): `expand_message_xmd` with SHA-256 expands m with the domain separation tag (DST) into two field elements in F_{p²}, each is mapped via SSWU (and the 3-isogeny map onto E′), the two points are added, and the cofactor is cleared to land in the order-r subgroup. Ethereum uses a single DST (`BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_POP_`) for all signatures, deposits included, and separates contexts through the 32-byte signing domain mixed into `compute_signing_root` (a 4-byte domain type such as `DOMAIN_DEPOSIT` or `DOMAIN_BEACON_ATTESTER` plus the first 28 bytes of `fork_data_root`; deposits use the genesis fork version and a zero genesis validators root so deposit signatures stay valid across forks). Skipping the cofactor clearing, or forgetting the domain, produces points or signatures that fail to verify, or worse, verify where they should not.

## Aggregation

Because pairing verification is multiplicative, signatures add:

- For signatures over the same message, σ₁ + σ₂ + ... + σₙ verifies as one pairing check: e(G, Σσᵢ) = e(Σpkᵢ, H(m))
- For distinct messages, the sum still verifies, but the check becomes e(G, Σσᵢ) = Π e(pkᵢ, H(mᵢ)), one pairing per message

### The math

For n signers over the same message, the aggregate signature σ = Σσᵢ verifies against the aggregate key pk = Σpkᵢ with a single pairing check, so verification cost does not grow with n at all. For distinct messages, the check Π e(pkᵢ, H(mᵢ)) = e(G, Σσᵢ) needs n + 1 Miller loops (including one for e(G, Σσᵢ)) but still only one final exponentiation, which is the expensive part, so verifying an n-signature aggregate costs far less than n separate verifications (in the basic scheme, distinct-message aggregation also requires the messages to be distinct unless PoP or message augmentation is used). Either way the aggregate is one G2 point (96 bytes), regardless of n.

This turns hundreds of signatures per committee into one. Ethereum's beacon chain aggregates validator attestations exactly this way; Chia and DFINITY (the Internet Computer) rely on BLS as well; drand builds threshold BLS on the same math for a different property, splitting one key across many nodes. Post-quantum schemes have no equivalent aggregation with anything near this efficiency, which is why Ethereum pairs BLS with a hash-based migration plan rather than a drop-in replacement.

## The rogue-key caveat

Aggregation has a cost: an attacker can craft a public key that makes a forged aggregate verify. BLS deployments therefore require **proofs of possession** of secret keys at registration, or message augmentation that binds each signature to its owner's key. Any production system that aggregates BLS signatures must use one of these.

The attack in one line: the attacker picks a scalar x, registers pk₂ = [x]G - pk₁, and can then "sign" on behalf of the pair (pk₁, pk₂) with σ = [x]H(m), because the aggregate key is [x]G. The IRTF BLS specification defines the two defenses as separate schemes with their own domain separation tags:

- **Proof of possession**: every public key must arrive with a BLS signature, under that key, over a message containing the public key itself. A rogue key has no such signature.
- **Message augmentation**: sign H(pk ‖ m) instead of H(m), so producing the attacker's share requires a signature that verifies under pk₂ on its own, which needs the secret key the attacker does not have.

Ethereum's beacon chain relies on its deposit procedure for this: a validator is only activated with a BLS signature over a message that includes its own public key, which is the proof-of-possession pattern.

### Threshold BLS

BLS is the natural scheme for threshold signatures because signing is one scalar multiplication. Split the secret key into n shares with a t-of-n Shamir sharing, let t shareholders each produce σᵢ = skᵢ·H(m), and interpolate the shares with Lagrange coefficients in the exponent to get the unique σ = sk·H(m). Verifiers see an ordinary BLS signature against the group public key and never learn which nodes participated. drand's randomness beacon is this construction: each round's signature is hashed with SHA-256 to derive the beacon's random value, because the signature is deterministic and unpredictable until t nodes have contributed.

## Sizes and performance

- Signature: 96 bytes (BLS12-381, G2); 48 bytes if signatures sit in G1
- Public key: 48 bytes (G1 compressed)
- Verification is pairings, on the order of milliseconds each: heavier than ECDSA or [Ed25519](/ed25519-high-speed-eddsa-signatures/), with batch-verification tricks to soften it

The orientation (keys in G1, signatures in G2) is a choice. Ethereum wants small public keys because validator keys appear in every committee list, so it accepts 96-byte signatures; systems that publish many signatures and few keys, such as drand, swap the groups and get 48-byte signatures at the price of 96-byte keys. Hashing into G1 is also cheaper than into G2, so the swapped orientation signs faster.

## The post-quantum clock

BLS's pairing-friendly curves fall to Shor's algorithm like every other elliptic-curve scheme. Ethereum's December 2029 quantum-resistance deadline targets exactly these BLS credentials first, planning to replace them with hash-based signatures plus zero-knowledge aggregation rather than another pairing scheme.

## Further reading

- [BLS signatures](https://datatracker.ietf.org/doc/draft-irtf-cfrg-bls-signature/): the IRTF draft specifying the basic, message-augmentation and proof-of-possession schemes
- [RFC 9380](https://www.rfc-editor.org/rfc/rfc9380): hash-to-curve, the map from messages to curve points
- [Ethereum consensus specifications](https://github.com/ethereum/consensus-specs): the BLS12-381 usage, domain separation tags and aggregation rules of the beacon chain

## Related

- [Ed25519](/ed25519-high-speed-eddsa-signatures/): the non-aggregating fast alternative
- [ECDSA](/ecdsa-elliptic-curve-digital-signature-algorithm/): the classical workhorse BLS often replaces
- [ML-DSA (Dilithium)](/ml-dsa-dilithium/): the post-quantum signature standard, which has no aggregation of its own
- [Post-Quantum Development in Bitcoin, Ethereum, and Solana](/post-quantum-development-in-bitcoin-ethereum-and-solana/)
