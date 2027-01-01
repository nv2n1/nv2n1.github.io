---
title: "rte_dma_info(3)"
name: "rte_dma_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_info/"
description: "rte_dma_info"
---

<p>rte_dma_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dmadev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * dev_name uint64_t dev_capa uint16_t max_vchans uint16_t max_desc uint16_t min_desc uint16_t max_sges int16_t numa_node uint16_t nb_vchans uint16_t nb_priorities</p><h2>Detailed Description</h2>
<p>A structure used to retrieve the information of a DMA device.</p>

<p><b>See also</b></p>
<p><b>rte_dma_info_get</b></p>
<p>Definition at line <b>313</b> of file <b>rte_dmadev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* dev_name</h3>
<p>Unique device name.</p>
<p>Definition at line <b>314</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t dev_capa</h3>
<p>Device capabilities (RTE_DMA_CAPA_*).</p>
<p>Definition at line <b>316</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t max_vchans</h3>
<p>Maximum number of virtual DMA channels supported.</p>
<p>Definition at line <b>318</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t max_desc</h3>
<p>Maximum allowed number of virtual DMA channel descriptors.</p>
<p>Definition at line <b>320</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t min_desc</h3>
<p>Minimum allowed number of virtual DMA channel descriptors.</p>
<p>Definition at line <b>322</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t max_sges</h3>
<p>Maximum number of source or destination scatter-gather entry supported. If the device does not support COPY_SG capability, this value can be zero. If the device supports COPY_SG capability, then <b>rte_dma_copy_sg()</b> parameter nb_src/nb_dst should not exceed this value.</p>
<p>Definition at line <b>330</b> of file <b>rte_dmadev.h</b>.</p> <h3>int16_t numa_node</h3>
<p>NUMA node connection, -1 if unknown.</p>
<p>Definition at line <b>332</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t nb_vchans</h3>
<p>Number of virtual DMA channel configured.</p>
<p>Definition at line <b>334</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t nb_priorities</h3>
<p>Number of priority levels (must be &gt; 1) if priority scheduling is supported, 0 otherwise.</p>
<p>Definition at line <b>338</b> of file <b>rte_dmadev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
