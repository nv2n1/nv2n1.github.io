---
title: "rte_mempool_ops_table(3)"
name: "rte_mempool_ops_table"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool_ops_table/"
description: "rte_mempool_ops_table"
---

<p>rte_mempool_ops_table</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Fields</h3><p>rte_spinlock_t sl uint32_t num_ops struct rte_mempool_ops ops [RTE_MEMPOOL_MAX_OPS_IDX]</p><h2>Detailed Description</h2>
<p>Structure storing the table of registered ops structs, each of which contain the function pointers for the mempool ops functions. Each process has its own storage for this ops struct array so that the mempools can be shared across primary and secondary processes. The indices used to access the array are valid across processes, whereas any function pointers stored directly in the mempool struct would not be. This results in us simply having &quot;ops_index&quot; in the mempool struct.</p>
<p>Definition at line <b>730</b> of file <b>rte_mempool.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_spinlock_t</b> sl</h3>
<p>Spinlock for add/delete.</p>
<p>Definition at line <b>731</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t num_ops</h3>
<p>Number of used ops structs in the table.</p>
<p>Definition at line <b>732</b> of file <b>rte_mempool.h</b>.</p> <h3>struct <b>rte_mempool_ops</b> ops[<b>RTE_MEMPOOL_MAX_OPS_IDX</b>]</h3>
<p>Storage for all possible ops structs.</p>
<p>Definition at line <b>736</b> of file <b>rte_mempool.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
