---
title: "rte_event_vector_adapter_stats(3)"
name: "rte_event_vector_adapter_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_vector_adapter_stats/"
description: "rte_event_vector_adapter_stats"
---

<p>rte_event_vector_adapter_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_vector_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t vectorized uint64_t vectors_timedout uint64_t vectors_flushed uint64_t alloc_failures</p><h2>Detailed Description</h2>
<p>Vector adapter statistics structure</p>
<p>Definition at line <b>207</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t vectorized</h3>
<p>Number of events vectorized</p>
<p>Definition at line <b>208</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint64_t vectors_timedout</h3>
<p>Number of timeouts occurred</p>
<p>Definition at line <b>210</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint64_t vectors_flushed</h3>
<p>Number of vectors flushed</p>
<p>Definition at line <b>212</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint64_t alloc_failures</h3>
<p>Number of vector allocation failures</p>
<p>Definition at line <b>214</b> of file <b>rte_event_vector_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
