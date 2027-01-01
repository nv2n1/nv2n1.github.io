---
title: "rte_event_timer_adapter_conf(3)"
name: "rte_event_timer_adapter_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_timer_adapter_conf/"
description: "rte_event_timer_adapter_conf"
---

<p>rte_event_timer_adapter_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_timer_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t event_dev_id uint16_t timer_adapter_id uint32_t socket_id enum rte_event_timer_adapter_clk_src clk_src uint64_t timer_tick_ns uint64_t max_tmo_ns uint64_t nb_timers uint64_t flags</p><h2>Detailed Description</h2>
<p>Timer adapter configuration structure</p>
<p>Definition at line <b>163</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t event_dev_id</h3>
<p>Event device identifier</p>
<p>Definition at line <b>164</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint16_t timer_adapter_id</h3>
<p>Event timer adapter identifier</p>
<p>Definition at line <b>166</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint32_t socket_id</h3>
<p>Identifier of socket from which to allocate memory for adapter</p>
<p>Definition at line <b>168</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>enum <b>rte_event_timer_adapter_clk_src</b> clk_src</h3>
<p>Clock source for timer adapter</p>
<p>Definition at line <b>170</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t timer_tick_ns</h3>
<p>Timer adapter resolution in ns</p>
<p>Definition at line <b>172</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t max_tmo_ns</h3>
<p>Maximum timer timeout(expiry) in ns</p>
<p>Definition at line <b>174</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t nb_timers</h3>
<p>Total number of timers per adapter</p>
<p>Definition at line <b>176</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t flags</h3>
<p>Timer adapter config flags (RTE_EVENT_TIMER_ADAPTER_F_*)</p>
<p>Definition at line <b>178</b> of file <b>rte_event_timer_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
