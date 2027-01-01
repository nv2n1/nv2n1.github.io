---
title: "rte_dma_inter_domain_param(3)"
name: "rte_dma_inter_domain_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_inter_domain_param/"
description: "rte_dma_inter_domain_param"
---

<p>rte_dma_inter_domain_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dmadev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_dma_inter_domain_type type uint16_t src_handler uint16_t dst_handler uint64_t reserved [2]</p><h2>Detailed Description</h2>
<p>Parameters for inter-process or inter-OS DMA transfers.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>This structure defines the parameters required to perform DMA transfers across different domains, such as between processes or operating systems. It includes the domain type and handler identifiers for both the source and destination domains.</p>

<p>When domain type is RTE_DMA_INTER_DOMAIN_NONE, both source and destination handlers are invalid, DMA operation is confined within the local process.</p>

<p>For DMA transfers between the local process or OS domain to another process or OS domain, valid source and destination handlers must be provided.</p>
<p>Definition at line <b>633</b> of file <b>rte_dmadev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_dma_inter_domain_type</b> type</h3>
<p>Type of inter-domain.</p>
<p>Definition at line <b>635</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t src_handler</h3>
<p>Source domain handler identifier.</p>
<p>Definition at line <b>637</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t dst_handler</h3>
<p>Destination domain handler identifier.</p>
<p>Definition at line <b>639</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t reserved[2]</h3>
<p>Reserved for future fields.</p>
<p>Definition at line <b>641</b> of file <b>rte_dmadev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
