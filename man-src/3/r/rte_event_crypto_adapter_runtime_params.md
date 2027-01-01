---
title: "rte_event_crypto_adapter_runtime_params(3)"
name: "rte_event_crypto_adapter_runtime_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_crypto_adapter_runtime_params/"
description: "rte_event_crypto_adapter_runtime_params"
---

<p>rte_event_crypto_adapter_runtime_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_crypto_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t max_nb uint32_t rsvd [15]</p><h2>Detailed Description</h2>
<p>Adapter runtime configuration parameters</p>
<p>Definition at line <b>262</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t max_nb</h3>
<p>The adapter can return early if it has processed at least max_nb crypto ops. This isn't treated as a requirement; batching may cause the adapter to process more than max_nb crypto ops.</p>

<p><b>rte_event_crypto_adapter_create()</b> configures the adapter with default value of max_nb. <b>rte_event_crypto_adapter_create_ext()</b> configures the adapter with user provided value of max_nb through <b>rte_event_crypto_adapter_conf::max_nb</b> parameter. rte_event_cryptoadapter_runtime_params_set() allows to re-configure max_nb during runtime (after adding at least one queue pair)</p>

<p>This is valid for the devices without RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_OP_FWD or RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_OP_NEW capability.</p>
<p>Definition at line <b>263</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint32_t rsvd[15]</h3>
<p>Reserved fields for future expansion</p>
<p>Definition at line <b>280</b> of file <b>rte_event_crypto_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
