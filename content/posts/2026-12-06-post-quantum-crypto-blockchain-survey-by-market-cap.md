---
title: "Post-Quantum Crypto, Ordered by Market Cap: Where Every Major Blockchain Stands"
date: 2026-12-06 12:00:00 +0000
modified: 2026-12-12 12:00:00 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [blockchain-fundamentals]
description: "Blockchain quantum risk ranked by market cap: NIST Post-Quantum Cryptography (FIPS 204 & 205) adoption, enterprise HSM readiness, and FIPS 140-3 custody compliance."
canonical: /post-quantum-crypto-blockchain-survey-by-market-cap/
url: /post-quantum-crypto-blockchain-survey-by-market-cap/
---

This survey ranks blockchains by market cap and checks which ones actually implement NIST Post-Quantum Cryptography (FIPS 204 & 205), how far enterprise HSM readiness and FIPS 140-3 custody compliance have come, and what both mean for the institutions that have to hold the keys.

**On this page:** [How to read the threat](#how-to-read-the-threat) · [The main table](#the-main-table) · [Enterprise HSM readiness and FIPS 140-3](#the-hardware-layer-pq-keys-are-already-living-in-hsms) · [What to watch in 2027](#what-to-watch-in-2027)

The November 2026 crash was blamed on many things: ETF outflows, Strategy's MSCI exit, forced liquidations. Running alongside all of them was a quantum narrative, and it had fresh fuel. A March 2026 Google Quantum AI paper ([research summary](https://research.google/blog/safeguarding-cryptocurrency-by-disclosing-quantum-vulnerabilities-responsibly/)) estimated that breaking 256-bit elliptic curve cryptography could require roughly 1,200 logical qubits, about 20x fewer than earlier estimates (as summarized on [Ethereum's own roadmap page](https://ethereum.org/roadmap/security/quantum-resistance/)), and on December 2 the NSA, CISA, and the Office of the National Cyber Director told national security system operators to accelerate their post-quantum migration (see our [QRL deep research](/qrl-quantum-resistant-ledger-deep-research/) for the details and market reaction). Neither development means a quantum computer can break a blockchain today. Whether the quantum story *caused* meaningful selling or merely amplified a risk-off month is unknowable from price data alone; what is observable is that "quantum resistant" became an investable category overnight.

So which networks can actually survive Shor's algorithm, and which are trading on the label? Sorted by market cap rather than by press release, the picture is clearer.

## How to read the threat

Two different attacks get conflated in the headlines, and they deserve separating.

**Shor's algorithm breaks signatures.** [ECDSA](/ecdsa-elliptic-curve-digital-signature-algorithm/) and Schnorr, the schemes Bitcoin, Ethereum, and most major chains use for transaction authorization, fall to a sufficiently large fault-tolerant quantum computer ([Ed25519](/ed25519-high-speed-eddsa-signatures/) is in the same family). The precise exposure is funds at addresses whose public keys are *already public*: old pay-to-public-key outputs and reused addresses. Estimates circulating in recent coverage put this at around 7M BTC, though the figure sweeps in Satoshi-era coins that are arguably lost either way, so treat it as an upper bound.

**Grover's algorithm only dents hashes.** SHA-256 and friends lose at most a quadratic factor, absorbable by doubling digest lengths. Mining and address hashing face no near-term quantum emergency. Commentary lumping "SHA-256 will fall" together with "ECDSA will fall" overstates the case.

For the replacement schemes, NIST standardized ML-DSA (lattice, [FIPS 204](/ml-dsa-dilithium/)), SLH-DSA (hash-based, [FIPS 205](/slh-dsa-sphincs-plus/)), and is standardizing Falcon as FN-DSA ([overview](/falcon-fn-dsa/)). Hash-based one-time schemes like [Winternitz OTS](/winternitz-one-time-signatures-wots-plus/) and [XMSS](/xmss-stateful-hash-based-signatures/) predate the NIST process and are what several chains actually shipped.

## Scope and method

This survey covers blockchain networks only. Stablecoins, wrapped and pegged assets, exchange tokens, and tokenized funds (which is why ranks 2, 4, 8 and friends are missing) are excluded: their quantum exposure lives on the chains and custodians underneath them, not in their own signature schemes. A chain counts as "PQC-protected" only when *moving funds requires* a post-quantum signature, or when a user can opt into one today. Tiers, strongest to weakest:

1. **PQ-native**: post-quantum signatures from genesis, no elliptic-curve legacy
2. **PQ accounts live**: users can hold and move funds behind NIST-standard PQ signatures on mainnet
3. **Opt-in PQ live**: a usable vault or account type exists on mainnet, but it is not the default
4. **Testing**: testnets, devnets, or research implementations with a target date
5. **Proposal/draft**: written, merged into governance repos, not activated
6. **Roadmap only**: announcements and BEPs with no running code
7. **No public plan found**: nothing concrete surfaced in this survey

One caveat the table cannot show: in every case where user accounts are PQ-protected, *consensus-layer keys are still classical* (Algorand validators sign with Ed25519, NEAR validators likewise, Solana's consensus swap is a pending proposal). Consensus compromise and fund theft are different failures, but a survey that counts user accounts while ignoring validator keys flatters every chain in it.

## The main table

| # | Chain | Market cap | Tier | Scheme | Concrete next step |
|---|---|---|---|---|---|
| 1 | Bitcoin | $887B | 5. Draft | TBD (hash-based) | BIP-360 signature scheme drafts reportedly due end of Jan 2027 (per [GetBlock survey](https://getblock.io/blog/quantum-resistant-blockchains/)) |
| 3 | Ethereum | $171B | 4. Testing | leanXMSS/leanSPHINCS | PQ infra milestones targeted ~2029; [roadmap](https://ethereum.org/roadmap/security/quantum-resistance/) |
| 5 | BNB Chain | $58B | 6. Roadmap | ML-DSA-44 (tested) | BEP-713 testnet work from Jan 2027 (per GetBlock) |
| 6 | XRP Ledger | $47B | 6. Roadmap | ML-DSA (PoC) | Native PQ amendment targeted 2028 (per GetBlock) |
| 7 | Solana | $35B | 3. Opt-in live | Winternitz vault; SLH-DSA planned | Recovery keys by Mar 31, 2027; [foundation announcement](https://solana.com/news/solana-is-going-post-quantum) |
| 9 | TRON | $25B | 7. None found | | |
| 10 | Hyperliquid | $14B | 6. Roadmap | Not named | Technical proposal Q1 2027 (per GetBlock) |
| 11 | Zcash | $14B | 5. Proposal | WOTS (transparent pool only) | Opcodes expected Jan 2027 (per GetBlock); see note below |
| 13 | Dogecoin | $7.2B | 7. None found | | Inherits Bitcoin-style exposed-key risk |
| 17 | Monero | $5.4B | 7. None shipped | | Long-running community debate on PQ migration; no protocol change surfaced in this survey |
| 19 | Cardano | $4.6B | 7. None found | | |
| 21 | Stellar | $4.1B | 7. None found | | |
| 22 | NEAR | $3.7B | 2. PQ accounts live | ML-DSA-65 ([NEP-0645](https://github.com/near/NEPs/blob/master/neps/nep-0645.md)) | Validators still classical, no date |
| 23 | Bitcoin Cash | $3.4B | 7. None found | | |
| 28 | Litecoin | $2.6B | 7. None found | | |
| 30 | Avalanche | $2.4B | 6. Roadmap | Smart-wallet signing plans | No dates |
| 32 | Sui | $2.4B | 4. Testing | ML-DSA-65 + SLH-DSA vaults | Mainnet accounts targeted Q1 2027 |
| 35 | Gram (TON) | $2.2B | 7. None found | | |
| 37 | Hedera | $2.2B | 6. Roadmap | Dilithium in SEALSQ hardware | Node-level chip integration |
| 57 | Algorand | $1.2B | 2. PQ accounts live | Falcon-1024 ([algorand.co](https://algorand.co/technology/post-quantum)) | Consensus still Ed25519 + EC VRF; resilience target end 2027 |
| 79 | Polygon | $0.65B | 4. Testing | ML-DSA-65, SLH-DSA | Devnet since Dec 3; mainnet hard fork next |
| 87 | Starknet | $0.55B | 3. Opt-in live | STARK proofs, Falcon-512 | End-to-end PQ target 2027; settles via classical Ethereum |
| 92 | Injective | $0.52B | 6. Roadmap | NIST lattice | In development, no dates |
| 107 | Filecoin | $0.33B | 6. Roadmap | ML-DSA-65 + leanSPHINCS/leanXMSS under evaluation | PQ accounts and hybrid block signatures targeted early 2027 ([plan](https://filecoin.io/blog/filecoins-plan-for-quantum-safety), [FIP #1333](https://github.com/filecoin-project/FIPs/discussions/1333)) |
| 116 | Aptos | $0.30B | 5. Approved, awaiting activation | SLH-DSA-SHA2-128s (AIP-137) | Governance activation pending |
| 184 | IOTA | $131M | 6. Roadmap | Classical today; PQ migration planned | See note below |
| 186 | QRL | $130M | 1. PQ-native | XMSS ([ML-DSA-87 in QRL 2.0](/qrl-quantum-resistant-ledger-deep-research/)) | Zond smart-contract chain on testnet, mainnet gated on audits |
| 258 | Nervos | $80M | 3. Opt-in live | SPHINCS+ | Quantum Purse wallets; lock-script agility |
| 510 | QANplatform | $29M | 1. PQ-native | Lattice-based | * |
| 709 | Abelian | $19M | 1. PQ-native | Lattice-based, privacy | * |
| 1639 | Cellframe | $3.5M | 1. PQ-native | Dilithium/Falcon claims | * |

\* No dated milestone announced; that is the nature of PQ-native chains, whose baseline already is the destination.

**Zcash note**: the WOTS proposal covers transparent payments only. Shielded pools (Sapling, Orchard) never expose public keys on-chain, so their quantum exposure profile is fundamentally different from transparent UTXOs. Proving-system assumptions are a separate, non-Shor question.

**IOTA note**: the only major chain that has *walked away* from hash-based signatures. It launched with WOTS+ in 2017, then removed them in the Chrysalis upgrade for usability and key-reuse reasons. Its current migration planning is worth watching precisely because it has already lived the tradeoff the rest of the industry is about to face: PQ signatures are big, stateful, and awkward.

**Filecoin note**: exposure goes beyond user accounts. Storage proofs (PoRep/PoSt) rely on Groth16 SNARKs over BLS12-381, and block signatures and the drand beacon use BLS. The plan replaces these with hash-based proofs and leader election for new sectors in late 2027. Node key exchange in Lotus and Forest is already hybrid X25519 + ML-KEM-768.

## What the sorting shows

**The pattern is path dependence, not a clean correlation.** No top-2 chain offers PQ signatures today, while several sub-$1B chains do. But Ethereum sits at Tier 4 with the most elaborate research program in the industry, ahead of TRON, Cardano, and Stellar, which have published nothing. The driver is legacy weight: big chains hold the most exposed value and change their signature schemes through the slowest governance processes on earth. Small chains can move fastest precisely because they have little legacy exposure; large chains move slowest because they have the most. Each chose its speed by choosing its size, years ago.

**Offered is not protected.** Chains offering *any* user-facing PQ option today (Solana's vault, Algorand, NEAR, Starknet, Nervos) sum to roughly $40B of the ~$1.3T tracked here, about 3%. But that 3% measures where a PQ option *exists*, not where funds actually sit behind one. The Winternitz vaults hold an amount Solana does not publish; Falcon and ML-DSA accounts are weeks old. The share of real value already PQ-protected is far smaller and, for most chains, not publicly measurable at all.

**The narrative premium is visible but noisy.** In the December 3-6 window, the PQC labels ripped while Bitcoin sat near $44K: Starknet +73% in 24 hours, Nervos +50%, Algorand +26%, QANplatform +22%, Cellframe +22% (December 6 snapshot). Algorand printed its all-time low on November 21, nine days earlier. Two cautions before calling this a quantum repricing: small-cap illiquidity produces 50% moves on any story, and the flagship PQ-native asset does not confirm the pattern (QRL, up 104% over the seven days to December 3, was roughly flat by this snapshot; see our [market analysis](/qrl-quantum-resistant-ledger-deep-research/)). This is consistent with a narrative rotation into a category, not yet a durable repricing of it, and the category label is loose: Starknet trades as quantum-resistant while its settlement layer is classical Ethereum.

**Drafts are not defenses.** Bitcoin's BIP-360 defines a PQ output type and was merged into the BIPs repository in February 2026 ([bip-0360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki)). Note what that merge is: a tracking step in a proposals repository, not consensus approval, and no client has signaled activation. BIP-361 ([bip-0361](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki)) *proposes* a sunset for legacy ECDSA/Schnorr signatures, which is the actually hard part: it asks every holder of exposed-key coins to move voluntarily before an incentive to steal them exists. A draft output type protects no one until coins move into it. Ethereum is the mirror image: four named vulnerable areas (EOA account signatures, BLS validator signatures, KZG data-availability commitments, rollup ZK-proof systems, per Vitalik's [February 2026 roadmap](https://x.com/VitalikButerin/status/2027075026378543132)), weekly post-quantum devnets with 10+ client teams, and a draft aggregation EIP ([EIP-8288](https://eips.ethereum.org/EIPS/eip-8288), which folds leanSPHINCS signatures and STARK proofs into one recursive proof per block) with no timeline. The target for core PQ infrastructure remains ~2029. Solana is the outlier among majors: an opt-in [Winternitz](/winternitz-one-time-signatures-wots-plus/) vault you can use today and a dated deadline, March 31, 2027, for recovery keys, with a hash-based consensus replacement (Anza researchers' Quantumglow proposal) sketched for later.

## The hardware layer: PQ keys are already living in HSMs

Chain migrations get the headlines, but for custodians, exchanges, and staking operators the constraint sits one layer down: keys live in hardware security modules, and a chain whose PQ keys cannot be generated and used inside a certified HSM is a chain that institutions cannot hold at scale. That layer is further along than the chains themselves.

SecuroSys's Primus HSM and CloudHSM make a good worked example, because their firmware 3.x algorithm list ([docs](https://docs.securosys.com/primus-hsm/Overview/algorithms_and_functions/v3.x/)) covers most of the scheme matrix this survey described, with FIPS 140-3 validation certificates attached:

| Scheme (who uses it, per the table above) | Primus HSM 3.x support | FIPS 140-3 status |
|---|---|---|
| ML-DSA-44/65/87 (NEAR accounts; Sui testnet; QRL 2.0; BNB tests) | Key generation, deterministic and randomized signing, verification; HashML-DSA variants since firmware 3.2.9 | Approved, CAVP certificate #A6130 |
| SLH-DSA, all 12 SHA2/SHAKE parameter sets (Solana's planned recovery keys; Aptos AIP-137; Polygon devnet) | Full support; HashSLH-DSA variants since 3.2.9 | Approved, certificate #A6131 |
| ML-KEM-512/768/1024 (key encapsulation; no chain accounts use it yet) | Full support | Approved, certificate #A6129 |
| XMSS, six SHA2/SHAKE parameter sets (QRL's genesis scheme) | Key generation, signing, verification | Allowed in FIPS mode, not NIST-approved (stateful key management) |
| HSS-LMS (SP 800-208 sibling of XMSS) | Supported | FIPS-approved, restricted in Common Criteria mode |
| Falcon (Algorand's Falcon-1024 accounts) | **Not in the 3.x list** | None yet |
| Winternitz OTS (Solana's opt-in vault) | Not listed; the vault construction is deliberately client-side | n/a |

The same firmware also carries the blockchain primitives institutions use today: secp256k1 Schnorr per BIP-340 plus Taproot key tweaking per BIP-341, BLS12-381 signing for Ethereum validators, and SLIP-10/BIP-32 hierarchical derivation, alongside an integration catalog aimed squarely at crypto custody (Fireblocks, DFNS, the Canton Network wallet gateway). Other HSM vendors (Thales Luna, Utimaco, Entrust) are shipping post-quantum support on similar timelines; SecuroSys is simply the example that publishes its full matrix.

Read the gaps, not the checklist. Three observations stand out. First, Falcon's absence means the one live large-scale Falcon deployment (Algorand accounts) cannot yet be hardware-custodied on Primus; expect FN-DSA validations to be the next hardware milestone worth watching. Second, the stateful schemes sit in awkward half-approved states: XMSS and HSS-LMS are supported, but each fails one certification track or the other, reflecting lingering standards-body discomfort with state management, which is ironic given that monotone key-state tracking is exactly what hardware is good at. Third, and most limiting: all of this protects keys only for holders who actually put their keys in an HSM. That means institutions. Hardware readiness is the precondition for the institutional migration leg; it says nothing about self-custody wallets and the long tail of individual holders, who will migrate only when chain client software and consumer wallets make it default-easy.

## What to watch in 2027

- **January**: Bitcoin BIP-360 signature scheme drafts; Zcash WOTS opcodes; BNB testnet work starts
- **Q1**: Sui mainnet PQ accounts; Hyperliquid technical proposal; Ethereum's Hegotá upgrade decision on EIP-8141 account abstraction, the mechanism that would let each user migrate without a protocol-wide fork
- **March 31**: Solana's recovery-keys deadline, the first hard-dated, user-facing PQ milestone on a top-10 chain
- **Hardware**: whether Falcon/FN-DSA reaches validated HSM firmware, closing the Algorand custody gap, and which HSM vendors add PQ signatures to their standard (non-licensed) tiers
- **Ongoing**: whether Google's 1,200-logical-qubit estimate keeps falling, and whether any lab crosses the hundreds-of-logical-qubits line

## The takeaway

Roughly 3% of tracked market cap belongs to chains that offer any post-quantum option to users today, and the fraction of actual funds sitting behind PQ signatures is smaller still, because every one of those options is weeks or months old and opt-in. The rest of the industry's value depends on migrations that are drafted, dated, or entirely unspecified. That gap between exposure and preparation, not the quantum hardware itself, is the real story of this cycle's quantum panic. The hardware is a question for the late 2020s. The migration is a question for now.

*Corrections welcome. Caps and percentages move; statuses were current as of December 6, 2026. Primary sources: [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki), [BIP-361](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki), [Ethereum PQ roadmap](https://ethereum.org/roadmap/security/quantum-resistance/), [Solana announcement](https://solana.com/news/solana-is-going-post-quantum), [NEAR NEP-0645](https://github.com/near/NEPs/blob/master/neps/nep-0645.md), [Algorand](https://algorand.co/technology/post-quantum), [NSA/CISA/ONCD advisory](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), [Google Quantum AI](https://research.google/blog/safeguarding-cryptocurrency-by-disclosing-quantum-vulnerabilities-responsibly/). Network statuses for chains we could not verify against primary sources follow the [GetBlock survey of December 4](https://getblock.io/blog/quantum-resistant-blockchains/) and are marked "per GetBlock" in the table.*
