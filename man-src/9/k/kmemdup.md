---
title: "kmemdup(9)"
name: "kmemdup"
section: "9"
letter: "k"
url: "/docs/linux/man/9-kmemdup/"
description: "kmemdup - duplicate region of memory"
---

kmemdup - duplicate region of memory

<h2>Synopsis</h2>

<pre><code>void *kmemdup(const void *src, size_t len, gfp_t gfp);</code></pre>

<h2>Arguments</h2>

<i>src</i>
<dl><dd>memory region to duplicate</dd></dl>
 

 <i>len</i>
<dl><dd>memory region length</dd></dl>
 

 <i>gfp</i>
<dl><dd>GFP mask to use</dd></dl>

<h2>Copyright</h2>


