---
title: "rte_event_crypto_adapter_vector_limits(3)"
name: "rte_event_crypto_adapter_vector_limits"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_crypto_adapter_vector_limits/"
description: "rte_event_crypto_adapter_vector_limits"
---

<p>rte_event_crypto_adapter_vector_limits</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_crypto_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t min_sz uint16_t max_sz uint8_t log2_sz uint64_t min_timeout_ns uint64_t max_timeout_ns</p><h2>Detailed Description</h2>
<p>A structure used to retrieve event crypto adapter vector limits.</p>
<p>Definition at line <b>333</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t min_sz</h3>
<p>Minimum vector limit configurable.</p>
<p><b>See also</b></p>
<p><b>rte_event_crypto_adapter_queue_conf::vector_sz</b></p>
<p>Definition at line <b>334</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint16_t max_sz</h3>
<p>Maximum vector limit configurable.</p>
<p><b>See also</b></p>
<p><b>rte_event_crypto_adapter_queue_conf::vector_sz</b></p>
<p>Definition at line <b>338</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint8_t log2_sz</h3>
<p>True if the size configured should be in log2.</p>
<p><b>See also</b></p>
<p><b>rte_event_crypto_adapter_queue_conf::vector_sz</b></p>
<p>Definition at line <b>342</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t min_timeout_ns</h3>
<p>Minimum vector timeout configurable.</p>
<p><b>See also</b></p>
<p><b>rte_event_crypto_adapter_queue_conf::vector_timeout_ns</b></p>
<p>Definition at line <b>346</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t max_timeout_ns</h3>
<p>Maximum vector timeout configurable.</p>
<p><b>See also</b></p>
<p><b>rte_event_crypto_adapter_queue_conf::vector_timeout_ns</b></p>
<p>Definition at line <b>350</b> of file <b>rte_event_crypto_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
