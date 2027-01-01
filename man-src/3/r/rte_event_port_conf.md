---
title: "rte_event_port_conf(3)"
name: "rte_event_port_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_port_conf/"
description: "rte_event_port_conf"
---

<p>rte_event_port_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eventdev.h&gt;</code></pre><h3>Data Fields</h3><p>int32_t new_event_threshold uint16_t dequeue_depth uint16_t enqueue_depth uint32_t event_port_cfg</p><h2>Detailed Description</h2>
<p>Event port configuration structure</p>
<p>Definition at line <b>1178</b> of file <b>rte_eventdev.h</b>.</p> <h2>Field Documentation</h2> <h3>int32_t new_event_threshold</h3>
<p>A backpressure threshold for new event enqueues on this port. Use for <i>closed system</i> event dev where event capacity is limited, and cannot exceed the capacity of the event dev.</p>

<p>Configuring ports with different thresholds can make higher priority traffic less likely to be backpressured. For example, a port used to inject NIC Rx packets into the event dev can have a lower threshold so as not to overwhelm the device, while ports used for worker pools can have a higher threshold. This value cannot exceed the <b>nb_events_limit</b> value which was previously supplied to <b>rte_event_dev_configure()</b>.</p>

<p>This should be set to '-1' for <i>open system</i>, i.e when <b>max_num_events</b> == -1.</p>
<p>Definition at line <b>1179</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint16_t dequeue_depth</h3>
<p>Configure the maximum size of burst dequeues for this event port. This value cannot exceed the <b>nb_event_port_dequeue_depth</b> value which was previously supplied to <b>rte_event_dev_configure()</b>.</p>

<p>Ignored when device does not support the <b>RTE_EVENT_DEV_CAP_BURST_MODE</b> capability.</p>
<p>Definition at line <b>1195</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint16_t enqueue_depth</h3>
<p>Configure the maximum size of burst enqueues to this event port. This value cannot exceed the <b>nb_event_port_enqueue_depth</b> value which was previously supplied to <b>rte_event_dev_configure()</b>.</p>

<p>Ignored when device does not support the <b>RTE_EVENT_DEV_CAP_BURST_MODE</b> capability.</p>
<p>Definition at line <b>1202</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t event_port_cfg</h3>
<p>Port configuration flags(EVENT_PORT_CFG_)</p>
<p>Definition at line <b>1209</b> of file <b>rte_eventdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
