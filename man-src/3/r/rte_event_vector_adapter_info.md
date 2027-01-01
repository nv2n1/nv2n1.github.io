---
title: "rte_event_vector_adapter_info(3)"
name: "rte_event_vector_adapter_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_vector_adapter_info/"
description: "rte_event_vector_adapter_info"
---

<p>rte_event_vector_adapter_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_vector_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t max_vector_adapters_per_event_queue uint16_t min_vector_sz uint16_t max_vector_sz uint64_t min_vector_timeout_ns uint64_t max_vector_timeout_ns uint8_t log2_sz</p><h2>Detailed Description</h2>
<p>Vector adapter info structure</p>
<p>Definition at line <b>189</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t max_vector_adapters_per_event_queue</h3>
<p>Maximum number of vector adapters configurable</p>
<p>Definition at line <b>190</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint16_t min_vector_sz</h3>
<p>Minimum vector size configurable</p>
<p>Definition at line <b>192</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint16_t max_vector_sz</h3>
<p>Maximum vector size configurable</p>
<p>Definition at line <b>194</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint64_t min_vector_timeout_ns</h3>
<p>Minimum vector timeout configurable</p>
<p>Definition at line <b>196</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint64_t max_vector_timeout_ns</h3>
<p>Maximum vector timeout configurable</p>
<p>Definition at line <b>198</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint8_t log2_sz</h3>
<p>True if the size configured should be in log2.</p>
<p>Definition at line <b>200</b> of file <b>rte_event_vector_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
