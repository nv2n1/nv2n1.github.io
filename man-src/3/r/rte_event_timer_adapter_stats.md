---
title: "rte_event_timer_adapter_stats(3)"
name: "rte_event_timer_adapter_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_timer_adapter_stats/"
description: "rte_event_timer_adapter_stats"
---

<p>rte_event_timer_adapter_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_timer_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t evtim_exp_count uint64_t ev_enq_count uint64_t ev_inv_count uint64_t evtim_retry_count uint64_t adapter_tick_count uint64_t evtim_drop_count</p><h2>Detailed Description</h2>
<p>Event timer adapter stats structure</p>
<p>Definition at line <b>185</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t evtim_exp_count</h3>
<p>Number of event timers that have expired.</p>
<p>Definition at line <b>186</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t ev_enq_count</h3>
<p>Eventdev enqueue count</p>
<p>Definition at line <b>188</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t ev_inv_count</h3>
<p>Invalid expiry event count</p>
<p>Definition at line <b>190</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t evtim_retry_count</h3>
<p>Event timer retry count</p>
<p>Definition at line <b>192</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t adapter_tick_count</h3>
<p>Tick count for the adapter, at its resolution</p>
<p>Definition at line <b>194</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t evtim_drop_count</h3>
<p>event timer expiries dropped</p>
<p>Definition at line <b>196</b> of file <b>rte_event_timer_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
