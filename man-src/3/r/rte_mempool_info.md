---
title: "rte_mempool_info(3)"
name: "rte_mempool_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool_info/"
description: "rte_mempool_info"
---

<p>rte_mempool_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Fields</h3><p>unsigned int contig_block_size</p><h2>Detailed Description</h2>
<p>Additional information about the mempool</p>

<p>The structure is cache-line aligned to avoid ABI breakages in a number of cases when something small is added.</p>
<p>Definition at line <b>222</b> of file <b>rte_mempool.h</b>.</p> <h2>Field Documentation</h2> <h3>unsigned int contig_block_size</h3>
<p>Number of objects in the contiguous block</p>
<p>Definition at line <b>224</b> of file <b>rte_mempool.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
