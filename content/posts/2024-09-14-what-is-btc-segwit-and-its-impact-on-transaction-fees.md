---
title: "Bitcoin SegWit: How It Reduces Transaction Fees"
date: 2024-09-14 07:40:21 +0000
modified: 2026-05-17 15:38:34 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptocurrency-trading]
canonical: /what-is-btc-segwit-and-its-impact-on-transaction-fees/
url: /what-is-btc-segwit-and-its-impact-on-transaction-fees/
---

Segregated Witness (SegWit) is a [Bitcoin](/bitcoin-101/) protocol upgrade activated in August 2017 that restructured how transaction data is encoded and validated. It’s foundational to modern Bitcoin usage and essential for understanding current fee dynamics and layer 2 scaling.

## How SegWit Works

Bitcoin transactions contain two main components: the transaction structure itself and the cryptographic signatures (witness data) proving you authorized the spend. Originally, signatures occupied roughly 60-65% of transaction data size.

SegWit separates witness data into a distinct section outside the main transaction body. This didn’t change Bitcoin’s 1 MB block limit for base transaction data, but it allows signature data to be stored and counted separately. The result: approximately 4 MB of effective block capacity when accounting for witness data. The resulting layout is described in [Bitcoin Transaction Formats: Legacy vs. SegWit Explained](/understanding-bitcoin-transaction-structure-legacy-and-witness-versions/).

From a user perspective, this is invisible. The separation happens at the protocol level. What matters is the practical outcome: SegWit transactions use less block weight per transaction and therefore cost less in fees at the same feerate.

## Concrete Fee Impact

A typical P2PKH transaction with 2 inputs and 2 outputs occupies about 374 vbytes, while the equivalent P2WPKH transaction occupies about 210 vbytes, so it costs roughly 40% less at the same feerate. At 20 sat/vB that is about 7,480 sat versus about 4,200 sat, and the gap widens for multi-input spends.

The fee reduction scales with transaction complexity. A single-input, single-output transaction drops from 192 bytes (P2PKH) to about 111 vbytes (P2WPKH), a saving of about 42%. Multi-signature transactions save 40%+.

## Transaction Malleability Fix

Before SegWit, the transaction ID (txid), the [hash](/cryptographic-hash-101/) of the transaction, could be altered before confirmation by changing the scriptSig, for example by re-encoding a signature's DER form, without invalidating the transaction. This broke downstream protocols relying on predictable transaction IDs: specifically, it made payment channels impossible to build safely. SegWit fixed this by moving mutable data outside the txid calculation, enabling the entire Lightning Network ecosystem.

## Current Address Formats

Bitcoin uses four common address formats:

- **Legacy (P2PKH)**: Start with `1`, original format, largest transaction size
- **Nested SegWit (P2SH-P2WPKH)**: Start with `3`, backward compatible, medium transaction size
- **Native SegWit (P2WPKH)**: Start with `bc1q`, smallest transaction size, best fees
- **Taproot (P2TR)**: Start with `bc1p`, added in 2021, most efficient for complex scripts

By 2026, over 80% of Bitcoin transactions use SegWit or Taproot. Legacy addresses remain functional but are economically irrational for new wallets. Any wallet not defaulting to native SegWit or Taproot is outdated.

## SegWit and Layer 2 Applications

The transaction malleability fix enabled trustless layer 2 protocols:

- **Lightning Network**: Payment channels require confirmed transaction IDs. SegWit made this possible, and Lightning now carries routine off-chain payments on top of Bitcoin.
- **Ordinals and Inscriptions**: Users encode arbitrary data in the witness section. While not SegWit’s intended purpose, this application demonstrated the upgrade’s flexibility.
- **Sidechains and Statecoins**: Advanced protocols building on Bitcoin’s security layer depend on SegWit’s txid stability.

## Adoption Metrics

SegWit adoption accelerated after 2021 when Taproot launched, which builds on SegWit’s infrastructure. Current on-chain data confirms that more than 80% of transactions use SegWit or Taproot. Major exchanges and custodians completed SegWit support years ago. If your wallet still generates legacy addresses by default, it’s a red flag.

## Migration Considerations

If you’re holding coins in legacy addresses, they remain secure: SegWit is not a security upgrade, it’s a data structure optimization. However, spending from legacy addresses incurs higher fees. Most modern wallets handle this automatically, consolidating legacy UTXOs to SegWit addresses during normal use.

For new transactions, always use SegWit or Taproot addresses. The fee savings are immediate and compound significantly over time if you transact frequently. Taproot offers marginal additional benefits for complex scripts and privacy applications, but native SegWit is sufficient for standard sends and receives.
