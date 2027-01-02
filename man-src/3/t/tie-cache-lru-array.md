---
title: "Tie::Cache::LRU::Array(3)"
name: "tie-cache-lru-array"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-cache-lru-array/"
description: "Tie::Cache::LRU::Array – Tie::Cache::LRU implemented using arrays"
---

<p>Tie::Cache::LRU::Array – Tie::Cache::LRU implemented using arrays</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tie::Cache::LRU::Array;
  tie %cache, 'Tie::Cache::LRU::Array', 500;
  ...the rest is as Tie::Cache::LRU...</code></pre><h2>DESCRIPTION</h2>
<p>This is an alternative implementation of Tie::Cache::LRU using Perl arrays and built-in array operations instead of a linked list. The theory is that even though the algorithm employed is more expensive, it will still be faster for small cache sizes (where small &lt;= ??) because the work is done inside perl (ie. higer big O, lower constant). If nothing else, it should use less memory.</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Tie::Cache::LRU, Tie::Cache::LRU::Virtual, Tie::Cache</p>
