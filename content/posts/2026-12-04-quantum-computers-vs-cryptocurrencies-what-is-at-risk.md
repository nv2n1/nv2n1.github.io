---
title: "Quantum Computers vs. Cryptocurrencies: What Is at Risk"
date: 2026-12-04 13:00:00 +0000
modified: 2026-12-12 12:00:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [blockchain-fundamentals]
description: "Quantum risk to Bitcoin, Ethereum, and Solana, and why migrating to NIST Post-Quantum Cryptography (FIPS 204 & 205) runs through enterprise HSM readiness and FIPS 140-3 custody compliance."
canonical: /quantum-computers-vs-cryptocurrencies-what-is-at-risk/
url: /quantum-computers-vs-cryptocurrencies-what-is-at-risk/
---

What quantum computers put at risk in Bitcoin, Ethereum, and Solana today, and why the migration to NIST Post-Quantum Cryptography (FIPS 204 & 205) runs through [enterprise HSM readiness and FIPS 140-3 custody compliance](/post-quantum-crypto-blockchain-survey-by-market-cap/#the-hardware-layer-pq-keys-are-already-living-in-hsms) before it reaches anyone's wallet.

**On this page:** [What breaks](#what-breaks) · [How much is exposed](#how-much-is-exposed) · [The attack scenarios](#the-attack-scenarios) · [Why this is harder than the TLS migration](#why-this-is-harder-than-the-tls-migration)

In the [previous post](/post-quantum-algorithms-why-and-what/) I covered why post-quantum cryptography (PQC) exists and which algorithms NIST standardized. Blockchains deserve their own treatment because they are arguably the most exposed systems on the internet. The keys protecting them end up on a public ledger, the assets are bearer instruments, and there is no bank to reverse a theft. This post walks through exactly what breaks, how much is exposed, and why migrating a blockchain is harder than migrating TLS.

## What breaks

Blockchains use two kinds of cryptography, and only one is in real danger:

**Signatures are broken by [Shor's algorithm](/post-quantum-algorithms-why-and-what/).** Nearly every chain signs with elliptic-curve signatures: ECDSA on secp256k1 for transactions on Bitcoin and Ethereum, Ed25519 for Solana and most newer layer-1 chains, and BLS12-381 for Ethereum's consensus and Solana's Alpenglow certificates. All of them rely on the elliptic-curve discrete logarithm, which Shor's algorithm solves efficiently on a large quantum computer. A quantum attacker who knows a public key can derive the private key and sign transfers at will.

**Hashes survive.** [SHA-256](/cryptographic-hash-101/), Keccak-256, and RIPEMD-160 only face Grover's algorithm, a quadratic speedup that doubling output sizes neutralizes. [Proof of work (PoW)](/proof-of-work-pow-101/) is safe for the same reason: a quantum miner gets a square-root advantage at best, and difficulty retargeting absorbs it. It is not the weak point of Bitcoin.

The asymmetry matters because most blockchain addresses are hashes of public keys. That hash layer is what shields coins today. It protects an address's public key until the first transaction from that address, at which point the public key is revealed and recorded forever. After that, the coins are protected by elliptic-curve signatures alone: the exact thing a quantum computer defeats.

## How much is exposed

Exposure depends on address design, and the three largest chains sit at very different points:

- **Bitcoin**: [legacy pay-to-public-key outputs](/understanding-bitcoin-transaction-structure-legacy-and-witness-versions/) (the format used in Satoshi's era) and Taproot outputs embed the public key directly, so those coins are exposed even at rest, while reused addresses expose the key on first spend. Per [Glassnode's measurement](https://research.glassnode.com/measuring-bitcoins-quantum-exposed-supply), roughly 6.04 million BTC, about 30% of issued supply, is exposed at rest. Estimates from other analysts cluster in the 6 to 7 million range. Around 1.7 million of that is dormant Satoshi-era coins with no owner to move them.
- **Ethereum**: an address is the last 20 bytes of a Keccak hash of the public key, so keys are hidden until an account sends its first transaction. Analysis in the [Quantum Horizon paper](https://arxiv.org/pdf/2606.14484) puts 50 to 65% of ETH in accounts that have sent transactions, which means their keys are exposed. The Ethereum Foundation estimates the truly dormant, unmigratable share at around 0.1%.
- **Solana**: the address *is* the Ed25519 public key. Every account's key is public from the moment the account is created, so effectively all user-controlled SOL is exposed at rest by design.

## The attack scenarios

**The sweep attack.** This is the scenario chain developers worry about most: a quantum attacker picks exposed addresses, derives their private keys, and signs transfers before the real owners can react. The window is roughly the time between a transaction entering the mempool and reaching finality, minutes to an hour on Bitcoin. Published estimates put the hardware requirement in context: Webber et al. (2022) put secp256k1 at around 317 million physical qubits for an hour-long window, or about 1.9 billion for 10 minutes; Google's March 2026 analysis estimated roughly 1,200 logical qubits to break 256-bit elliptic curve keys. Today's machines run thousands of noisy physical qubits, and IBM's roadmap targets around 200 logical qubits by 2029. For a sense of where hardware actually stands, Project Eleven awarded its 1 BTC Q-Day Prize in April 2026 for breaking a 15-bit toy elliptic curve key on real IBM quantum hardware. The gap is enormous, but it is measurable and closing.

**Consensus attacks.** On [proof-of-stake](/proof-of-stake-pos-101/) chains, signatures also authenticate validators. A quantum attacker could forge BLS attestations on Ethereum or Ed25519 votes on Solana to attempt double-finality or censorship. This threatens the network itself, not just individual balances.

**Market panic.** A credible, dated prediction that exposed coins are about to become stealable would move markets well before any machine exists. Chains cannot soft-fork away a market's reaction to the news.

**The dormant-coin problem.** Around 1 million BTC sits in addresses attributed to Satoshi himself, plus millions more in lost wallets. No owner will ever migrate them. Once quantum hardware catches up, those coins become a target: either they get swept (a massive supply shock, and proof that quantum theft works), or a fork debates burning or confiscating them, which is its own governance crisis. Ethereum faces the same question at smaller scale.

## Why this is harder than the TLS migration

The web's PQC transition is proceeding through centralized coordination: browsers ship hybrid key exchange, CAs reissue certificates, and everyone updates libraries. Blockchains have none of those levers:

1. **No upgrade authority.** Every change goes through a soft fork or hard fork that needs broad consensus among developers, miners or validators, node operators, and wallet vendors.
2. **Exposure is permanent.** Even after a chain adopts PQC addresses, every historical public key stays on-chain forever. Old coins must be actively moved to new address types or they remain vulnerable.
3. **The custody stack is not ready.** Hardware wallets and HSMs barely support PQC signatures today, and chains standardized on specific curves have deep tooling assumptions built around them.

NIST plans to deprecate ECDSA by 2030 and disallow it by 2035. The Ethereum Foundation has set a December 2029 target for quantum resistance across its layers. Those clocks give the industry a concrete deadline that did not exist a few years ago.

The [next post](/post-quantum-solutions-for-blockchains-and-cryptocurrencies/) covers the solution space: which PQC algorithms fit chain constraints, and the migration playbooks chains are using. [The one after that](/post-quantum-development-in-bitcoin-ethereum-and-solana/) looks at where Bitcoin, Ethereum, and Solana actually stand as of December 2026.
