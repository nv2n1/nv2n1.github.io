---
title: "Catmandu::Fix::filter(3)"
name: "catmandu-fix-filter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-filter/"
description: "Catmandu::Fix::filter – Filter values out of an array based on a regular expression"
---

<p>Catmandu::Fix::filter – Filter values out of an array based on a regular expression</p> <h2>SYNOPSIS</h2>
<pre><code>   # words =&gt; ["Patrick","Nicolas","Paul","Frank"]
   filter(words,'Pa')
   # words =&gt; ["Patrick","Paul"]
   
   # filter only values that do NOT match the pattern:
   filter(words, 'Pa', invert: 1)
   # words =&gt; ["Nicolas","Frank"]</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
