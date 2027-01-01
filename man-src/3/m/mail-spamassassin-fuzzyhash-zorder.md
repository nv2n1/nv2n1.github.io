---
title: "Mail::SpamAssassin::FuzzyHash::ZOrder(3)"
name: "mail-spamassassin-fuzzyhash-zorder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-fuzzyhash-zorder/"
description: "FuzzyHash::ZOrder – Fuzzy text similarity via DNS, using exactly 4 queries"
---

<p>FuzzyHash::ZOrder – Fuzzy text similarity via DNS, using exactly 4 queries</p> <h2>SYNOPSIS</h2>
<pre><code>  use FuzzyHash::ZOrder qw(zorder_digest zorder_compare zorder_dns_keys);
  my $query_digest = zorder_digest($incoming_text);
  for my $key (zorder_dns_keys($incoming_text, 'fbl.example.com')) {
    for my $stored_digest (dns_txt_lookup($key)) {
      my $sim = zorder_compare($query_digest, $stored_digest);
      if ($sim &gt;= 85) { # rule fires }
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>FuzzyHash::ZOrder detects texts with ~90% token overlap using exactly <b>4 DNS TXT lookups</b> followed by a <b>local</b> similarity check via zorder_compare().</p> <h3>Algorithm</h3>
<dl> 
<dt>Normalisation</dt> 
<dd>Lowercase, replace non-alphanumeric with spaces, collapse whitespace, deduplicate tokens.</dd> 
<dt>32-bit MinHash signature</dt> 
<dd>32 independent hash functions are applied to the deduplicated token set. Each function finds the token with the minimum hash value; the LSB parity of that minimum becomes one output bit. The result is a 32-bit signature. Each bit agrees between two texts with probability exactly equal to their Jaccard similarity.</dd> 
<dt>4 bands x 8 bits</dt> 
<dd>The 32-bit signature is split into 4 consecutive 8-bit bands. Two texts share a band key when all 8 bits in that band agree: probability S^8 at Jaccard similarity S.</dd> 
<dt>Local similarity verification</dt> 
<dd>Each TXT response carries the full 32-bit digest of the indexed string. zorder_compare() verifies similarity locally using all 32 bits. Unrelated texts will have a score of ~50%.</dd>
</dl> <h2>FUNCTIONS</h2> <h3>zorder_digest($text)</h3>
<p>Computes the 32-bit MinHash signature of $text. Returns an 8-character lowercase hex string.</p>
<p>This is the value stored in each DNS TXT record at index time and used for local similarity verification at query time.</p> <h3>zorder_dns_keys($text, $domain)</h3>
<p>Returns a list of exactly <b>4 DNS FQDNs</b> for $text under $domain.</p>
<p>Use for both indexing (store digest as TXT at each key) and querying (look up each key, verify TXT responses locally with zorder_compare).</p> <h3>zorder_body_band_labels($text)</h3>
<p>Returns a list of exactly <b>4 bare band labels</b> without a trailing domain, each of the form &quot;fz2BVV&quot;.</p> <h3>zorder_compare($digest_a, $digest_b)</h3>
<p>Compares two 8-char hex digests. Returns integer similarity 0-100, computed as &quot;100 * (1 - hamming_distance / 32)&quot;.</p>

<pre>  100  = identical token sets (0 bits differ)
   91  = ~3 bits differ  -&gt; very high overlap
   85  = ~5 bits differ  -&gt; high overlap
   75  = ~8 bits differ  -&gt; moderate overlap
   50  = ~16 bits differ -&gt; noise floor for unrelated texts
</pre>
<p>The noise floor at ~50% provides a clean gap below the suggested 90% threshold, so coincidental DNS band hits from unrelated indexed strings are reliably rejected without any additional DNS queries.</p> <h3>zorder_explain($digest_a, $digest_b)</h3>
<p>Returns a human-readable breakdown: Hamming distance, similarity score, shared band count, firing decision, and a per-band bit-agreement table. Used only for debugging RBL entries and tuning the similarity threshold.</p>
