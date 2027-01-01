---
title: "Mail::SpamAssassin::FuzzyHash(3)"
name: "mail-spamassassin-fuzzyhash"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-fuzzyhash/"
description: "Mail::SpamAssassin::FuzzyHash – Fuzzy-hash similarity detection for SpamAssassin"
---

<p>Mail::SpamAssassin::FuzzyHash – Fuzzy-hash similarity detection for SpamAssassin</p> <h2>DESCRIPTION</h2>
<p>This is the root namespace for fuzzy-hash algorithms used by SpamAssassin to detect near-duplicate spam messages.</p> <h2>AVAILABLE MODULES</h2>
<dl> 
<dt>Mail::SpamAssassin::FuzzyHash::ZOrder</dt> 
<dd>MinHash-based fuzzy similarity using exactly 4 DNS TXT lookups. Detects texts with approximately 90% token overlap efficiently.</dd> 
<dt>Mail::SpamAssassin::FuzzyHash::Util</dt> 
<dd>Shared utility functions used by fuzzy-hash implementations: normalize_tokens() and hamming_distance().</dd>
</dl>
