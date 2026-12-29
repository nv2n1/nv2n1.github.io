---
title: "SLH-DSA (SPHINCS+): Stateless Hash-Based Signatures"
date: 2026-12-05 10:00:00 +0000
modified: 2026-12-29 13:40:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /slh-dsa-sphincs-plus/
url: /slh-dsa-sphincs-plus/
---

SLH-DSA (Stateless Hash-based Digital Signature Algorithm), standardized as **FIPS 205** in August 2024, is the most conservative signature NIST standardized. Its security rests on nothing but the properties of hash functions, and it tracks no mutable state, which removes the single most dangerous failure mode in hash-based signing.

## How it works

SLH-DSA signs with a hypertree of Merkle trees. The leaves are [WOTS+](/winternitz-one-time-signatures-wots-plus/) one-time signatures; a few-time signature scheme called FORS signs the message hash at the leaf; and layers of Merkle trees certify the whole stack up to a 32-byte public key. Signing walks a pseudo-randomly selected path through the hypertree and publishes everything needed to verify it.

Because the selection is pseudo-random, the signer never has to remember which one-time keys it has used. Earlier hash-based schemes such as [XMSS](/xmss-stateful-hash-based-signatures/) walk their trees in a fixed order and must persist a counter: reusing a leaf under two different messages leaks enough key material to forge signatures. SLH-DSA trades signature size and speed for eliminating that failure mode entirely.

### The pieces, from the bottom up

The public key is two n-byte values, PK.seed and PK.root, where n is 16, 24 or 32 depending on the security level. Every hash in the scheme is a "tweakable" hash that takes an address (which tree, which leaf, which chain, which chain step) and PK.seed as public tweak. The six functions are the chain function F, the 2-to-1 node hash H, the Merkle tree hash T_ℓ, the message hash H_msg, PRF, and PRF_msg. In the SHA2 parameter sets, n = 16 uses SHA-256 for all six; n = 24 and 32 use SHA-256 for F and PRF, and SHA-512 for H, T_ℓ, H_msg and PRF_msg. The SHAKE sets use SHAKE256 throughout.

**WOTS+** signs one value with ℓ chains of 15 steps each. The chain length depends on n: ℓ = 35 at n = 16, 51 at n = 24 and 67 at n = 32 (the [WOTS+ post](/winternitz-one-time-signatures-wots-plus/) derives this).

**FORS** (Forest of Random Subsets) is the few-time scheme that actually signs the message digest. It consists of k independent Merkle trees, each with 2^a leaves that are hashes of PRF outputs. The k·a FORS bits of the digest are split into k digits of a bits; digit i selects one leaf of tree i. The signature reveals the k leaf preimages and their k authentication paths of a nodes each, and the FORS root is the hash of the k tree roots. FORS tolerates a few uses of the same key because a forgery has to hit already-revealed leaves in all k trees at once, an event whose probability the parameters tune down to the security level.

**The hypertree** is d layers of Merkle trees, each of height h′, so the whole structure has 2^h leaves with h = d·h′. The bottom-layer tree selected by the message digest signs the FORS root with WOTS+; each tree on the layer above signs the root of the tree below it; the single tree at the top has PK.root as its root.

### Signing and verification

1. R ← PRF_msg(SK.prf, opt_rand, M), where opt_rand is PK.seed in the deterministic variant and n fresh random bytes in the hedged variant.
2. md ← H_msg(R ‖ PK.seed ‖ PK.root ‖ M): the message digest.
3. The digest is sliced on byte boundaries and masked: first the FORS message (⌈k·a/8⌉ bytes, k·a bits), then idx_tree (h - h′ bits, selecting the bottom-layer tree), then idx_leaf (h′ bits, selecting the leaf within that tree). Sign the FORS message with FORS at (idx_tree, idx_leaf) to get SIG_FORS and the FORS root.
4. Sign the FORS root with the WOTS+ key at leaf idx_leaf of the bottom tree idx_tree, then sign that tree's root with the next layer, and so on up to the top: d WOTS+ signatures and d authentication paths, together SIG_HT.
5. σ = (R, SIG_FORS, SIG_HT).

Verification recomputes md from R, the public key and the message, checks every FORS path and WOTS+ chain up to PK.root, and accepts if the top root matches. The verifier needs no state and never learns which leaves have been used before.

## Parameter sets

| Parameter set | Category | Public key | Signature |
|---|---|---|---|
| SLH-DSA-SHA2-128s | 1 | 32 B | 7,856 B |
| SLH-DSA-SHA2-128f | 1 | 32 B | 17,088 B |
| SLH-DSA-SHA2-192s | 3 | 48 B | 16,224 B |
| SLH-DSA-SHA2-192f | 3 | 48 B | 35,664 B |
| SLH-DSA-SHA2-256s | 5 | 64 B | 29,792 B |
| SLH-DSA-SHA2-256f | 5 | 64 B | 49,856 B |

Internal parameters for the same six sets:

| Parameter set | n | h | d | h′ | a | k |
|---|---|---|---|---|---|---|
| SLH-DSA-SHA2-128s | 16 | 63 | 7 | 9 | 12 | 14 |
| SLH-DSA-SHA2-128f | 16 | 66 | 22 | 3 | 6 | 33 |
| SLH-DSA-SHA2-192s | 24 | 63 | 7 | 9 | 14 | 17 |
| SLH-DSA-SHA2-192f | 24 | 66 | 22 | 3 | 8 | 33 |
| SLH-DSA-SHA2-256s | 32 | 64 | 8 | 8 | 14 | 22 |
| SLH-DSA-SHA2-256f | 32 | 68 | 17 | 4 | 9 | 35 |

The signature size is n + k·(a+1)·n + d·(ℓ + h′)·n bytes: the randomizer, the FORS part and the hypertree part. Check 128s: 16 + 14·13·16 + 7·(35 + 9)·16 = 7,856. The `s` (small) variants use few layers of tall trees (d = 7, h′ = 9), which keeps the hypertree part small but forces the signer to build a whole height-9 tree per layer on every signature. The `f` (fast) variants use many layers of short trees (d = 22, h′ = 3), so each tree is cheap but every layer adds a WOTS+ signature. That is the whole trade: signing time versus signature size, at the same security level. SHAKE (Keccak-based) variants exist alongside the SHA-2 ones, with the same sizes. Security levels of 128, 192, and 256 bits reduce to standard hash function assumptions (second-preimage/target-collision resistance, PRF pseudorandomness, and interleaved target subset resilience of H_msg).

Each key pair may sign up to 2^64 messages, and the security categories are claimed against that limit. A draft SP 800-230 (April 2026) adds further parameter sets that are faster to sign at the price of allowing far fewer signatures per key.

### What it costs

The hash counts follow the parameters. Verification is dominated by the WOTS+ chain walks (about d·ℓ·15/2 hash calls on average, plus the path hashes); because `f` has roughly three times as many hypertree layers d as `s` (22 versus 7 at 128- and 192-bit security), `f` does roughly three times as many chain walks and verifies noticeably slower than `s`, though both stay in the low milliseconds on a 2020s desktop core. Signing differs by more than an order of magnitude in the opposite direction, because the `s` variants compute hundreds of WOTS+ public keys per layer with the treehash algorithm while the `f` variants compute trees of 8 or 16 leaves (h′ = 3 for 128f and 192f, h′ = 4 for 256f). In the SPHINCS+ round-3.1 specification's Table 4 (reference implementation on Skylake, simple variants), signing takes 139M to 468M cycles for the `f` sets and 2.7B to 5.0B cycles for the `s` sets (roughly 45 to 160 ms and 0.9 to 1.7 s at 3 GHz, faster with AVX2 or SHA-NI), while verification takes 2.7M to 12M cycles (about 1 to 4 ms).

## Where it fits

- **Firmware signing** and **code signing** are the canonical deployments: signatures are verified once and infrequently, so size and signing speed hurt little, while the hash-only assumption gives decades of confidence.
- Ethereum's Lean Ethereum roadmap specifies **leanSPHINCS**, a SNARK-friendly SPHINCS+ variant, for transaction signatures.
- Anything that verifies far more often than it signs benefits from the asymmetry: slow signing happens offline once, fast verification happens everywhere.

The costs are real, though: 8 to 50 KB signatures stress TLS handshakes, and signing can take tens of milliseconds to seconds. Where performance matters and the lattice assumption is trusted, [ML-DSA](/ml-dsa-dilithium/) or [FN-DSA (Falcon)](/falcon-fn-dsa/) are the defaults; SLH-DSA is the insurance policy that survives a lattice break.

## Security

SLH-DSA's EUF-CMA security reduces to standard hash assumptions: the PRFs (PRF and PRF_msg) must be pseudorandom, the tweakable hashes must satisfy single-function multi-target target-collision resistance (SM-TCR) and decisional second-preimage resistance (SM-DSPR) (argued in the random oracle model for the simple variant), and H_msg must satisfy **interleaved target subset resilience (ITSR)**. Collision resistance is explicitly not required, which matters because quantum attacks weaken collision resistance to the cube root of the output size. The randomizer R serves two roles: hashing R together with the message derives both the leaf index and the FORS digest (making the index publicly verifiable and preventing an attacker from choosing a target index independently of the message), and a fresh R per signature keeps observed signatures from becoming reusable multi-target inputs for ITSR.

FIPS 205 made two notable changes relative to the SPHINCS+ submission: it keeps only the "simple" variant (which drops the per-call PRF-generated bitmasks that "robust" XORed into tweakable hash inputs; H_msg is used in both), and it defines pure SLH-DSA with optional context strings alongside a pre-hash mode, HashSLH-DSA, while dropping the Haraka parameter sets. Unlike FIPS 204, FIPS 205 does not define an externalMu variant, because H_msg depends on the per-signature randomizer R derived inside signing.

## Further reading

- [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final): the standard with the full algorithms
- [SPHINCS+ website](https://sphincs.org/): the submission, reference code and the design papers
- [The SPHINCS+ Signature Framework](https://eprint.iacr.org/2019/1086): the CCS 2019 paper with the FORS design and the security analysis
- [NIST SP 800-230 (initial public draft, April 2026)](https://csrc.nist.gov/pubs/sp/800/230/ipd): the additional parameter sets for limited signature use cases

## Related

- [WOTS+ (Winternitz One-Time Signatures)](/winternitz-one-time-signatures-wots-plus/): the one-time building block inside SLH-DSA
- [XMSS](/xmss-stateful-hash-based-signatures/): the stateful alternative with smaller signatures
- [Post-Quantum Solutions for Blockchains and Cryptocurrencies](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/)
- [Post-Quantum Algorithms: Why We Need Them and What We Chose](/post-quantum-algorithms-why-and-what/)
