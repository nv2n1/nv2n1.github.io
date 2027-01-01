---
title: "rte_event_crypto_adapter_queue_conf(3)"
name: "rte_event_crypto_adapter_queue_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_crypto_adapter_queue_conf/"
description: "rte_event_crypto_adapter_queue_conf"
---

<p>rte_event_crypto_adapter_queue_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_crypto_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t flags struct rte_event ev uint16_t vector_sz uint64_t vector_timeout_ns struct rte_mempool * vector_mp</p><h2>Detailed Description</h2>
<p>Adapter queue configuration structure</p>
<p>Definition at line <b>293</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t flags</h3>
<p>Flags for handling crypto operations</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_CRYPTO_ADAPTER_EVENT_VECTOR</b></p>
<p>Definition at line <b>294</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>struct <b>rte_event</b> ev</h3>
<p>If HW supports cryptodev queue pair to event queue binding, application is expected to fill in event information.</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_QP_EV_BIND</b></p>
<p>Definition at line <b>298</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint16_t vector_sz</h3>
<p>Indicates the maximum number for crypto operations to combine and form a vector.</p>
<p><b>See also</b></p>
<p><b>rte_event_crypto_adapter_vector_limits::min_sz</b></p>
<p><b>rte_event_crypto_adapter_vector_limits::max_sz</b> Valid when <b>RTE_EVENT_CRYPTO_ADAPTER_EVENT_VECTOR</b> flag is set in</p>

<p><b>rte_event_crypto_adapter_queue_conf::flags</b></p> <p>Definition at line <b>303</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t vector_timeout_ns</h3>
<p>Indicates the maximum number of nanoseconds to wait for aggregating crypto operations. Should be within vectorization limits of the adapter</p>
<p><b>See also</b></p>
<p><b>rte_event_crypto_adapter_vector_limits::min_timeout_ns</b></p>
<p><b>rte_event_crypto_adapter_vector_limits::max_timeout_ns</b> Valid when <b>RTE_EVENT_CRYPTO_ADAPTER_EVENT_VECTOR</b> flag is set in</p>

<p><b>rte_event_crypto_adapter_queue_conf::flags</b></p> <p>Definition at line <b>311</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>struct <b>rte_mempool</b>* vector_mp</h3>
<p>Indicates the mempool that should be used for allocating rte_event_vector container. Should be created by using <b>rte_event_vector_pool_create</b><b>. Valid when RTE_EVENT_CRYPTO_ADAPTER_EVENT_VECTOR flag is set in</b></p>
<p><b>See also</b></p>
<p><b>rte_event_crypto_adapter_queue_conf::flags</b>.</p>
<p>Definition at line <b>321</b> of file <b>rte_event_crypto_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
