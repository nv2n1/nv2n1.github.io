---
title: "rte_event_eth_rx_adapter_conf(3)"
name: "rte_event_eth_rx_adapter_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_rx_adapter_conf/"
description: "rte_event_eth_rx_adapter_conf"
---

<p>rte_event_eth_rx_adapter_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_eth_rx_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t event_port_id uint32_t max_nb_rx</p><h2>Detailed Description</h2>
<p>Adapter configuration structure that the adapter configuration callback function is expected to fill out</p>
<p><b>See also</b></p>
<p><b>rte_event_eth_rx_adapter_conf_cb</b></p>
<p>Definition at line <b>118</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t event_port_id</h3>
<p>Event port identifier, the adapter enqueues mbuf events to this port.</p>
<p>Definition at line <b>119</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint32_t max_nb_rx</h3>
<p>The adapter can return early if it has processed at least max_nb_rx mbufs. This isn't treated as a requirement; batching may cause the adapter to process more than max_nb_rx mbufs.</p>
<p>Definition at line <b>123</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
