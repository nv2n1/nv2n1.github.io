---
title: "rte_event_eth_rx_adapter_stats(3)"
name: "rte_event_eth_rx_adapter_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_rx_adapter_stats/"
description: "rte_event_eth_rx_adapter_stats"
---

<p>rte_event_eth_rx_adapter_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_eth_rx_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t rx_poll_count uint64_t rx_packets uint64_t rx_enq_count uint64_t rx_enq_retry uint64_t rx_dropped uint64_t rx_enq_start_ts uint64_t rx_enq_block_cycles uint64_t rx_enq_end_ts uint64_t rx_intr_packets uint64_t rx_event_buf_count uint64_t rx_event_buf_size</p><h2>Detailed Description</h2>
<p>A structure used to retrieve statistics for an eth rx adapter instance.</p>
<p>Definition at line <b>238</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t rx_poll_count</h3>
<p>Receive queue poll count</p>
<p>Definition at line <b>239</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_packets</h3>
<p>Received packet count</p>
<p>Definition at line <b>241</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_enq_count</h3>
<p>Eventdev enqueue count</p>
<p>Definition at line <b>243</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_enq_retry</h3>
<p>Eventdev enqueue retry count</p>
<p>Definition at line <b>245</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_dropped</h3>
<p>Received packet dropped count</p>
<p>Definition at line <b>247</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_enq_start_ts</h3>
<p>Rx enqueue start timestamp</p>
<p>Definition at line <b>249</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_enq_block_cycles</h3>
<p>Cycles for which the service is blocked by the event device, i.e, the service fails to enqueue to the event device.</p>
<p>Definition at line <b>251</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_enq_end_ts</h3>
<p>Latest timestamp at which the service is unblocked by the event device. The start, end timestamps and block cycles can be used to compute the percentage of cycles the service is blocked by the event device.</p>
<p>Definition at line <b>255</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_intr_packets</h3>
<p>Received packet count for interrupt mode Rx queues</p>
<p>Definition at line <b>261</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_event_buf_count</h3>
<p>Rx event buffered count</p>
<p>Definition at line <b>263</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t rx_event_buf_size</h3>
<p>Rx event buffer size</p>
<p>Definition at line <b>265</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
