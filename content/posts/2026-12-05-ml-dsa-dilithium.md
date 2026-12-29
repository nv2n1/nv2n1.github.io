---
title: "ML-DSA (Dilithium): The Post-Quantum Lattice Signature Standard"
date: 2026-12-05 08:00:00 +0000
modified: 2026-12-29 13:40:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /ml-dsa-dilithium/
url: /ml-dsa-dilithium/
---

ML-DSA (Module-Lattice Digital Signature Algorithm), standardized as **FIPS 204** in August 2024, is NIST's primary post-quantum signature scheme. It descends from the CRYSTALS-Dilithium submission and is the designated replacement for RSA and ECDSA signatures in TLS certificates, code signing, and document signing as the post-quantum migration proceeds.

## How it works

ML-DSA operates on module lattices: vectors of polynomials with coefficients modulo q = 8,380,417, reduced modulo X^256 + 1. Its security rests on two lattice problems believed hard for classical and quantum computers alike:

- **MLWE** (Module Learning With Errors): recovering the secret from noisy lattice equations, which protects the public key
- **MSIS** (Module Short Integer Solution): finding short lattice vectors, which protects against forgery

Signing uses the Fiat-Shamir-with-aborts construction. The signer derives a challenge from the message, computes a response, and checks that the response satisfies a safety norm. If it does not, the signer retries with a new challenge. The aborted attempts are discarded and never revealed, which is what makes each released signature statistically independent of the secret key. Verification recomputes the challenge from the message and the response, checks that the response is short enough, and uses a short hint in the signature to reconstruct the commitment from a public key that stores only the high-order bits of the vector t = A·s₁ + s₂. No sampling is involved, which keeps verification fast and easy to implement in constant time.

### The algebra

Every value lives in R_q = Z_q[X]/(X^256 + 1), the ring of degree-255 polynomials with 256 integer coefficients modulo q = 2^23 - 2^13 + 1. Vectors of such polynomials form a module over R_q, which is what "module lattice" means. Three properties of q were chosen on purpose:

- q is prime, so Z_q is a field and inverses exist.
- q - 1 = 2^13 · 3 · 11 · 31 is divisible by 2^13, so Z_q contains the 512th roots of unity that the negacyclic Number Theoretic Transform (NTT) needs. FIPS 204 fixes ζ = 1753 as a 512th root of unity. The transform is complete (log₂ 256 = 8 butterfly layers), which is why, unlike ML-KEM, ML-DSA needs no special handling of the last layer.
- The form 2^23 - 2^13 + 1 is a Solinas prime, so reduction modulo q is a few shifts and adds.

A multiplication in R_q costs one forward NTT, 256 pointwise multiplications, and one inverse NTT. Coefficients are 23 bits and products 46 bits, so everything fits in 64-bit integers with no multi-precision arithmetic.

### Key generation, signing, verification

These are the three internal algorithms of FIPS 204 (Algorithms 6, 7 and 8) in the standard's notation. The hash H is SHAKE256; ExpandA uses SHAKE128.

Key generation from a 32-byte seed ξ:

1. (ρ, ρ′, K) ← H(ξ ‖ k ‖ ℓ, 128). ρ seeds the public matrix, ρ′ the secrets, K is the private signing seed.
2. Â ← ExpandA(ρ): a k × ℓ matrix over R_q with pseudorandom coefficients, kept in NTT representation.
3. (s₁, s₂) ← ExpandS(ρ′): s₁ ∈ R_q^ℓ and s₂ ∈ R_q^k with every coefficient in [-η, η].
4. t ← A·s₁ + s₂; (t₁, t₀) ← Power2Round(t): each coefficient is split as t = t₁·2^13 + t₀ with t₀ in (-2^12, 2^12].
5. pk = (ρ, t₁); tr ← H(pk, 64); sk = (ρ, K, tr, s₁, s₂, t₀).

Signing a formatted message M (see the signing modes section for how M is formed):

1. μ ← H(tr ‖ M, 64), the message representative that binds the message to this particular public key.
2. ρ″ ← H(K ‖ rnd ‖ μ, 64): a fresh private seed per signature. rnd is random in hedged mode and all zeros in deterministic mode.
3. Loop with counter κ until a candidate passes every check:
   - y ← ExpandMask(ρ″, κ): coefficients uniform in [-γ₁ + 1, γ₁]
   - w ← A·y; w₁ ← HighBits(w): the commitment, rounded to multiples of 2γ₂
   - c̃ ← H(μ ‖ w1Encode(w₁), λ/4); c ← SampleInBall(c̃): a polynomial with exactly τ coefficients equal to +1 or -1 and the rest 0
   - z ← y + c·s₁; r₀ ← LowBits(w - c·s₂)
   - reject if ‖z‖∞ ≥ γ₁ - β or ‖r₀‖∞ ≥ γ₂ - β
   - h ← MakeHint(-c·t₀, w - c·s₂ + c·t₀); reject if ‖c·t₀‖∞ ≥ γ₂ or h has more than ω ones
   - κ ← κ + ℓ
4. σ = (c̃, z, h).

Verification recomputes Â from ρ, μ from pk and the message, and c from c̃, then computes w′ = A·z - c·t₁·2^13, recovers w₁′ ← UseHint(h, w′), and accepts if and only if ‖z‖∞ < γ₁ - β and H(μ ‖ w1Encode(w₁′), λ/4) = c̃.

### Why the aborts and the hint exist

Two design choices look odd at first and are worth understanding, because they explain most of the parameter table.

**Rejection sampling.** The response z = y + c·s₁ is the only place where the secret s₁ touches the signature. If the signer released every z, the tails of z would depend on s₁, and a lattice attack on a handful of signatures would recover the key. The check ‖z‖∞ < γ₁ - β guarantees that z - c·s₁′ stays inside the sampling range of y for every candidate secret s₁′ and challenge c, because ‖c·s₁′‖∞ ≤ τη = β. The accepted z is therefore distributed independently of the secret, so the released signatures carry no information about s₁, and the number of rejected rounds is key-independent too. The price is the retry loop: FIPS 204 expects 4.25, 5.1 and 3.85 iterations on average for the three parameter sets, and that ratio is the main reason signing costs roughly three to five times as much as verification.

**The hint.** The verifier holds only t₁, the top 10 bits of t, and never sees s₂ or t₀. Its reconstruction is A·z - c·t₁·2^13 = w - c·s₂ + c·t₀, which is close to w but not equal to it, so rounding it to multiples of 2γ₂ can land one step away from the signer's w₁. The hint is a sparse bit vector marking the coefficients where the two roundings disagree (one bit per coefficient, with no direction stored); UseHint checks the sign of r₀ = LowBits(w′) to decide whether to add or subtract 1 there. The bound ω caps how many corrections may be needed, which is what keeps the signature at a fixed length.

## Parameter sets

| Parameter set | NIST security level | Public key | Signature | Private key | Expected loop iterations |
|---|---|---|---|---|---|
| ML-DSA-44 | Category 2 (~128-bit) | 1,312 B | 2,420 B | 2,560 B | 4.25 |
| ML-DSA-65 | Category 3 (~192-bit) | 1,952 B | 3,309 B | 4,032 B | 5.1 |
| ML-DSA-87 | Category 5 (~256-bit) | 2,592 B | 4,627 B | 4,896 B | 3.85 |

Internal parameters for the same three sets:

| Parameter set | (k, ℓ) | η | τ | γ₁ | γ₂ | λ |
|---|---|---|---|---|---|---|
| ML-DSA-44 | (4, 4) | 2 | 39 | 2^17 | (q - 1)/88 | 128 |
| ML-DSA-65 | (6, 5) | 4 | 49 | 2^19 | (q - 1)/32 | 192 |
| ML-DSA-87 | (8, 7) | 2 | 60 | 2^19 | (q - 1)/32 | 256 |

ML-DSA-65 is the common default and pairs with ML-KEM-768, the key encapsulation mechanism already deployed in TLS.

The sizes follow directly from the parameters, which makes them easy to sanity check:

- Public key: 32 bytes (ρ) plus k polynomials of 256 coefficients at 10 bits each (t₁), that is 32 + 320k.
- Signature: λ/4 bytes (c̃) plus ℓ polynomials at 1 + log₂(γ₁) bits per coefficient (z) plus ω + k bytes for the hint, zero-padded to its maximum. FIPS 204 signatures have a fixed length per parameter set.
- Private key: ρ, K and tr (128 bytes together) plus s₁, s₂ and t₀. An implementation may store only the 32-byte seed ξ and regenerate the rest when the key is loaded.

Two more quantities are fixed by the table. β = τη is the largest possible ‖c·s₁‖∞, and γ₂ = (q - 1)/88 for ML-DSA-44 but (q - 1)/32 for the two larger sets, which is why ML-DSA-44 packs w₁ into 6 bits per coefficient and the others into 4. FIPS 204 Table 1 sets the collision strength λ of c̃ to 128, 192 and 256 bits (so c̃ is λ/4 = 32, 48 and 64 bytes); the expanded challenge polynomial c itself carries about 192, 225 and 257 bits of entropy (log₂(C(256, τ)·2^τ)).

## Performance

All ML-DSA arithmetic is integer-only polynomial multiplication via the Number Theoretic Transform. There is no floating point and no discrete Gaussian sampling, which makes implementations straightforward to harden against timing side channels. That is the main reason NIST selected it as the default signature: [FN-DSA (Falcon)](/falcon-fn-dsa/) produces smaller signatures but is considerably harder to implement securely. Key generation, signing, and verification all complete in tens to hundreds of microseconds on commodity CPUs, and the 1,952-byte public key of ML-DSA-65 fits comfortably in an X.509 certificate.

As a concrete data point, the Dilithium team's 2021 benchmarks on one Skylake core gave, for the ML-DSA-65 parameters, 256k cycles for key generation, 529k cycles for signing and 179k cycles for verification with the AVX2 implementation, and 544k / 2,349k / 522k cycles with the portable C reference. At 3 GHz that is roughly 0.06 to 0.17 ms for verification and 0.18 to 0.8 ms for signing. Expect signing to cost roughly 3 to 5 times verification depending on the implementation (3:1 for the AVX2 numbers above, 4.5:1 for the portable C reference): each rejection-loop iteration is cheaper than a full verification because Â, μ and the NTTs of s₁, s₂ and t₀ are computed once outside the loop.

## Signing modes

ML-DSA defines two signing modes. Deterministic signing derives the entire computation from the key and the message, so the same message always yields the same signature. Hedged signing also mixes in fresh randomness, which keeps the scheme safe if the random source is weak and guards against the fault attacks that purely deterministic signing invites. Implementations such as OpenSSL 3.5 default to the hedged mode; both are standardized and interoperable on the verification side.

In FIPS 204 terms the difference is exactly one input: rnd, the 32-byte value hashed into ρ″. Hedged signing takes it from a random bit generator, deterministic signing sets it to all zeros, and the standard makes hedged the default with deterministic as the optional variant. A passive attacker cannot tell the two modes apart from the signatures, but an active one can: with a deterministic signer, a fault that perturbs one loop iteration and lets the attacker obtain a second signature on the same message yields two related samples of y, which is the lattice analogue of ECDSA nonce reuse. Fresh rnd breaks that relation.

FIPS 204 also fixes what gets hashed into μ:

- Pure ML-DSA formats the message as M = 00 ‖ len(ctx) ‖ ctx ‖ msg, where ctx is an optional context string of at most 255 bytes. This is the recommended mode for general use.
- HashML-DSA, the pre-hash variant, hashes the message first with PH, formats it with the prefix 01, and targets hardware tokens that should not stream a large payload through twice.

FIPS 204 also allows μ to be computed outside the signing module ("external μ") and passed directly to ML-DSA.Sign_internal, which produces byte-identical signatures that verify normally; HSMs and KMSs commonly expose this interface.

## Security

The public key is an MLWE sample: t = A·s₁ + s₂ is indistinguishable from random unless the Module-LWE problem is easy. Unforgeability reduces to MSIS: a forger who produces a valid (c̃, z, h) for a new message either finds a collision in the hash that produces c̃ or exhibits a short vector in the module lattice, and either outcome solves a problem believed hard for quantum as well as classical computers. The proof runs in the quantum random oracle model, since c̃ comes from hashing, and it delivers strong unforgeability: no signature on a new message, and no second signature on a message that was already signed.

The NIST categories are comparative rather than bit counts. Category 2 means the scheme is at least as hard as a collision search on SHA-256, Category 3 as hard as AES-192 key search, and Category 5 as hard as AES-256 key search. The concrete estimates behind those categories come from the best known lattice attacks (BKZ with the core-SVP cost model), which is why the larger parameter sets grow k and ℓ rather than q.

## Implementation notes

- Nothing in ML-DSA needs data-dependent branches or table lookups on secrets. Keep the NTT, the sparse multiplication by c, and the norm checks branchless. The rejection test is the only secret-dependent decision, and it is designed to be key-independent, but implementations still compute it with constant-time masks so that the comparison itself does not leak.
- Expanding ρ into A is the same work in key generation, signing and verification, and A is the largest object in the scheme (k·ℓ polynomials: 16 for ML-DSA-44 and 56 for ML-DSA-87). A verifier that checks many signatures from one signer should cache Â.
- A signer may cap the number of loop iterations. FIPS 204 requires that if the cap is hit, the function returns an error and destroys the partial results; it must never output a signature that failed the checks.
- Verification must reject any signature or public key whose length differs from the parameter set's exact length, and must reject a hint encoding with more than ω ones.

## Adoption

- OpenSSL 3.5, liboqs, BoringSSL, and major cloud KMS and HSM products ship ML-DSA.
- Bitcoin's BIP-360 names ML-DSA as a candidate signature for quantum-resistant outputs; Ethereum's protocol debates have leaned toward hash-based options instead (see the [blockchain PQC overview](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/)).

## Further reading

- [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final): the standard, with pseudocode for every sub-algorithm
- [CRYSTALS-Dilithium: Digital Signatures from Module Lattices](https://eprint.iacr.org/2017/633): the design paper with the security proof and the parameter analysis
- [Fiat-Shamir with Aborts: Applications to Lattice and Factoring-Based Signatures](https://doi.org/10.1007/978-3-642-10366-7_35): Lyubashevsky's ASIACRYPT 2009 paper that introduced the rejection sampling technique
- [pq-crystals.org/dilithium](https://pq-crystals.org/dilithium/): reference implementations and benchmarks

## Related

- [FN-DSA (Falcon)](/falcon-fn-dsa/): the compact lattice alternative, and why it is harder to implement
- [SLH-DSA (SPHINCS+)](/slh-dsa-sphincs-plus/): the hash-based fallback with the most conservative assumptions
- [Post-Quantum Algorithms: Why We Need Them and What We Chose](/post-quantum-algorithms-why-and-what/)
- [Post-Quantum Solutions for Blockchains and Cryptocurrencies](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/)
