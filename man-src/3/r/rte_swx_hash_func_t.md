---
title: "rte_swx_hash_func_t(3)"
name: "rte_swx_hash_func_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_hash_func_t/"
description: "rte_swx_hash_func.h"
---

<p>rte_swx_hash_func.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef uint32_t(* rte_swx_hash_func_t) (const void *key, uint32_t length, uint32_t seed)</code></pre><h2>Detailed Description</h2>
<p>RTE SWX Hash Function</p>
<p>Definition in file <b>rte_swx_hash_func.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint32_t(* rte_swx_hash_func_t) (const void *key, uint32_t length, uint32_t seed)</h3>
<p>Hash function prototype</p>

<p><b>Parameters</b></p>
<p><i>key</i> Key to hash. Must be non-NULL.
<br/>
<i>length</i> Key length in bytes.
<br/>
<i>seed</i> Hash seed.</p>
<p><b>Returns</b></p>
<p>Hash value.</p>
<p>Definition at line <b>26</b> of file <b>rte_swx_hash_func.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
