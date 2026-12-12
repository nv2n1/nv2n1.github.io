---
title: "clk_set_max_rate(9)"
name: "clk_set_max_rate"
section: "9"
letter: "c"
url: "/docs/linux/man/9-clk_set_max_rate/"
description: "clk_set_max_rate - set a maximum clock rate for a clock source"
---

clk_set_max_rate - set a maximum clock rate for a clock source

<h2>Synopsis</h2>

<pre><code>int clk_set_max_rate(struct clk *clk, unsigned long rate);</code></pre>

<h2>Arguments</h2>

<i>clk</i>
<dl><dd>clock source</dd></dl>
 

 <i>rate</i>
<dl><dd>desired maximum clock rate in Hz, inclusive</dd></dl>

<h2>Description</h2>

Returns success (0) or negative errno.

<h2>Copyright</h2>


