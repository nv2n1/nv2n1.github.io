---
title: "rte_dma_vchan_conf(3)"
name: "rte_dma_vchan_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_vchan_conf/"
description: "rte_dma_vchan_conf"
---

<p>rte_dma_vchan_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dmadev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_dma_direction direction uint16_t nb_desc struct rte_dma_port_param src_port struct rte_dma_port_param dst_port struct rte_dma_auto_free_param auto_free struct rte_dma_inter_domain_param domain</p><h2>Detailed Description</h2>
<p>A structure used to configure a virtual DMA channel.</p>

<p><b>See also</b></p>
<p><b>rte_dma_vchan_setup</b></p>
<p>Definition at line <b>649</b> of file <b>rte_dmadev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_dma_direction</b> direction</h3>
<p>Transfer direction</p>

<p><b>See also</b></p>
<p>enum <b>rte_dma_direction</b></p>
<p>Definition at line <b>654</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t nb_desc</h3>
<p>Number of descriptor for the virtual DMA channel</p>
<p>Definition at line <b>656</b> of file <b>rte_dmadev.h</b>.</p> <h3>struct <b>rte_dma_port_param</b> src_port</h3>
<p>1) Used to describes the device access port parameter in the device-to-memory transfer scenario. 2) Used to describes the source device access port parameter in the device-to-device transfer scenario.</p>

<p><b>See also</b></p>
<p>struct <b>rte_dma_port_param</b></p>
<p>Definition at line <b>664</b> of file <b>rte_dmadev.h</b>.</p> <h3>struct <b>rte_dma_port_param</b> dst_port</h3>
<p>1) Used to describes the device access port parameter in the memory-to-device transfer scenario. 2) Used to describes the destination device access port parameter in the device-to-device transfer scenario.</p>

<p><b>See also</b></p>
<p>struct <b>rte_dma_port_param</b></p>
<p>Definition at line <b>672</b> of file <b>rte_dmadev.h</b>.</p> <h3>struct <b>rte_dma_auto_free_param</b> auto_free</h3>
<p>Buffer params to auto free buffer by hardware. To free the buffer by hardware, RTE_DMA_OP_FLAG_AUTO_FREE must be set while calling rte_dma_copy and <b>rte_dma_copy_sg()</b>.</p>

<p><b>See also</b></p>
<p><b>RTE_DMA_OP_FLAG_AUTO_FREE</b></p>
<p>struct <b>rte_dma_auto_free_param</b></p> <p>Definition at line <b>680</b> of file <b>rte_dmadev.h</b>.</p> <h3>struct <b>rte_dma_inter_domain_param</b> domain</h3>
<p>Parameters for inter-process or inter-OS domain DMA transfers. This field specifies the source and destination domain handlers required for DMA operations that span across different processes or operating system domains.</p>

<p><b>See also</b></p>
<p><b>RTE_DMA_CAPA_INTER_PROCESS_DOMAIN</b></p>
<p><b>RTE_DMA_CAPA_INTER_OS_DOMAIN</b></p>

<p>struct <b>rte_dma_inter_domain_param</b></p> <p>Definition at line <b>690</b> of file <b>rte_dmadev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
