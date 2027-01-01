---
title: "rte_event_vector_adapter(3)"
name: "rte_event_vector_adapter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_vector_adapter/"
description: "rte_event_vector_adapter"
---

<p>rte_event_vector_adapter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_vector_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>rte_event_vector_adapter_enqueue_t enqueue struct rte_event_vector_adapter_data * data const struct event_vector_adapter_ops * ops uint32_t adapter_id uint8_t used: 1</p><h2>Detailed Description</h2>
<p>Vector adapter structure</p>
<p>Definition at line <b>228</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>rte_event_vector_adapter_enqueue_t enqueue</h3>
<p>Pointer to driver enqueue function.</p>
<p>Definition at line <b>229</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>struct rte_event_vector_adapter_data* data</h3>
<p>Pointer to the adapter data</p>
<p>Definition at line <b>231</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>const struct event_vector_adapter_ops* ops</h3>
<p>Functions exported by adapter driver</p>
<p>Definition at line <b>233</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint32_t adapter_id</h3>
<p>Identifier of the adapter instance.</p>
<p>Definition at line <b>236</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint8_t used</h3>
<p>Flag to indicate that this adapter is being used.</p>
<p>Definition at line <b>238</b> of file <b>rte_event_vector_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
