---
title: "rte_event_vector_adapter_conf(3)"
name: "rte_event_vector_adapter_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_vector_adapter_conf/"
description: "rte_event_vector_adapter_conf"
---

<p>rte_event_vector_adapter_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_vector_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t event_dev_id uint32_t socket_id struct rte_event ev struct rte_event ev_fallback uint16_t vector_sz uint64_t vector_timeout_ns struct rte_mempool * vector_mp</p><h2>Detailed Description</h2>
<p>Vector adapter configuration structure</p>
<p>Definition at line <b>136</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t event_dev_id</h3>
<p>Event device identifier</p>
<p>Definition at line <b>137</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint32_t socket_id</h3>
<p>Identifier of socket from which to allocate memory for adapter</p>
<p>Definition at line <b>139</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>struct <b>rte_event</b> ev</h3>
<p>The values from the following event fields will be used when queuing work:</p>
<ul> <li>queue_id: Targeted event queue ID for vector event.</li> <li>event_priority: Event priority of the vector event in the event queue relative to other events.</li> <li>sched_type: Scheduling type for events from this vector adapter.</li> <li>event_type: Event type for the vector event.</li> <li>sub_event_type: Sub event type for the vector event.</li> <li>flow_id: Flow ID for the vectors enqueued to the event queue by the vector adapter.</li>
</ul>
<p>Definition at line <b>141</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>struct <b>rte_event</b> ev_fallback</h3>
<p>The values from the following event fields will be used when aggregation fails and single event is enqueued:</p>
<ul> <li>event_type: Event type for the single event.</li> <li>sub_event_type: Sub event type for the single event.</li> <li>flow_id: Flow ID for the single event.</li>
</ul>
<p>Other fields are taken from <b>rte_event_vector_adapter_conf::ev</b>.</p>
<p>Definition at line <b>154</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint16_t vector_sz</h3>
<p>Indicates the maximum number for enqueued work to combine and form a vector. Should be within vectorization limits of the adapter.</p>
<p><b>See also</b></p>
<p><b>rte_event_vector_adapter_info::min_vector_sz</b></p>
<p><b>rte_event_vector_adapter_info::max_vector_sz</b></p> <p>Definition at line <b>164</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>uint64_t vector_timeout_ns</h3>
<p>Indicates the maximum number of nanoseconds to wait for receiving work. Should be within vectorization limits of the adapter.</p>
<p><b>See also</b></p>
<p>rte_event_vector_adapter_info::min_vector_ns</p>
<p>rte_event_vector_adapter_info::max_vector_ns</p> <p>Definition at line <b>171</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>struct <b>rte_mempool</b>* vector_mp</h3>
<p>Indicates the mempool that should be used for allocating rte_event_vector container.</p>
<p><b>See also</b></p>
<p><b>rte_event_vector_pool_create</b></p>
<p>Definition at line <b>178</b> of file <b>rte_event_vector_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
