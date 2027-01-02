---
title: "rte_swx_keycmp_func_get(3)"
name: "rte_swx_keycmp_func_get"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_keycmp_func_get/"
description: "rte_swx_keycmp.h"
---

<p>rte_swx_keycmp.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;string.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef uint32_t(* rte_swx_keycmp_func_t) (void *key1, void *key2, uint32_t key_size)</code></pre><h3>Functions</h3><pre><code>rte_swx_keycmp_func_t rte_swx_keycmp_func_get (uint32_t key_size)</code></pre><h2>Detailed Description</h2>
<p>RTE SWX Key Comparison Functions</p>
<p>Definition in file <b>rte_swx_keycmp.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint32_t(* rte_swx_keycmp_func_t) (void *key1, void *key2, uint32_t key_size)</h3>
<p>Key comparison function prototype</p>

<p><b>Parameters</b></p>
<p><i>key1</i> First key to compare. Must be non-NULL.
<br/>
<i>key2</i> Second key to compare. Must be non-NULL.
<br/>
<i>key_size</i> Key size in bytes.</p>
<p><b>Returns</b></p>
<p>0 when keys are different, 1 when keys are equal.</p>
<p>Definition at line <b>31</b> of file <b>rte_swx_keycmp.h</b>.</p> <h2>Function Documentation</h2> <h3><b>rte_swx_keycmp_func_t</b> rte_swx_keycmp_func_get (uint32_t key_size)</h3>
<p>Key comparison function get</p>

<p><b>Parameters</b></p>
<p><i>key_size</i> Key size in bytes.</p>
<p><b>Returns</b></p>
<p>Key comparison function for the given key size</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
