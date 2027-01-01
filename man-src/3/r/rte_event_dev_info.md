---
title: "rte_event_dev_info(3)"
name: "rte_event_dev_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_dev_info/"
description: "rte_event_dev_info"
---

<p>rte_event_dev_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eventdev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * driver_name struct rte_device * dev uint32_t min_dequeue_timeout_ns uint32_t max_dequeue_timeout_ns uint32_t dequeue_timeout_ns uint8_t max_event_queues uint32_t max_event_queue_flows uint8_t max_event_queue_priority_levels uint8_t max_event_priority_levels uint8_t max_event_ports uint8_t max_event_port_dequeue_depth uint32_t max_event_port_enqueue_depth uint8_t max_event_port_links int32_t max_num_events uint32_t event_dev_cap uint8_t max_single_link_event_port_queue_pairs uint8_t max_profiles_per_port</p><h2>Detailed Description</h2>
<p>Event device information</p>
<p>Definition at line <b>600</b> of file <b>rte_eventdev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* driver_name</h3>
<p>Event driver name.</p>
<p>Definition at line <b>601</b> of file <b>rte_eventdev.h</b>.</p> <h3>struct rte_device* dev</h3>
<p>Device information.</p>
<p>Definition at line <b>602</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t min_dequeue_timeout_ns</h3>
<p>Minimum global dequeue timeout(ns) supported by this device.</p>
<p>Definition at line <b>603</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t max_dequeue_timeout_ns</h3>
<p>Maximum global dequeue timeout(ns) supported by this device.</p>
<p>Definition at line <b>605</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t dequeue_timeout_ns</h3>
<p>Configured global dequeue timeout(ns) for this device.</p>
<p>Definition at line <b>607</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t max_event_queues</h3>
<p>Maximum event queues supported by this device.</p>

<p>This count excludes any queues covered by <b>max_single_link_event_port_queue_pairs</b>.</p>
<p>Definition at line <b>609</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t max_event_queue_flows</h3>
<p>Maximum number of flows within an event queue supported by this device.</p>
<p>Definition at line <b>614</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t max_event_queue_priority_levels</h3>
<p>Maximum number of event queue priority levels supported by this device.</p>

<p>Valid when the device has <b>RTE_EVENT_DEV_CAP_QUEUE_QOS</b> capability.</p>

<p>The implementation shall normalize priority values specified between <b>RTE_EVENT_DEV_PRIORITY_HIGHEST</b> and <b>RTE_EVENT_DEV_PRIORITY_LOWEST</b> to map them internally to this range of priorities. [For devices supporting a power-of-2 number of priority levels, this normalization will be done via a right-shift operation, so only the top log2(max_levels) bits will be used by the event device.]</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_conf.priority</b></p>
<p>Definition at line <b>616</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t max_event_priority_levels</h3>
<p>Maximum number of event priority levels by this device.</p>

<p>Valid when the device has <b>RTE_EVENT_DEV_CAP_EVENT_QOS</b> capability.</p>

<p>The implementation shall normalize priority values specified between <b>RTE_EVENT_DEV_PRIORITY_HIGHEST</b> and <b>RTE_EVENT_DEV_PRIORITY_LOWEST</b> to map them internally to this range of priorities. [For devices supporting a power-of-2 number of priority levels, this normalization will be done via a right-shift operation, so only the top log2(max_levels) bits will be used by the event device.]</p>

<p><b>See also</b></p>
<p><b>rte_event.priority</b></p>
<p>Definition at line <b>630</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t max_event_ports</h3>
<p>Maximum number of event ports supported by this device.</p>

<p>This count excludes any ports covered by <b>max_single_link_event_port_queue_pairs</b>.</p>
<p>Definition at line <b>644</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t max_event_port_dequeue_depth</h3>
<p>Maximum number of events that can be dequeued at a time from an event port on this device.</p>

<p>A device that does not support burst dequeue (<b>RTE_EVENT_DEV_CAP_BURST_MODE</b>) will set this to 1.</p>
<p>Definition at line <b>649</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t max_event_port_enqueue_depth</h3>
<p>Maximum number of events that can be enqueued at a time to an event port on this device.</p>

<p>A device that does not support burst enqueue (<b>RTE_EVENT_DEV_CAP_BURST_MODE</b>) will set this to 1.</p>
<p>Definition at line <b>656</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t max_event_port_links</h3>
<p>Maximum number of queues that can be linked to a single event port on this device.</p>
<p>Definition at line <b>663</b> of file <b>rte_eventdev.h</b>.</p> <h3>int32_t max_num_events</h3>
<p>A <i>closed system</i> event dev has a limit on the number of events it can manage at a time. Once the number of events tracked by an eventdev exceeds this number, any enqueues of NEW events will fail. An <i>open system</i> event dev does not have a limit and will specify this as -1.</p>
<p>Definition at line <b>666</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t event_dev_cap</h3>
<p>Event device capabilities flags (RTE_EVENT_DEV_CAP_*).</p>
<p>Definition at line <b>673</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t max_single_link_event_port_queue_pairs</h3>
<p>Maximum number of event ports and queues, supported by this device, that are optimized for (and only capable of) single-link configurations. These ports and queues are not accounted for in <b>max_event_ports</b> or <b>max_event_queues</b>.</p>
<p>Definition at line <b>675</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t max_profiles_per_port</h3>
<p>Maximum number of event queue link profiles per event port. A device that doesn't support multiple profiles will set this as 1.</p>
<p>Definition at line <b>681</b> of file <b>rte_eventdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
