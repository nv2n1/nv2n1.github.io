---
title: "rte_comp_deflate_params(3)"
name: "rte_comp_deflate_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_comp_deflate_params/"
description: "rte_comp_deflate_params"
---

<p>rte_comp_deflate_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_comp.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_comp_huffman huffman uint8_t * dictionary uint16_t dictionary_len</p><h2>Detailed Description</h2>
<p>Parameters specific to the deflate algorithm</p>
<p>Definition at line <b>236</b> of file <b>rte_comp.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_comp_huffman</b> huffman</h3>
<p>Compression huffman encoding type</p>
<p>Definition at line <b>237</b> of file <b>rte_comp.h</b>.</p> <h3>uint8_t* dictionary</h3>
<p>Pointer to memory containing dictionary to be used for deflate operations</p>
<p>Definition at line <b>239</b> of file <b>rte_comp.h</b>.</p> <h3>uint16_t dictionary_len</h3>
<p>Length of dictionary to be used</p>
<p>Definition at line <b>241</b> of file <b>rte_comp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
