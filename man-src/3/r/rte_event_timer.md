---
title: "rte_event_timer(3)"
name: "rte_event_timer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_timer/"
description: "rte_event_timer"
---

<p>rte_event_timer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_timer_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_event ev uint64_t timeout_ticks uint64_t impl_opaque [2] enum rte_event_timer_state state uint8_t user_meta []</p><h2>Detailed Description</h2>
<p>The generic <i></i><b>rte_event_timer</b><i></i><b> structure to hold the event timer attributes for arm and cancel operations.</b></p>
<p>Definition at line <b>476</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_event</b> ev</h3>
<p>Expiry event attributes. On successful event timer timeout, the following attributes will be used to inject the expiry event to the eventdev:</p>
<ul> <li>event_queue_id: Targeted event queue id for expiry events.</li> <li>event_priority: Event priority of the event expiry event in the event queue relative to other events.</li> <li>sched_type: Scheduling type of the expiry event.</li> <li>flow_id: Flow id of the expiry event.</li> <li>op: RTE_EVENT_OP_NEW</li> <li>event_type: RTE_EVENT_TYPE_TIMER</li>
</ul>
<p>Definition at line <b>477</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t timeout_ticks</h3>
<p>Expiry timer ticks expressed in number of <i>timer_ticks_ns</i> from now.</p>
<p><b>See also</b></p>
<p>struct rte_event_timer_adapter_info::adapter_conf::timer_tick_ns</p>
<p>Definition at line <b>490</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint64_t impl_opaque[2]</h3>
<p>Implementation-specific opaque data. An event timer adapter implementation use this field to hold implementation specific values to share between the arm and cancel operations. The application should not modify this field.</p>
<p>Definition at line <b>495</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>enum <b>rte_event_timer_state</b> state</h3>
<p>State of the event timer.</p>
<p>Definition at line <b>501</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint8_t user_meta[]</h3>
<p>Memory to store user specific metadata. The event timer adapter implementation should not modify this area.</p>
<p>Definition at line <b>503</b> of file <b>rte_event_timer_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
