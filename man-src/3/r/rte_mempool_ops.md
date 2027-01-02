---
title: "rte_mempool_ops(3)"
name: "rte_mempool_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool_ops/"
description: "rte_mempool_ops"
---

<p>rte_mempool_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_MEMPOOL_OPS_NAMESIZE] rte_mempool_alloc_t alloc rte_mempool_free_t free rte_mempool_enqueue_t enqueue rte_mempool_dequeue_t dequeue rte_mempool_get_count get_count rte_mempool_calc_mem_size_t calc_mem_size rte_mempool_populate_t populate rte_mempool_get_info_t get_info rte_mempool_dequeue_contig_blocks_t dequeue_contig_blocks</p><h2>Detailed Description</h2>
<p>Structure defining mempool operations structure</p>
<p>Definition at line <b>692</b> of file <b>rte_mempool.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_MEMPOOL_OPS_NAMESIZE</b>]</h3>
<p>Name of mempool ops struct.</p>
<p>Definition at line <b>693</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_alloc_t</b> alloc</h3>
<p>Allocate private data.</p>
<p>Definition at line <b>694</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_free_t</b> free</h3>
<p>Free the external pool.</p>
<p>Definition at line <b>695</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_enqueue_t</b> enqueue</h3>
<p>Enqueue an object.</p>
<p>Definition at line <b>696</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_dequeue_t</b> dequeue</h3>
<p>Dequeue an object.</p>
<p>Definition at line <b>697</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_get_count</b> get_count</h3>
<p>Get qty of available objs.</p>
<p>Definition at line <b>698</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_calc_mem_size_t</b> calc_mem_size</h3>
<p>Optional callback to calculate memory size required to store specified number of objects.</p>
<p>Definition at line <b>703</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_populate_t</b> populate</h3>
<p>Optional callback to populate mempool objects using provided memory chunk.</p>
<p>Definition at line <b>708</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_get_info_t</b> get_info</h3>
<p>Get mempool info</p>
<p>Definition at line <b>712</b> of file <b>rte_mempool.h</b>.</p> <h3><b>rte_mempool_dequeue_contig_blocks_t</b> dequeue_contig_blocks</h3>
<p>Dequeue a number of contiguous object blocks.</p>
<p>Definition at line <b>716</b> of file <b>rte_mempool.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
