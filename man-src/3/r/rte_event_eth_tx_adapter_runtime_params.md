---
title: "rte_event_eth_tx_adapter_runtime_params(3)"
name: "rte_event_eth_tx_adapter_runtime_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_tx_adapter_runtime_params/"
description: "rte_event_eth_tx_adapter_runtime_params"
---

<p>rte_event_eth_tx_adapter_runtime_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_eth_tx_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t max_nb_tx uint16_t flush_threshold uint16_t rsvd [29]</p><h2>Detailed Description</h2>
<p>Adapter runtime configuration parameters</p>
<p>Definition at line <b>112</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t max_nb_tx</h3>
<p>The adapter can return early if it has processed at least max_nb_tx mbufs. This isn't treated as a requirement; batching may cause the adapter to process more than max_nb_tx mbufs.</p>

<p><b>rte_event_eth_tx_adapter_create()</b> configures the adapter with default value of max_nb_tx. <b>rte_event_eth_tx_adapter_create_ext()</b> configures the adapter with user provided value of max_nb_tx through <b>rte_event_eth_tx_adapter_conf::max_nb_tx</b> parameter. <b>rte_event_eth_tx_adapter_runtime_params_set()</b> allows to re-configure max_nb_tx during runtime (after adding at least one queue)</p>

<p>This is valid for the devices without RTE_EVENT_ETH_TX_ADAPTER_CAP_INTERNAL_PORT capability.</p>
<p>Definition at line <b>113</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h3>uint16_t flush_threshold</h3>
<p>the number of service function iteration count to flush buffered packets.</p>

<p>This is valid for the devices without RTE_EVENT_ETH_TX_ADAPTER_CAP_INTERNAL_PORT capability.</p>
<p>Definition at line <b>129</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h3>uint16_t rsvd[29]</h3>
<p>Reserved fields for future expansion</p>
<p>Definition at line <b>136</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
