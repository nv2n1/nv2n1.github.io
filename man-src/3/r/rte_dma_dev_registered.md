---
title: "RTE_DMA_DEV_REGISTERED(3)"
name: "rte_dma_dev_registered"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_dev_registered/"
description: "rte_dmadev_pmd.h"
---

<p>rte_dmadev_pmd.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dev_driver.h&gt;
#include &lt;rte_compat.h&gt;
#include 'rte_dmadev.h'</code></pre><h3>Data Structures</h3><p>struct rte_dma_dev_ops</p><h3>Enumerations</h3><p>enum rte_dma_dev_state { RTE_DMA_DEV_UNUSED = 0, RTE_DMA_DEV_REGISTERED, RTE_DMA_DEV_READY }</p><h2>Detailed Description</h2>
<p>DMA Device PMD interface</p>

<p>Driver facing interface for a DMA device. These are not to be called directly by any application.</p>
<p>Definition in file <b>rte_dmadev_pmd.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_dma_dev_state</b></h3>
<p>Possible states of a DMA device.</p>

<p><b>See also</b></p>
<p>struct rte_dma_dev::state</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_DMA_DEV_UNUSED </i></b></dt> 
<dd>Device is unused.</dd> 
<dt><b><i>RTE_DMA_DEV_REGISTERED </i></b></dt> 
<dd>Device is registered, but not ready to be used.</dd> 
<dt><b><i>RTE_DMA_DEV_READY </i></b></dt> 
<dd>Device is ready for use. This is set by the PMD.</dd>
</dl>
<p>Definition at line <b>142</b> of file <b>rte_dmadev_pmd.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
