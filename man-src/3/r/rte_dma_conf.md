---
title: "rte_dma_conf(3)"
name: "rte_dma_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_conf/"
description: "rte_dma_conf"
---

<p>rte_dma_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dmadev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t nb_vchans uint64_t flags</p><h2>Detailed Description</h2>
<p>A structure used to configure a DMA device.</p>

<p><b>See also</b></p>
<p><b>rte_dma_configure</b></p>
<p>Definition at line <b>360</b> of file <b>rte_dmadev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t nb_vchans</h3>
<p>The number of virtual DMA channels to set up for the DMA device. This value cannot be greater than the field 'max_vchans' of struct <b>rte_dma_info</b> which get from <b>rte_dma_info_get()</b>.</p>
<p>Definition at line <b>365</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t flags</h3>
<p>DMA device configuration flags defined as RTE_DMA_CFG_FLAG_*.</p>
<p>Definition at line <b>375</b> of file <b>rte_dmadev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
