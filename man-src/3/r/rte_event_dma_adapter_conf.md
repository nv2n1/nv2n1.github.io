---
title: "rte_event_dma_adapter_conf(3)"
name: "rte_event_dma_adapter_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_dma_adapter_conf/"
description: "rte_event_dma_adapter_conf"
---

<p>rte_event_dma_adapter_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_dma_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t max_nb</p><h2>Detailed Description</h2>
<p>Adapter configuration structure that the adapter configuration callback function is expected to fill out.</p>

<p><b>See also</b></p>
<p><b>rte_event_dma_adapter_conf_cb</b></p>
<p>Definition at line <b>182</b> of file <b>rte_event_dma_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t max_nb</h3>
<p>&lt; Event port identifier, the adapter enqueues events to this port and dequeues DMA request events in RTE_EVENT_DMA_ADAPTER_OP_FORWARD mode. The adapter can return early if it has processed at least max_nb DMA ops. This isn't treated as a requirement; batching may cause the adapter to process more than max_nb DMA ops.</p>
<p>Definition at line <b>188</b> of file <b>rte_event_dma_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
