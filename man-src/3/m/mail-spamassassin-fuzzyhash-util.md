---
title: "Mail::SpamAssassin::FuzzyHash::Util(3)"
name: "mail-spamassassin-fuzzyhash-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-fuzzyhash-util/"
description: "Mail::SpamAssassin::FuzzyHash::Util – Shared utilities for FuzzyHash algorithms"
---

<p>Mail::SpamAssassin::FuzzyHash::Util – Shared utilities for FuzzyHash algorithms</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::SpamAssassin::FuzzyHash::Util qw(normalize_tokens hamming_distance);
  my @tokens = normalize_tokens($text);
  my $dist   = hamming_distance($hex_a, $hex_b);</code></pre><h2>FUNCTIONS</h2> <h3>normalize_tokens($text)</h3>
<p>Normalises $text and returns a list of unique tokens suitable for fuzzy-hash computation.</p>
<p>Steps: ensure UTF-8 flag is set, apply NFKC normalisation (folds full-width ASCII spam chars and ligatures), lowercase, insert space boundaries around CJK characters, strip anything that is not a Unicode letter, digit, or space, collapse whitespace, split and deduplicate.</p>
<p>Returns &quot;('__empty__')&quot; for texts that produce no tokens after normalisation.</p> <h3>hamming_distance($hex_a, $hex_b)</h3>
<p>Returns the Hamming distance (number of differing bits) between two equal-length lowercase hex strings. The strings must have even length.</p>
