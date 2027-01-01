---
title: "rte_event_eth_rx_adapter_runtime_params(3)"
name: "rte_event_eth_rx_adapter_runtime_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_rx_adapter_runtime_params/"
description: "rte_event_eth_rx_adapter_runtime_params"
---

<p>rte_event_eth_rx_adapter_runtime_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_eth_rx_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t max_nb_rx uint32_t rsvd [15]</p><h2>Detailed Description</h2>
<p>Adapter runtime configuration parameters</p>
<p>Definition at line <b>311</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t max_nb_rx</h3>
<p>The adapter can return early if it has processed at least max_nb_rx mbufs. This isn't treated as a requirement; batching may cause the adapter to process more than max_nb_rx mbufs.</p>

<p><b>rte_event_eth_rx_adapter_create()</b> or rte_event_eth_adapter_create_with_params() configures the adapter with default value of max_nb_rx. <b>rte_event_eth_rx_adapter_create_ext()</b> configures the adapter with user provided value of max_nb_rx through <b>rte_event_eth_rx_adapter_conf::max_nb_rx</b> parameter. <b>rte_event_eth_rx_adapter_runtime_params_set()</b> allows to re-configure max_nb_rx during runtime (after adding at least one queue)</p>

<p>This is valid for the devices without RTE_EVENT_ETH_RX_ADAPTER_CAP_INTERNAL_PORT capability.</p>
<p>Definition at line <b>312</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>uint32_t rsvd[15]</h3>
<p>Reserved fields for future use</p>
<p>Definition at line <b>329</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
