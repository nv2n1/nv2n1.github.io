---
title: "rte_event_eth_rx_adapter_queue_conf(3)"
name: "rte_event_eth_rx_adapter_queue_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_rx_adapter_queue_conf/"
description: "rte_event_eth_rx_adapter_queue_conf"
---

<p>rte_event_eth_rx_adapter_queue_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_eth_rx_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t rx_queue_flags uint16_t servicing_weight struct rte_event ev uint16_t vector_sz uint64_t vector_timeout_ns struct rte_mempool * vector_mp uint16_t event_buf_size</p><h2>Detailed Description</h2>
<p>Rx queue configuration structure</p>
<p>Definition at line <b>158</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t rx_queue_flags</h3>
<p>Flags for handling received packets</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_ETH_RX_ADAPTER_QUEUE_FLOW_ID_VALID</b></p>
<p>Definition at line <b>159</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint16_t servicing_weight</h3>
<p>Relative polling frequency of ethernet receive queue when the adapter uses a service core function for ethernet to event device transfers. If it is set to zero, the Rx queue is interrupt driven (unless rx queue interrupts are not enabled for the ethernet device).</p>
<p>Definition at line <b>163</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>struct <b>rte_event</b> ev</h3>
<p>The values from the following event fields will be used when queuing mbuf events:</p>
<ul> <li>event_queue_id: Targeted event queue ID for received packets.</li> <li>event_priority: Event priority of packets from this Rx queue in the event queue relative to other events.</li> <li>sched_type: Scheduling type for packets from this Rx queue.</li> <li>flow_id: If the RTE_ETH_RX_EVENT_ADAPTER_QUEUE_FLOW_ID_VALID bit is set in rx_queue_flags, this flow_id is used for all packets received from this queue. Otherwise the flow ID is set to the RSS hash of the src and dst IPv4/6 addresses.</li>
</ul>
<p>The event adapter sets ev.event_type to RTE_EVENT_TYPE_ETHDEV in the enqueued event.</p>
<p>Definition at line <b>170</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint16_t vector_sz</h3>
<p>Indicates the maximum number for mbufs to combine and form a vector. Should be within</p>
<p><b>See also</b></p>
<p>rte_event_eth_rx_adapter_vector_limits::min_vector_sz</p>
<p>rte_event_eth_rx_adapter_vector_limits::max_vector_sz Valid when <b>RTE_EVENT_ETH_RX_ADAPTER_QUEUE_EVENT_VECTOR</b> flag is set in</p>

<p><b>rte_event_eth_rx_adapter_queue_conf::rx_queue_flags</b></p> <p>Definition at line <b>187</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t vector_timeout_ns</h3>
<p>Indicates the maximum number of nanoseconds to wait for receiving mbufs. Should be within vectorization limits of the adapter</p>
<p><b>See also</b></p>
<p>rte_event_eth_rx_adapter_vector_limits::min_vector_ns</p>
<p>rte_event_eth_rx_adapter_vector_limits::max_vector_ns Valid when <b>RTE_EVENT_ETH_RX_ADAPTER_QUEUE_EVENT_VECTOR</b> flag is set in</p>

<p><b>rte_event_eth_rx_adapter_queue_conf::rx_queue_flags</b></p> <p>Definition at line <b>196</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>struct <b>rte_mempool</b>* vector_mp</h3>
<p>Indicates the mempool that should be used for allocating rte_event_vector container. Should be created by using <b>rte_event_vector_pool_create</b><b>. Valid when RTE_EVENT_ETH_RX_ADAPTER_QUEUE_EVENT_VECTOR flag is set in</b></p>
<p><b>See also</b></p>
<p><b>rte_event_eth_rx_adapter_queue_conf::rx_queue_flags</b>.</p>
<p>Definition at line <b>206</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint16_t event_buf_size</h3>
<p>event buffer size for this queue</p>
<p>Definition at line <b>214</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
