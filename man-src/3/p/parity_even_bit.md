---
title: "parity_even_bit(3)"
name: "parity_even_bit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parity_even_bit/"
description: "util_parity – <util/parity.h>: Parity bit generation"
---

<p>util_parity – &lt;util/parity.h&gt;: Parity bit generation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>static uint8_t parity_even_bit (uint8_t __val)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;util/parity.h&gt; 
</pre>
<p>This header file contains optimized assembler code to calculate the parity bit for a byte.</p> <h2>Function Documentation</h2> <h3><b>uint8_t</b> parity_even_bit (<b>uint8_t</b> val) [inline], [static]</h3>
<p><b>Returns</b></p>
<p>1 if val has an odd number of bits set, and 0 otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
