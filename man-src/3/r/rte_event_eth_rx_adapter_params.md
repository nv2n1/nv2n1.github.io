---
title: "rte_event_eth_rx_adapter_params(3)"
name: "rte_event_eth_rx_adapter_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_rx_adapter_params/"
description: "rte_event_eth_rx_adapter_params"
---

<p>rte_event_eth_rx_adapter_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_eth_rx_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t event_buf_size bool use_queue_event_buf</p><h2>Detailed Description</h2>
<p>A structure to hold adapter config params</p>
<p>Definition at line <b>298</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t event_buf_size</h3>
<p>size of event buffer for the adapter. This value is rounded up for better buffer utilization and performance.</p>
<p>Definition at line <b>299</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>bool use_queue_event_buf</h3>
<p>flag to indicate that event buffer is separate for each queue</p>
<p>Definition at line <b>304</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
