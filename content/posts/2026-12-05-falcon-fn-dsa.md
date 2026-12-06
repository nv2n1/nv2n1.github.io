---
title: "FN-DSA (Falcon): Compact Post-Quantum Lattice Signatures"
date: 2026-12-05 09:00:00 +0000
modified: 2026-12-05 09:00:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /falcon-fn-dsa/
url: /falcon-fn-dsa/
---

FN-DSA (FFT over NTRU-Lattice Digital Signature Algorithm), drafted as **FIPS 206** with standardization still in progress, is NIST's compact post-quantum signature. It descends from the Falcon submission and produces the smallest signatures of any NIST-selected post-quantum signature scheme, which is exactly why high-throughput systems keep converging on it despite a difficult implementation story.

## How it works

FN-DSA lives in NTRU lattices rather than the module lattices behind [ML-DSA](/ml-dsa-dilithium/). The signer must solve a short-vector equation in an NTRU lattice, which reduces to computing a discrete Gaussian distribution over an FFT of lattice values. The result is wrapped in a Fiat-Shamir-with-aborts style check similar to Dilithium's: a response that fails a safety condition is discarded and recomputed.

Verification, in contrast, is simple: a couple of polynomial multiplications and a comparison. FN-DSA verification is among the fastest post-quantum verifications available, which suits systems that verify many signatures per second.

## Parameter sets

| Parameter set | NIST security level | Public key | Signature |
|---|---|---|---|
| Falcon-512 (FN-DSA-512) | 1 (~128-bit) | 897 B | ~666 B |
| Falcon-1024 (FN-DSA-1024) | 5 (~256-bit) | 1,793 B | ~1,287 B |

At roughly two-thirds of a kilobyte, Falcon-512 signatures are about five times smaller than [ML-DSA-65](/ml-dsa-dilithium/) signatures. That gap drives most of its appeal: certificate chains, blockchain transactions, and embedded firmware all feel signature size directly.

## The floating-point problem

The difficulty is signing. Computing the discrete Gaussian over FFT values needs floating-point arithmetic with tight error control, and that arithmetic is hard to keep constant-time across platforms. A timing leak in the sampler can leak the secret key. That risk, more than any cryptographic weakness, is what slowed its standardization. Deployments mitigate with fixed-point samplers, masked implementations, or integer-only samplers such as the byte-wise constant-time sampler, but each option costs engineering effort.

## Where it fits

- **Algorand** has used Falcon signatures in its State Proofs since 2022, in production and at scale.
- **Solana**: its two client teams independently converged on Falcon as their post-quantum transaction signature candidate ([details](/post-quantum-development-in-bitcoin-ethereum-and-solana/)).
- Certificate chains and DNSSEC-style systems that pay per byte of signature are natural Falcon territory.
- Constrained devices without a floating-point unit need fixed-point ports, several of which exist for Falcon's reference sampler.

## Related

- [ML-DSA (Dilithium)](/ml-dsa-dilithium/): the larger, easier-to-implement default
- [SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/): the hash-based fallback
- [Post-Quantum Solutions for Blockchains and Cryptocurrencies](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/)
- [Post-Quantum Algorithms: Why We Need Them and What We Chose](/post-quantum-algorithms-why-and-what/)
