---
title: "rte_event_eth_tx_adapter_conf(3)"
name: "rte_event_eth_tx_adapter_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_tx_adapter_conf/"
description: "rte_event_eth_tx_adapter_conf"
---

<p>rte_event_eth_tx_adapter_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_eth_tx_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t event_port_id uint32_t max_nb_tx</p><h2>Detailed Description</h2>
<p>Adapter configuration structure</p>

<p><b>See also</b></p>
<p><b>rte_event_eth_tx_adapter_create_ext</b></p>
<p><b>rte_event_eth_tx_adapter_conf_cb</b></p> <p>Definition at line <b>96</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t event_port_id</h3>
<p>Event port identifier, the adapter service function dequeues mbuf events from this port.</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_ETH_RX_ADAPTER_CAP_INTERNAL_PORT</b></p>
<p>Definition at line <b>97</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h3>uint32_t max_nb_tx</h3>
<p>The adapter can return early if it has processed at least max_nb_tx mbufs. This isn't treated as a requirement; batching may cause the adapter to process more than max_nb_tx mbufs.</p>
<p>Definition at line <b>102</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
