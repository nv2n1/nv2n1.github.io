---
title: "rte_dma_op(3)"
name: "rte_dma_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_op/"
description: "rte_dma_op"
---

<p>rte_dma_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dmadev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t flags struct rte_mempool * op_mp enum rte_dma_status_code status uint32_t rsvd uint64_t impl_opaque [2] uint64_t user_meta uint64_t event_meta int16_t dma_dev_id uint16_t vchan uint16_t nb_src uint16_t nb_dst struct rte_dma_sge src_dst_seg []</p><h2>Detailed Description</h2>
<p>A structure used to hold event based DMA operation entry. All the information required for a DMA transfer shall be populated in &quot;struct rte_dma_op&quot; instance.</p>
<p>Definition at line <b>1057</b> of file <b>rte_dmadev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t flags</h3>
<p>Flags related to the operation.</p>
<p><b>See also</b></p>
<p>RTE_DMA_OP_FLAG_*</p>
<p>Definition at line <b>1061</b> of file <b>rte_dmadev.h</b>.</p> <h3>struct <b>rte_mempool</b>* op_mp</h3>
<p>Mempool from which op is allocated.</p>
<p>Definition at line <b>1063</b> of file <b>rte_dmadev.h</b>.</p> <h3>enum <b>rte_dma_status_code</b> status</h3>
<p>Status code for this operation.</p>
<p>Definition at line <b>1065</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint32_t rsvd</h3>
<p>Reserved for future use.</p>
<p>Definition at line <b>1067</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t impl_opaque[2]</h3>
<p>Implementation-specific opaque data. A DMA device implementation use this field to hold implementation-specific values to share between dequeue and enqueue operations. The application should not modify this field.</p>
<p>Definition at line <b>1074</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t user_meta</h3>
<p>Memory to store user specific metadata. The DMA device implementation should not modify this area.</p>
<p>Definition at line <b>1078</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint64_t event_meta</h3>
<p>Event metadata of DMA completion event. Used when RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_VCHAN_EV_BIND is not supported in OP_NEW mode.</p>
<p><b>See also</b></p>
<p>rte_event_dma_adapter_mode::RTE_EVENT_DMA_ADAPTER_OP_NEW</p>
<p><b>RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_VCHAN_EV_BIND</b></p> <p>Used when RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_FWD is not supported in OP_FWD mode.</p>
<p><b>See also</b></p>
<p>rte_event_dma_adapter_mode::RTE_EVENT_DMA_ADAPTER_OP_FORWARD</p>
<p><b>RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_FWD</b></p>

<p>struct rte_event::event</p> <p>Definition at line <b>1092</b> of file <b>rte_dmadev.h</b>.</p> <h3>int16_t dma_dev_id</h3>
<p>DMA device ID to be used with OP_FORWARD mode.</p>
<p><b>See also</b></p>
<p>rte_event_dma_adapter_mode::RTE_EVENT_DMA_ADAPTER_OP_FORWARD</p>
<p>Definition at line <b>1096</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t vchan</h3>
<p>DMA vchan ID to be used with OP_FORWARD mode</p>
<p><b>See also</b></p>
<p>rte_event_dma_adapter_mode::RTE_EVENT_DMA_ADAPTER_OP_FORWARD</p>
<p>Definition at line <b>1100</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t nb_src</h3>
<p>Number of source segments.</p>
<p>Definition at line <b>1102</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t nb_dst</h3>
<p>Number of destination segments.</p>
<p>Definition at line <b>1104</b> of file <b>rte_dmadev.h</b>.</p> <h3>struct <b>rte_dma_sge</b> src_dst_seg[]</h3>
<p>Source and destination segments.</p>
<p>Definition at line <b>1106</b> of file <b>rte_dmadev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
