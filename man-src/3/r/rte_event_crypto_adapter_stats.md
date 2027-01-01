---
title: "rte_event_crypto_adapter_stats(3)"
name: "rte_event_crypto_adapter_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_crypto_adapter_stats/"
description: "rte_event_crypto_adapter_stats"
---

<p>rte_event_crypto_adapter_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_crypto_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t event_poll_count uint64_t event_deq_count uint64_t crypto_enq_count uint64_t crypto_enq_fail uint64_t crypto_deq_count uint64_t event_enq_count uint64_t event_enq_retry_count uint64_t event_enq_fail_count</p><h2>Detailed Description</h2>
<p>A structure used to retrieve statistics for an event crypto adapter instance.</p>
<p>Definition at line <b>386</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t event_poll_count</h3>
<p>Event port poll count</p>
<p>Definition at line <b>387</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t event_deq_count</h3>
<p>Event dequeue count</p>
<p>Definition at line <b>389</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t crypto_enq_count</h3>
<p>Cryptodev enqueue count</p>
<p>Definition at line <b>391</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t crypto_enq_fail</h3>
<p>Cryptodev enqueue failed count</p>
<p>Definition at line <b>393</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t crypto_deq_count</h3>
<p>Cryptodev dequeue count</p>
<p>Definition at line <b>395</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t event_enq_count</h3>
<p>Event enqueue count</p>
<p>Definition at line <b>397</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t event_enq_retry_count</h3>
<p>Event enqueue retry count</p>
<p>Definition at line <b>399</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint64_t event_enq_fail_count</h3>
<p>Event enqueue fail count</p>
<p>Definition at line <b>401</b> of file <b>rte_event_crypto_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
