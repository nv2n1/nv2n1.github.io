---
title: "FN-DSA (Falcon): Compact Post-Quantum Lattice Signatures"
date: 2026-12-05 09:00:00 +0000
modified: 2026-12-29 13:40:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /falcon-fn-dsa/
url: /falcon-fn-dsa/
---

FN-DSA (FFT over NTRU-Lattice Digital Signature Algorithm), slated for **FIPS 206**, is NIST's compact post-quantum signature. As of December 2026 NIST has not published a draft of that standard; the algorithm below is the Falcon submission as specified by its designers. It produces the smallest signatures of any NIST-selected post-quantum signature scheme, which is exactly why high-throughput systems keep converging on it despite a difficult implementation story.

## How it works

FN-DSA lives in NTRU lattices rather than the module lattices behind [ML-DSA](/ml-dsa-dilithium/). It is a hash-and-sign scheme in the Gentry-Peikert-Vaikuntanathan (GPV) framework: the signer hashes the message to a target, uses a secret trapdoor to find a lattice point near that target, and the verifier checks that the point lies on the lattice and is short enough. There is no challenge-response structure and no Fiat-Shamir transform. The only thing it shares with ML-DSA's construction is a norm check: a sample that would be too long is thrown away and resampled.

### The NTRU lattice

Everything lives in R = Z[X]/(X^n + 1) with n = 512 or 1024, and in R_q with q = 12289 = 12·2^10 + 1. The modulus is the smallest prime of the form k·2n + 1 at either ring degree, which makes the NTT complete, and it is deliberately small: large enough to defeat hybrid and trivial short-vector attacks, small enough to stay clear of the overstretched-NTRU attacks that weaken NTRU instantiations with a large q.

The secret key is four small polynomials f, g, F, G that satisfy the NTRU equation f·G - g·F = q over R. The public key is the single polynomial h = g·f⁻¹ mod q. Together they define the NTRU lattice

    L_h = { (u, v) ∈ R² : u + v·h ≡ 0 (mod q) }

a lattice of dimension 2n that contains every rotation of the short vectors (g, -f) and (G, -F). The rows of B = [[g, -f], [G, -F]] form a basis of L_h that is far shorter and closer to orthogonal than the basis anyone can compute from h alone, and that quality gap is the trapdoor.

### Key generation

1. Sample f and g with independent Gaussian coefficients of standard deviation σ_{f,g} = 1.17·sqrt(q/(2n)), about 4.05 for n = 512 and 2.87 for n = 1024, rejecting f whenever it is not invertible modulo q. Check the Gram-Schmidt norm bound γ = max(‖(g, -f)‖, ‖(q·f̄/(f·f̄ + g·ḡ), q·ḡ/(f·f̄ + g·ḡ))‖) and restart if γ > 1.17·sqrt(q).
2. Solve f·G - g·F = q for (F, G), then Babai size-reduce (F, G) against the lattice spanned by (g, -f) and its rotations. This runs to completion in floating point and is what makes signing fast later.
3. Compute h = g·f⁻¹ mod q and publish it.

Key generation is the floating-point heavy step (8.6 ms for Falcon-512 and 27 ms for Falcon-1024 with the reference implementation on an i5-8259U), but it runs once per key.

### Signing

1. Pick a 40-byte random nonce r and map SHAKE256(r ‖ m) to a polynomial c with coefficients uniform in Z_q, using 16-bit chunks and rejection sampling.
2. Compute t = (c, 0)·B⁻¹ in FFT representation using the secret basis, then run fast Fourier sampling: a recursive, FFT-based discrete Gaussian sampler that uses the floating-point Gram-Schmidt orthogonalization of B to draw the coefficients of s = (s₁, s₂) one Gram-Schmidt vector at a time. The result satisfies s₁ + s₂·h ≡ c (mod q) with both parts short, and it is distributed as a discrete Gaussian of standard deviation σ = 165.74 (n = 512) or 168.39 (n = 1024) over the coset of L_h that contains (c, 0).
3. Check ‖(s₁, s₂)‖² ≤ ⌊β²⌋, with ⌊β²⌋ = 34,034,726 for Falcon-512 and 70,265,242 for Falcon-1024. On failure, resample with the same nonce. The bound is 1.1 times the expected Euclidean norm (1.21 times the expected squared norm), so rejections are rare: the specification's own bound puts them below one in ten thousand for Falcon-512 and far lower for Falcon-1024.
4. Output the nonce and a compressed encoding of s₂ only. The verifier recomputes s₁ = c - s₂·h mod q, so half of the vector never leaves the signer.

Verification needs no secret and no floating point: recompute c from the nonce and the message, recompute s₁ with one polynomial multiplication (s₂·h), and accept if and only if the squared norm is within ⌊β²⌋. That is why FN-DSA verification is among the fastest post-quantum verifications available (about 28,000 per second for Falcon-512 and 13,700 for Falcon-1024 with the reference code on the same i5), which suits systems that verify many signatures per second.

## Parameter sets

| Parameter set | NIST security level | n | Public key | Signature (padded) | Secret key |
|---|---|---|---|---|---|
| Falcon-512 (FN-DSA-512) | 1 (~128-bit) | 512 | 897 B | 666 B | 1,281 B |
| Falcon-1024 (FN-DSA-1024) | 5 (~256-bit) | 1024 | 1,793 B | 1,280 B | 2,305 B |

At roughly two-thirds of a kilobyte, Falcon-512 signatures are about five times smaller than [ML-DSA-65](/ml-dsa-dilithium/) signatures. That gap drives most of its appeal: certificate chains, blockchain transactions, and embedded firmware all feel signature size directly.

The sizes are easy to derive. The public key is a header byte plus n 14-bit coefficients of h, that is 1 + 14n/8 bytes. A signature is a header byte, the 40-byte nonce, and a variable-length compressed encoding of s₂, zero-padded to 666 or 1,280 bytes; the compression exploits that the coefficients of s₂ cluster near zero, so small values get short codes. The secret key encodes f, g and F (G is recomputed from the NTRU equation when the key is loaded) and could in principle be shrunk to the 32-byte seed that key generation started from, at the cost of rerunning key generation on every load. The sampler's floating-point Gram-Schmidt basis and its normalization tree are not part of the encoded key, but they are by far the largest piece of the private key state in memory.

The Falcon specification's own concrete estimates (2021, core-SVP cost model) put forgery hardness at about 120 bits classical and 108 bits quantum for Falcon-512 and at 277 / 252 bits for Falcon-1024, with recovering the private key from h estimated at 133 / 121 and 273 / 248 bits. The design assumes a key signs at most 2^64 messages.

## The floating-point problem

The difficulty is signing. Computing the discrete Gaussian over FFT values needs floating-point arithmetic with tight error control, and that arithmetic is hard to keep constant-time across platforms. A timing leak in the sampler can leak the secret key. That risk, more than any cryptographic weakness, is what slowed its standardization. Deployments mitigate with fixed-point samplers, masked implementations, or integer-only samplers such as the byte-wise constant-time sampler, but each option costs engineering effort.

The deeper issue is that the GPV security argument only holds if the signature distribution really is Gaussian. The fast Fourier sampler works with per-level centers and standard deviations computed in double precision; the specification asks for a combined error below 2^-46 to lose no security and measures about 2^-40 in the reference implementation with 53-bit doubles, a gap it argues is harmless. An implementation that uses single precision, rounds more aggressively, or lets a fused multiply-add or an x87 quirk flip one comparison produces a subtly biased sampler. Biased Gaussian samples over a lattice leak the secret basis through their Gram-Schmidt norms, and Fouque, Kirchner, Tibouchi, Wallet and Yu showed how to turn that leakage into key recovery. So the sampler must be both constant-time and distribution-correct, and the second property has to be tested statistically, not just by checking that signatures verify.

Falcon signing is randomized anyway (fresh nonce and sampler randomness), so signatures differ even on a single CPU. Floating point adds a reproducibility issue for testing: even with a fixed RNG seed (known-answer tests), rounding differences across platforms can change output bytes, so test suites must verify rather than compare bytes.

### Where the standard is heading

In September 2026 NIST's FIPS 206 team announced a change of plan on the NIST pqc-forum: the standard plans to specify fixed-point arithmetic for signing (and for key generation as well, though the thread noted floating point could still easily be allowed for key generation). The stated reason is new implementation work, notably a fixed-point Falcon presented at Crypto and Thomas Pornin's RAM-efficient implementation, both from 2026. If that holds, the floating-point sampler described above becomes the reference implementation's detail rather than the standardized one, and implementers should plan for fixed-point signing and verify the sampler's distribution statistically rather than trust the platform's FPU.

## Where it fits

- **Algorand** has used Falcon signatures in its State Proofs since 2022, in production and at scale.
- **Solana**: its two client teams independently converged on Falcon as their post-quantum transaction signature candidate ([details](/post-quantum-development-in-bitcoin-ethereum-and-solana/)).
- Certificate chains and DNSSEC-style systems that pay per byte of signature are natural Falcon territory.
- Constrained devices without a floating-point unit need fixed-point ports, several of which exist for Falcon's reference sampler.

## Further reading

- [Falcon website](https://falcon-sign.info/): the specification, the reference implementation and benchmarks, plus links to Thomas Pornin's constant-time implementations and to the key-recovery paper on Gram-Schmidt norm leakage
- [NIST's post-quantum cryptography project page](https://csrc.nist.gov/projects/post-quantum-cryptography): lists Falcon as selected for ongoing standardization, with no FIPS 206 publication yet
- [NIST's September 2026 announcement of the fixed-point plan for FN-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y/m/a11CmUsuBQAJ), and the implementations it cites: [Toward a Secure Fixed-Point Implementation of the Falcon Signature Scheme](https://eprint.iacr.org/2026/1531) and [A RAM-Efficient Implementation of Falcon](https://eprint.iacr.org/2026/1915)

## Related

- [ML-DSA (Dilithium)](/ml-dsa-dilithium/): the larger, easier-to-implement default
- [SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/): the hash-based fallback
- [Post-Quantum Solutions for Blockchains and Cryptocurrencies](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/)
- [Post-Quantum Algorithms: Why We Need Them and What We Chose](/post-quantum-algorithms-why-and-what/)
