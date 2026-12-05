---
title: "Post-Quantum Development in Bitcoin, Ethereum, and Solana"
date: 2026-12-04 15:00:00 +0000
modified: 2026-12-05 12:00:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [blockchain-fundamentals]
canonical: /post-quantum-development-in-bitcoin-ethereum-and-solana/
url: /post-quantum-development-in-bitcoin-ethereum-and-solana/
---

This post closes the series on quantum risk and post-quantum cryptography: a status snapshot of the three largest smart-contract and store-of-value networks as of December 2026. The [first post](/post-quantum-algorithms-why-and-what/) covered the algorithms, the [second](/quantum-computers-vs-cryptocurrencies-what-is-at-risk/) the threat, and the [third](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/) the solution toolbox. Here is where the big three actually stand.

## Snapshot

| | Bitcoin | Ethereum | Solana |
|---|---|---|---|
| Signatures today | ECDSA secp256k1 | ECDSA (accounts) + BLS (consensus) | Ed25519 (+ BLS in Alpenglow) |
| Exposed at rest | ~30% of supply (~6.04M BTC) | 50 to 65% of ETH in used accounts | ~100% (address is the public key) |
| PQ option live on mainnet | none (testnet only) | none (devnets only) | app-layer vault (opt-in, minimal use) |
| Formal roadmap | BIP-360 (draft) | funded team, 2029 target | 3-stage readiness plan |
| Signature direction | ML-DSA / SLH-DSA debate | hash-based (leanXMSS, leanSPHINCS) | Falcon, method undecided |

## Bitcoin: conservative, standards-first

[Bitcoin](/bitcoin-101/) has made no protocol change yet, and its culture treats that as a feature. The mainstream view in Bitcoin development has been that addresses hide public keys, so there is time to do this carefully.

The concrete artifact is **BIP-360 (P2QRH)**, Hunter Beast's pay-to-quantum-resistant-hash proposal. It was merged into the official BIP repository on February 11, 2026, and a testnet is live. Two things are worth knowing: it remains in Draft status as of late November 2026, and it deliberately does not introduce any post-quantum signature algorithm. Like [Taproot](/understanding-bitcoin-transaction-structure-legacy-and-witness-versions/), it defines a hash-based output type; the actual signature schemes (BIP-360 names ML-DSA and SLH-DSA as candidates) would arrive in follow-on soft forks.

Late 2026 shifted the algorithm debate. Vitalik Buterin's October warning about lattices (covered in the [previous post](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/)) pushed Bitcoin discussions toward hash-based SLH-DSA, the conservative choice. Around the same time, Coinbase publicly asked Bitcoin developers about their quantum plans, a signal that institutional holders now treat this as a real risk item rather than a thought experiment.

The unsolved part is governance, not cryptography. Among the [exposed coins](/quantum-computers-vs-cryptocurrencies-what-is-at-risk/) are the dormant Satoshi-era coins with no owner to move them. What to do with those coins, and whether legacy outputs eventually get deprecated, are social questions Bitcoin has not begun to settle.

## Ethereum: the most structured program

[Ethereum](/ethereum-101/) is treating quantum resistance as a first-class design constraint with deadlines. The Ethereum Foundation formed a dedicated Post-Quantum Security team in January 2026 (led by Thomas Coratger, work tracked at pq.ethereum.org), runs weekly post-quantum interoperability devnets with more than ten client teams, and posted a $1 million Poseidon Prize for hash-function research.

The technical direction is the Lean Ethereum roadmap: hash-based everything, compressed by zero-knowledge proofs.

- **leanXMSS** replaces BLS consensus signatures, with **leanVM** aggregating them via SNARKs so consensus stays affordable (the compression arithmetic is in the previous post).
- **leanSPHINCS** targets transaction signatures.
- KZG data-availability commitments move to STARK-based or lattice-based alternatives.
- STARK-based ZK rollups already give the application layer quantum-resistant proofs as a side effect.

In February 2026, Vitalik published a roadmap covering the four vulnerable surfaces (consensus BLS, KZG, ECDSA accounts, and pairing-based ZK proofs). Execution runs through protocol milestones: a PQ key registry for validators, PQ verification precompiles, PQ attestations with real-time leanVM proofs, then full aggregation and PQ blob commitments, targeting core infrastructure completion around 2029.

The Foundation's official deadline, from its September 2026 protocol priorities post, is December 2029 for quantum resistance across all three layers, described as non-negotiable at least until a January 2027 reassessment with outside experts. Researcher Justin Drake stated a personal goal of December 2028 at Devcon 8 (November 2026), which would require three hard forks in the 24 months after Glamsterdam. Glamsterdam itself is scheduled to reach the Hoodi testnet on December 15, 2026, after a delay for gas-accounting audit fixes.

For users, the practical step is **EIP-8141** account abstraction planned for the Hegotá fork that follows Glamsterdam: it brings signature agility, so each account can migrate to a PQ scheme without waiting for the whole protocol. **EIP-8365** is already phasing out BLS withdrawal credentials, removing one quantum-exposed credential class early.

## Solana: pragmatic, app-layer first

Solana moved earliest on deployable code, which fits its culture, though its exposure is structurally the worst of the three (see the [risk post](/quantum-computers-vs-cryptocurrencies-what-is-at-risk/)).

**What is live:** Blueshift's Winternitz Vault (Winterwallet), a WOTS-based program giving quantum-resistant transfers with no protocol change, has been on mainnet for over two years and was cited by Google Quantum AI in a 2025 paper as a leading example of proactive work. Adoption is negligible (fewer than 300 accounts as of April 2026), the scheme is one-time-use, and it has no independent cryptographic audit.

**What is coming:** In April 2026, Solana's two primary client teams, Anza and Firedancer, independently converged on Falcon (FN-DSA) as the signature candidate for a high-throughput chain and published implementations on GitHub. The Solana Foundation's readiness post (April 2026) laid out three stages: continue research now, move new wallets to a PQ scheme if the threat becomes credible, then migrate existing wallets. No timeline is committed ("no change is required today or likely anytime soon").

**The honest gaps:** The Falcon syscall proposal (SIMD-0461) was paused in June 2026, with the team exploring a scheme-agnostic Keccak-f1600 syscall approach instead. SIMD-0296 raised transaction size limits to 4,096 bytes (activating August 2026), the prerequisite for large signatures. Meanwhile the Alpenglow consensus upgrade, live on mainnet since October 21, 2026 in Agave 4.3, replaced TowerBFT votes with BLS12-381 aggregate certificates: a new quantum-vulnerable primitive added before the transaction layer's vulnerability was addressed. Jump Crypto's published analysis and the SHA-512 seed-derivation design behind the ZK-proof migration path from the previous post show the migration thinking is serious, but production protection is not there yet.

## Three philosophies, one unfinished race

- **Bitcoin** is standards-first and slow by design: get the address format reviewed for years, add signatures later, argue about governance when forced.
- **Ethereum** is structural and deadline-driven: rebuild the protocol around hash-based primitives with a funded team and a 2029 clock.
- **Solana** is engineering-first: ship usable app-layer tools now, converge on algorithms in parallel, defer the protocol fork.

No major chain has completed a post-quantum transition, and all three still carry the vast majority of their value on elliptic-curve signatures. The deadlines that matter are external: NIST's ECDSA deprecation schedule, Ethereum's 2029 target, and the hardware curve, where IBM's logical-qubit roadmap for 2029 starts to overlap with Google's estimate for breaking 256-bit ECC (both are quoted in the [risk post](/quantum-computers-vs-cryptocurrencies-what-is-at-risk/)). When those curves cross, the migration window closes. The work in all three ecosystems (devnets, BIPs, SIMDs, and vaults) is how the window stays open.
