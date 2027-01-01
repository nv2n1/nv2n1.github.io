---
title: "rte_dma_port_param(3)"
name: "rte_dma_port_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_port_param/"
description: "rte_dma_port_param"
---

<p>rte_dma_port_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dmadev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_dma_port_type port_type uint64_t reserved [2]</p><h2>Detailed Description</h2>
<p>A structure used to descript DMA access port parameters.</p>

<p><b>See also</b></p>
<p>struct <b>rte_dma_vchan_conf::src_port</b></p>
<p>struct <b>rte_dma_vchan_conf::dst_port</b></p> <p>Definition at line <b>498</b> of file <b>rte_dmadev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_dma_port_type</b> port_type</h3>
<p>The device access port type.</p>

<p><b>See also</b></p>
<p>enum <b>rte_dma_port_type</b></p>
<p>Definition at line <b>503</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t coreid</h3>
<p>PCIe core id used.</p>
<p>Definition at line <b>556</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t pfid</h3>
<p>PF id used.</p>
<p>Definition at line <b>557</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t vfen</h3>
<p>VF enable bit.</p>
<p>Definition at line <b>558</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t vfid</h3>
<p>VF id used.</p>
<p>Definition at line <b>559</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t pasid</h3>
<p>The pasid filed in TLP packet.</p>
<p>Definition at line <b>561</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t attr</h3>
<p>The attributes filed in TLP packet.</p>
<p>Definition at line <b>563</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t ph</h3>
<p>The processing hint filed in TLP packet.</p>
<p>Definition at line <b>565</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t st</h3>
<p>The steering tag filed in TLP packet.</p>
<p>Definition at line <b>567</b> of file <b>rte_dmadev.h</b>.</p> <h3>__extension__ union { ... } pcie</h3>
<p>PCIe access port parameters.</p>

<p>The following model shows SoC's PCIe module connects to multiple PCIe hosts and multiple endpoints. The PCIe module has an integrated DMA controller.</p>

<p>If the DMA wants to access the memory of host A, it can be initiated by PF1 in core0, or by VF0 of PF0 in core0.</p>

<pre>System Bus
   |     ----------PCIe module----------
   |     Bus
   |     Interface
   |     -----        ------------------
   |     |   |        | PCIe Core0     |
   |     |   |        |                |        -----------
   |     |   |        |   PF-0 -- VF-0 |        | Host A  |
   |     |   |--------|        |- VF-1 |--------| Root    |
   |     |   |        |   PF-1         |        | Complex |
   |     |   |        |   PF-2         |        -----------
   |     |   |        ------------------
   |     |   |
   |     |   |        ------------------
   |     |   |        | PCIe Core1     |
   |     |   |        |                |        -----------
   |     |   |        |   PF-0 -- VF-0 |        | Host B  |
   |-----|   |--------|   PF-1 -- VF-0 |--------| Root    |
   |     |   |        |        |- VF-1 |        | Complex |
   |     |   |        |   PF-2         |        -----------
   |     |   |        ------------------
   |     |   |
   |     |   |        ------------------
   |     |DMA|        |                |        ------
   |     |   |        |                |--------| EP |
   |     |   |--------| PCIe Core2     |        ------
   |     |   |        |                |        ------
   |     |   |        |                |--------| EP |
   |     |   |        |                |        ------
   |     -----        ------------------</pre>
<p><b>Note</b></p>
<p>If some fields can not be supported by the hardware/driver, then the driver ignores those fields. Please check driver-specific documentation for limitations and capabilities.</p> <h3>uint64_t reserved[2]</h3>
<p>Reserved for future fields.</p>
<p>Definition at line <b>572</b> of file <b>rte_dmadev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
