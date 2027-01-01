---
title: "rte_dma_auto_free_param(3)"
name: "rte_dma_auto_free_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_auto_free_param/"
description: "rte_dma_auto_free_param"
---

<p>rte_dma_auto_free_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dmadev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t reserved [2]</p><h2>Detailed Description</h2>
<p>A structure used for offload auto free params.</p>
<p>Definition at line <b>578</b> of file <b>rte_dmadev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mempool</b>* pool</h3>
<p>Mempool from which buffer is allocated. Mempool info is used for freeing buffer by hardware.</p>

<p><b>Note</b></p>
<p>If the mempool is not supported by the DMA device, <b>rte_dma_vchan_setup()</b> will fail.</p>
<p>Definition at line <b>588</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t reserved[2]</h3>
<p>Reserved for future fields.</p>
<p>Definition at line <b>592</b> of file <b>rte_dmadev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
