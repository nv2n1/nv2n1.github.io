---
title: "rte_event_timer_adapter_info(3)"
name: "rte_event_timer_adapter_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_timer_adapter_info/"
description: "rte_event_timer_adapter_info"
---

<p>rte_event_timer_adapter_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_timer_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t min_resolution_ns uint64_t max_tmo_ns struct rte_event_timer_adapter_conf conf uint32_t caps int16_t event_dev_port_id</p><h2>Detailed Description</h2>
<p>Timer adapter info structure.</p>
<p>Definition at line <b>282</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t min_resolution_ns</h3>
<p>Minimum timer adapter resolution in ns</p>
<p>Definition at line <b>283</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t max_tmo_ns</h3>
<p>Maximum timer timeout(expire) in ns</p>
<p>Definition at line <b>285</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>struct <b>rte_event_timer_adapter_conf</b> conf</h3>
<p>Configured timer adapter attributes</p>
<p>Definition at line <b>287</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint32_t caps</h3>
<p>Event timer adapter capabilities</p>
<p>Definition at line <b>289</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>int16_t event_dev_port_id</h3>
<p>Event device port ID, if applicable</p>
<p>Definition at line <b>291</b> of file <b>rte_event_timer_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
