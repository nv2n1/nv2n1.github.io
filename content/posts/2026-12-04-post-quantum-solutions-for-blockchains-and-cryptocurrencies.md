---
title: "Post-Quantum Solutions for Blockchains and Cryptocurrencies"
date: 2026-12-04 14:00:00 +0000
modified: 2026-12-06 00:00:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [blockchain-fundamentals]
canonical: /post-quantum-solutions-for-blockchains-and-cryptocurrencies/
url: /post-quantum-solutions-for-blockchains-and-cryptocurrencies/
---

The [previous post](/quantum-computers-vs-cryptocurrencies-what-is-at-risk/) covered why blockchains are exposed to quantum attack and how much value is at risk. This post covers the fix: which post-quantum cryptography (PQC) fits blockchain constraints, and the migration strategies chains are using to get there. For background on the algorithms themselves, start with [the first post in this series](/post-quantum-algorithms-why-and-what/).

## The size problem

Blockchains sign thousands of transactions per block, and every signature and public key is stored on-chain forever. That makes size the defining constraint for PQC on chains. Today's schemes are tiny; their post-quantum replacements are not:

| Scheme | Signature | Public key | Security basis |
|---|---|---|---|
| [ECDSA](/ecdsa-elliptic-curve-digital-signature-algorithm/) / [Ed25519](/ed25519-high-speed-eddsa-signatures/) | 64 B | 32 B (33 B for ECDSA) | broken by Shor |
| [Falcon-512 (FN-DSA)](/falcon-fn-dsa/) | ~666 B | ~897 B | lattice (NTRU) |
| [ML-DSA-65 (Dilithium)](/ml-dsa-dilithium/) | 3,309 B | 1,952 B | lattice |
| [SLH-DSA-128s (SPHINCS+)](/slh-dsa-sphincs-plus/) | 7,856 B | 32 B | hash functions |
| [WOTS+ (Winternitz)](/winternitz-one-time-signatures-wots-plus/) | ~2 to 3 KB | ~2 to 3 KB | hash functions, one-time |

For perspective: a Bitcoin block holds a few thousand typical transactions. Filled exclusively with SLH-DSA transactions at today's sizes, it would hold a few hundred. Scale that across every block forever and the cost of picking the wrong algorithm compounds for the life of the chain. Algorithm selection for blockchains is therefore not just a cryptography question but an economics question.

## Choosing algorithms for chains

**Hash-based signatures dominate the on-chain debate.** They rely only on hash functions, the most conservative assumption in the portfolio. That conservatism became decisive in late 2026: Vitalik Buterin warned in October that AI-driven math advances could weaken lattice schemes within two years, and AI-assisted cryptanalysis research (including work from Anthropic) raised similar questions. Chains debating algorithm choices tilted further toward hash-based options as a result. The two main options:

- **[Winternitz one-time signatures (WOTS+)](/winternitz-one-time-signatures-wots-plus/)** are compact and fast to verify, and a chain can cheaply enforce one-time use on-chain, which removes the classic reuse catastrophe. The cost is UX: every signature burns key material, so the wallet manages key trees (Solana's vault program uses WOTS today).
- **[Stateless SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/)** avoids state management entirely and is NIST-standardized (FIPS 205), but signatures run roughly 8 to 17 KB for the 128-bit parameter sets. It is the pick where confidence matters more than block space.

**Lattices offer the compact middle ground.** [FN-DSA (Falcon-512)](/falcon-fn-dsa/) signatures are three to five times smaller than [ML-DSA](/ml-dsa-dilithium/) and verification is fast, which suits high-throughput chains (Solana's client teams independently converged on it; see the [final post](/post-quantum-development-in-bitcoin-ethereum-and-solana/)). The known caveat is implementation risk: FN-DSA signing uses floating-point sampling, which is hard to implement in constant time. ML-DSA is integer-only and easier to harden, at the cost of that size.

**Zero-knowledge proofs change the arithmetic.** STARK proofs are hash-based, so they are quantum-resistant themselves, and they can compress whatever they attest to. Ethereum's Lean Ethereum roadmap pairs hash-based validator signatures (~3,000 bytes each, versus 96 bytes for BLS) with leanVM, a SNARK that aggregates them with roughly 250x compression. The same trick enables a novel migration path: prove knowledge of the old key's seed inside a ZK proof, then bind the account to a new post-quantum key, without ever exposing anything Shor-attackable. Solana's Ed25519 seed derivation (SHA-512 based) makes this possible there; Anza has a prototype, not yet on mainnet.

## Migration playbooks

Chains cannot flip a switch. The realistic strategies, roughly in order of invasiveness:

1. **New post-quantum (PQ) address types via a soft fork.** Add an output or script type whose locking condition is a hash of a PQ public key. Bitcoin's BIP-360 (P2QRH) is this pattern: opt-in for new coins, old coins stay put until their owners move them. Safe and gradual, but it does nothing for coins whose owners cannot or will not migrate.
2. **Signature agility via account abstraction.** Make signature verification per-account and upgradable, so each account swaps in a PQ scheme without a protocol-wide fork. Ethereum's EIP-8141 is the mainline plan; smart-contract wallets can already do this today. Chains where accounts are programs (Solana) can add PQ verification as a program or syscall.
3. **Hybrid signatures during transition.** Require both the classical and the post-quantum signature to validate, so security holds as long as either algorithm survives. The cost is paying both size prices, which limits how long chains stay in this mode.
4. **Consensus-layer replacement.** Swap BLS or Ed25519 [validator vote aggregation](/proof-of-stake-pos-101/) for hash-based signatures plus SNARK aggregation (Ethereum's leanXMSS + leanVM approach). BLS's signature aggregation has no quantum-safe equivalent with the same efficiency ([see the BLS signature scheme](/bls-signatures/)), so proofs do the compressing instead.
5. **Emergency commit-and-reveal fork.** The last resort, sketched by Vitalik in 2025: if a cryptographically relevant quantum computer arrives before migration finishes, the chain halts ordinary account (EOA) transactions, users prove ownership off-chain using PQ signatures, and balances migrate to new PQ-controlled accounts. Disruptive and contentious, but it beats watching exposed coins get swept.

Two open problems cut across every playbook, and the [previous post](/quantum-computers-vs-cryptocurrencies-what-is-at-risk/) covers both: dormant and lost coins with no owner to move them, and custody hardware (hardware wallets and HSMs) that barely supports PQC signatures today.

## Prior art

A few projects never used vulnerable signatures in the first place, and their experience is useful evidence about what works:

- **Quantum Resistant Ledger** (launched 2018): [XMSS](/xmss-stateful-hash-based-signatures/) stateful hash-based signatures
- **IOTA**: Winternitz one-time signatures from its 2016 genesis
- **Algorand**: Falcon in its State Proofs since 2022, at scale
- **Mina**: recursive STARK proofs, hash-based end to end
- **Solana's Blueshift vault**: PQC shipped as an application-layer program with no protocol change

What no chain has yet is a complete protocol-level migration. That is the race the [next post](/post-quantum-development-in-bitcoin-ethereum-and-solana/) covers, with a status snapshot of Bitcoin, Ethereum, and Solana as of December 2026.
