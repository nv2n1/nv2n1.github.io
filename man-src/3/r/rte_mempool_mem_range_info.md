---
title: "rte_mempool_mem_range_info(3)"
name: "rte_mempool_mem_range_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool_mem_range_info/"
description: "rte_mempool_mem_range_info"
---

<p>rte_mempool_mem_range_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Fields</h3><p>void * start size_t length bool is_contiguous</p><h2>Detailed Description</h2>
<p>A structure used to retrieve information about the memory range of the mempool.</p>
<p>Definition at line <b>1935</b> of file <b>rte_mempool.h</b>.</p> <h2>Field Documentation</h2> <h3>void* start</h3>
<p>Start of the memory range used by mempool objects</p>
<p>Definition at line <b>1937</b> of file <b>rte_mempool.h</b>.</p> <h3>size_t length</h3>
<p>Length of the memory range used by mempool objects</p>
<p>Definition at line <b>1939</b> of file <b>rte_mempool.h</b>.</p> <h3>bool is_contiguous</h3>
<p>Are all memory addresses used by mempool objects contiguous</p>
<p>Definition at line <b>1941</b> of file <b>rte_mempool.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
