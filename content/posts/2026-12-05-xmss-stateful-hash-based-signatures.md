---
title: "XMSS: Stateful Hash-Based Signatures"
date: 2026-12-05 12:00:00 +0000
modified: 2026-12-29 13:40:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /xmss-stateful-hash-based-signatures/
url: /xmss-stateful-hash-based-signatures/
---

XMSS (the eXtended Merkle Signature Scheme), specified in **RFC 8391**, is the stateful hash-based signature scheme: [WOTS+](/winternitz-one-time-signatures-wots-plus/) one-time signatures at the leaves of a Merkle tree, with a persisted counter tracking which leaf comes next. NIST endorses XMSS and LMS in SP 800-208 for firmware signing and other constrained, single-signer uses.

## How it works

An XMSS key pair spans 2^h WOTS+ one-time key pairs (h is the tree height, typically 10 to 20). Each message is signed with the next unused leaf, and the signature includes that leaf's WOTS+ signature plus the Merkle authentication path that certifies it against the root, which anchors the public key.

The signature sizes stay small: a WOTS+ signature (~2.1 KB) plus an authentication path of h hashes. For h = 16, a signature is roughly 2.7 KB with a 64-byte public key (the Merkle root plus a seed). Multi-tree variants (XMSS^MT) stack several layers to get up to billions of signatures with slightly larger signatures.

### Key generation in detail

RFC 8391 fixes w = 16 and specifies parameter sets for both n = 32 (trailing `256`: `XMSS-SHA2_h_256` with SHA-256 and `XMSS-SHAKE_h_256` with SHAKE128; SP 800-208 later added `SHAKE256_256` sets) and n = 64 (trailing `512`: `XMSS-SHA2_h_512` with SHA-512 and `XMSS-SHAKE_h_512` with SHAKE256) for h ∈ {10, 16, 20}. The rest of this section walks through the common n = 32 case, where every WOTS+ leaf has ℓ = 67 chains of 15 steps and the 256-bit hash output yields about 128 bits of security against a quantum adversary.

1. Draw two n-byte seeds, SK.seed for the WOTS+ secret values and SK.prf for message randomization, plus a public seed PK.seed, and set the index q to 0.
2. For each leaf index i in 0 … 2^h - 1, derive the 67 chain secrets with a PRF keyed by SK.seed over the leaf's address, push each through 15 chain steps with the address and step as tweak, and hash the 67 chain ends to a leaf. The address is a 32-byte structure naming the layer, the tree and the leaf, so the same seed yields different keys at every leaf.
3. Build the Merkle tree over the 2^h leaves and publish the root together with PK.seed as the public key.

The expensive part is that all 2^h leaves are hashed at key generation. That is instant at h = 10, takes a few seconds at h = 16 (65,536 leaves: about 66 million chain steps, or roughly 200 million hash calls in RFC 8391 since each step runs two PRFs for the key and bitmask plus F, on top of the L-trees and the Merkle tree) and minutes at h = 20. The minimal RFC 8391 private key holds only the index, seeds and root (132 bytes at n = 32), but signing with only that must recompute the authentication path from all 2^h leaves; practical signers keep BDS traversal state of O(h) cached nodes, which is a few KB at h = 20.

### Signing and the index

To sign message M with the current index q:

1. rand ← PRF(SK.prf, toByte(q, 32)); M′ ← H_msg(rand ‖ root ‖ toByte(q, n), M). The index is inside the hashed input, so a signature is bound to the leaf that produced it.
2. Sign M′ with the WOTS+ key of leaf q.
3. Compute the authentication path: the h sibling nodes needed to recompute the root from leaf q.
4. Increment q, persist the state, then release the signature.

The signature is (q, rand, the WOTS+ part, the path): 4 + 32 + 2,144 + 32h bytes, that is 2,500 bytes at h = 10, 2,692 at h = 16 and 2,820 at h = 20. Verification recomputes the leaf from the WOTS+ values and the path and checks it against the root; it needs no state and no index tracking.

## The state discipline

XMSS is **stateful**: the signer must persist the one-time leaf counter and never reuse a leaf. Signing two different messages with the same leaf reveals enough chain values for an attacker to forge signatures from it. This is the scheme's defining operational property:

- The counter must live in non-volatile, tamper-resistant storage (an HSM is the standard home).
- A rollback of the state, a restored backup, or a cloned device leads directly to key compromise.
- Tree height limits the total number of signatures forever.

RFC 8391 and SP 800-208 spell out the rules that make this safe in practice:

- **Write before release.** The new index (q + 1) must be durable before the signature leaves the signer. If the device dies between the two events, index q is simply skipped and wasted, which is safe. In the reverse order, a crash after release but before the write would let q sign a second message.
- **One active copy per index range.** Naive backups, snapshots and clones of the private key are unsafe (and SP 800-208 restricts private keys to HSM boundaries). RFC 8391 Section 4.1.12 allows copies (for example, for load balancing or backups) only if the application guarantees that each index signs at most one message, such as by partitioning non-overlapping index ranges across devices.
- **No help from verifiers.** A verifier that kept state could reject a reused index, but XMSS verifiers are stateless by design, so nothing on the verifying side can catch reuse. The signer is on its own.

There is one more reason the state matters more here than in other schemes: every leaf secret derives from SK.seed, so a compromised state exposes every leaf, including the ones already used. [SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/) is the stateless answer to this: pseudo-random leaf selection removes the counter at the cost of much larger signatures.

### Multi-tree XMSS

XMSS^MT stacks d layers of trees, each of height h/d. A leaf on the bottom layer signs a message; a leaf on layer i signs the root of a tree on layer i - 1. Only the top tree (layer d - 1) is built at key generation to produce PK.root; lower-layer trees are generated on demand, so key generation no longer hashes 2^h leaves up front and the per-signature cost stays near that of a single small tree. The price is a signature of d WOTS+ parts and d authentication paths, roughly d times the single-tree size. RFC 8391 specifies both single-tree XMSS and XMSS^MT (Section 4.2, with OID parameter sets in Section 5.4).

### LMS

SP 800-208 approves a second stateful scheme, LMS (RFC 8554), which uses the same Merkle-tree-over-one-time-keys structure with a simpler Winternitz variant. RFC 8554 specifies SHA-256 as its only hash family; SP 800-208 also approves SHAKE256 (and truncated 192-bit variants of both) for LMS and HSS. LMS trees may be up to height 25, and the HSS multi-tree variant goes higher still. Implementations are typically smaller than XMSS's because there is no address scheme to get wrong.

## Where it fits

- The **Quantum Resistant Ledger** has used XMSS signatures since its 2018 launch, the longest-running blockchain deployment of XMSS.
- Firmware and secure boot chains use XMSS/LMS where a single authoritative signer, low signature volume, and strict state control make the statefulness manageable.
- NIST SP 800-208 endorses it for exactly these patterns, with explicit warnings about state management.

XMSS is not a natural fit for multi-device wallets or blockchains where many clients sign concurrently without shared state. For those, the stateless schemes win despite their sizes.

## Security

XMSS is provably secure against existential forgery under chosen-message attack in the standard model under the assumptions in RFC 8391 Section 9.3: PRF is pseudorandom, F and H are multi-function multi-target second-preimage resistant (with the mild statistical condition that most images of F have at least two preimages), and H_msg is a multi-target extended-target-collision-resistant keyed hash function, with the reduction extended to quantum adversaries. Nothing about the proof depends on collision resistance, for the same reason as in WOTS+: the address tweaks make every hash call in every chain a different function. The one caveat is operational rather than cryptographic: the proof assumes each leaf signs at most one message, which is exactly the property the state must enforce.

## Further reading

- [RFC 8391](https://www.rfc-editor.org/rfc/rfc8391): the XMSS specification
- [RFC 8554](https://www.rfc-editor.org/rfc/rfc8554): LMS and HSS
- [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final): recommendations for stateful hash-based signatures, including the state-management requirements

## Related

- [WOTS+ (Winternitz One-Time Signatures)](/winternitz-one-time-signatures-wots-plus/): the one-time scheme at XMSS's leaves
- [SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/): the stateless hash-based alternative
- [Post-Quantum Solutions for Blockchains and Cryptocurrencies](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/)
