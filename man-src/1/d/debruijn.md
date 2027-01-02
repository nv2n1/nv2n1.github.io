---
title: "debruijn(1)"
name: "debruijn"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debruijn/"
description: "debruijn – de Bruijn sequence generator"
---

<p>debruijn – de Bruijn sequence generator</p> <h2>SYNOPSIS</h2>
<pre><code>debruijn [-] -a str -n k</code></pre><h2>DESCRIPTION</h2>
<p><b>debruijn</b> generates (on standard output) a string over the specified alphabet containing every possible word (substring) of the specified length exactly once. <b>Note:</b> Substrings are not taken to wrap around, so the first <i>k</i>-1 characters repeat at the end.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-a</b> <i>str</i></dt> 
<dd>Alphabet (supply <b>ncbistdaa</b> or <b>ncbi2na</b> for standard alphabets, or supply your own alphabet).</dd> 
<dt><b>-n</b> <i>k</i></dt> 
<dd>Word size.</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p>
