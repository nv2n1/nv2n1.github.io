---
title: "rte_event_eth_rx_adapter_vector_limits(3)"
name: "rte_event_eth_rx_adapter_vector_limits"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_rx_adapter_vector_limits/"
description: "rte_event_eth_rx_adapter_vector_limits"
---

<p>rte_event_eth_rx_adapter_vector_limits</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_eth_rx_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t min_sz uint16_t max_sz uint8_t log2_sz uint64_t min_timeout_ns uint64_t max_timeout_ns</p><h2>Detailed Description</h2>
<p>A structure used to retrieve eth rx adapter vector limits.</p>
<p>Definition at line <b>272</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t min_sz</h3>
<p>Minimum vector limit configurable.</p>
<p><b>See also</b></p>
<p>rte_event_eth_rx_adapter_event_vector_config::vector_sz</p>
<p>Definition at line <b>273</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint16_t max_sz</h3>
<p>Maximum vector limit configurable.</p>
<p><b>See also</b></p>
<p>rte_event_eth_rx_adapter_event_vector_config::vector_sz</p>
<p>Definition at line <b>277</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint8_t log2_sz</h3>
<p>True if the size configured should be in log2.</p>
<p><b>See also</b></p>
<p>rte_event_eth_rx_adapter_event_vector_config::vector_sz</p>
<p>Definition at line <b>281</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t min_timeout_ns</h3>
<p>Minimum vector timeout configurable.</p>
<p><b>See also</b></p>
<p>rte_event_eth_rx_adapter_event_vector_config::vector_timeout_ns</p>
<p>Definition at line <b>285</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint64_t max_timeout_ns</h3>
<p>Maximum vector timeout configurable.</p>
<p><b>See also</b></p>
<p>rte_event_eth_rx_adapter_event_vector_config::vector_timeout_ns</p>
<p>Definition at line <b>289</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
