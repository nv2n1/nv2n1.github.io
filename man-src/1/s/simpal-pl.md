---
title: "simpal.pl(1)"
name: "simpal-pl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simpal-pl/"
description: "simpal – proof of concept"
---

<p>simpal -- proof of concept</p> <h2>SYNOPSIS</h2>
<pre><code>simpal.pl [options] &lt;ref seq&gt; &lt;target seq&gt; [target2 target3 ...]</code></pre><h2>OPTIONS</h2>
<pre> Set options by something like --tolerance=5 or -t 5 or whatever.
maxLoop -- specifies max separation for the ends of the palindromes
maxDistance -- specifies the maximum difference in palindrome length
               when comparing palindromes
tolerance -- max permissible misses in palindromes between sequences
</pre>
<p>Setting either to -1 means no limit</p>
<p>seedlength -- length of seeds to use for finding palindromes</p>
