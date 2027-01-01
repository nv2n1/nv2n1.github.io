---
title: "rte_dma_stats(3)"
name: "rte_dma_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_stats/"
description: "rte_dma_stats"
---

<p>rte_dma_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dmadev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t submitted uint64_t completed uint64_t errors</p><h2>Detailed Description</h2>
<p>A structure used to retrieve statistics.</p>

<p><b>See also</b></p>
<p><b>rte_dma_stats_get</b></p>
<p>Definition at line <b>716</b> of file <b>rte_dmadev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t submitted</h3>
<p>Count of operations which were submitted to hardware.</p>
<p>Definition at line <b>718</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t completed</h3>
<p>Count of operations which were completed, including successful and failed completions.</p>
<p>Definition at line <b>722</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t errors</h3>
<p>Count of operations which failed to complete.</p>
<p>Definition at line <b>724</b> of file <b>rte_dmadev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
