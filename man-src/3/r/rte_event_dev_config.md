---
title: "rte_event_dev_config(3)"
name: "rte_event_dev_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_dev_config/"
description: "rte_event_dev_config"
---

<p>rte_event_dev_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eventdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t dequeue_timeout_ns int32_t nb_events_limit uint8_t nb_event_queues uint8_t nb_event_ports uint32_t nb_event_queue_flows uint32_t nb_event_port_dequeue_depth uint32_t nb_event_port_enqueue_depth uint32_t event_dev_cfg uint8_t nb_single_link_event_port_queues enum rte_event_dev_preschedule_type preschedule_type</p><h2>Detailed Description</h2>
<p>Event device configuration structure</p>
<p>Definition at line <b>768</b> of file <b>rte_eventdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t dequeue_timeout_ns</h3>
<p><b>rte_event_dequeue_burst()</b> timeout on this device. This value should be in the range of <b>min_dequeue_timeout_ns</b> and <b>max_dequeue_timeout_ns</b> returned by <b>rte_event_dev_info_get()</b> The value 0 is allowed, in which case, default dequeue timeout used.</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_DEV_CFG_PER_DEQUEUE_TIMEOUT</b></p>
<p>Definition at line <b>769</b> of file <b>rte_eventdev.h</b>.</p> <h3>int32_t nb_events_limit</h3>
<p>In a <i>closed system</i> this field is the limit on maximum number of events that can be inflight in the eventdev at a given time. The limit is required to ensure that the finite space in a closed system is not exhausted. The value cannot exceed <b>max_num_events</b> returned by <b>rte_event_dev_info_get()</b>.</p>

<p>This value should be set to -1 for <i>open systems</i>, that is, those systems returning -1 in <b>max_num_events</b>.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_conf.new_event_threshold</b></p>
<p>Definition at line <b>777</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t nb_event_queues</h3>
<p>Number of event queues to configure on this device. This value <i>includes</i> any single-link queue-port pairs to be used. This value cannot exceed <b>max_event_queues</b> + <b>max_single_link_event_port_queue_pairs</b> returned by <b>rte_event_dev_info_get()</b>. The number of non-single-link queues i.e. this value less <i>nb_single_link_event_port_queues</i> in this struct, cannot exceed <b>max_event_queues</b></p>
<p>Definition at line <b>790</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t nb_event_ports</h3>
<p>Number of event ports to configure on this device. This value <i>includes</i> any single-link queue-port pairs to be used. This value cannot exceed <b>max_event_ports</b> + <b>max_single_link_event_port_queue_pairs</b> returned by <b>rte_event_dev_info_get()</b>. The number of non-single-link ports i.e. this value less <i>nb_single_link_event_port_queues</i> in this struct, cannot exceed <b>max_event_ports</b></p>
<p>Definition at line <b>800</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t nb_event_queue_flows</h3>
<p>Max number of flows needed for a single event queue on this device. This value cannot exceed <b>max_event_queue_flows</b> returned by <b>rte_event_dev_info_get()</b></p>
<p>Definition at line <b>810</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t nb_event_port_dequeue_depth</h3>
<p>Max number of events that can be dequeued at a time from an event port on this device. This value cannot exceed <b>max_event_port_dequeue_depth</b> returned by <b>rte_event_dev_info_get()</b>. Ignored when device is not RTE_EVENT_DEV_CAP_BURST_MODE capable.</p>
<p><b>See also</b></p>
<p><b>rte_event_port_setup()</b> <b>rte_event_dequeue_burst()</b></p>
<p>Definition at line <b>815</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t nb_event_port_enqueue_depth</h3>
<p>Maximum number of events can be enqueued at a time to an event port on this device. This value cannot exceed <b>max_event_port_enqueue_depth</b> returned by <b>rte_event_dev_info_get()</b>. Ignored when device is not RTE_EVENT_DEV_CAP_BURST_MODE capable.</p>
<p><b>See also</b></p>
<p><b>rte_event_port_setup()</b> <b>rte_event_enqueue_burst()</b></p>
<p>Definition at line <b>822</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t event_dev_cfg</h3>
<p>Event device config flags(RTE_EVENT_DEV_CFG_)</p>
<p>Definition at line <b>829</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t nb_single_link_event_port_queues</h3>
<p>Number of event ports and queues that will be singly-linked to each other. These are a subset of the overall event ports and queues; this value cannot exceed <i>nb_event_ports</i> or <i>nb_event_queues</i>. If the device has ports and queues that are optimized for single-link usage, this field is a hint for how many to allocate; otherwise, regular event ports and queues will be used.</p>
<p>Definition at line <b>831</b> of file <b>rte_eventdev.h</b>.</p> <h3>enum <b>rte_event_dev_preschedule_type</b> preschedule_type</h3>
<p>Event pre-schedule type to use across the event device, if supported.</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_DEV_CAP_EVENT_PRESCHEDULE</b></p>
<p><b>RTE_EVENT_DEV_CAP_EVENT_PRESCHEDULE_ADAPTIVE</b></p> <p>Definition at line <b>839</b> of file <b>rte_eventdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
