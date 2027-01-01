---
title: "rte_crypto_sgl(3)"
name: "rte_crypto_sgl"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_sgl/"
description: "rte_crypto_sgl"
---

<p>rte_crypto_sgl</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_sym.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_crypto_vec * vec uint32_t num</p><h2>Detailed Description</h2>
<p>Crypto scatter-gather list descriptor. Consists of a pointer to an array of Crypto IO vectors with its size.</p>
<p>Definition at line <b>49</b> of file <b>rte_crypto_sym.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_crypto_vec</b>* vec</h3>
<p>start of an array of vectors</p>
<p>Definition at line <b>51</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>uint32_t num</h3>
<p>size of an array of vectors</p>
<p>Definition at line <b>53</b> of file <b>rte_crypto_sym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
