---
title: "rte_event_queue_conf(3)"
name: "rte_event_queue_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_queue_conf/"
description: "rte_event_queue_conf"
---

<p>rte_event_queue_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eventdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t nb_atomic_flows uint32_t nb_atomic_order_sequences uint32_t event_queue_cfg uint8_t schedule_type uint8_t priority uint8_t weight uint8_t affinity</p><h2>Detailed Description</h2>
<p>Event queue configuration structure</p>
<p>Definition at line <b>911</b> of file <b>rte_eventdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t nb_atomic_flows</h3>
<p>The maximum number of active flows this queue can track at any given time.</p>

<p>If the queue is configured for atomic scheduling (by applying the <b>RTE_EVENT_QUEUE_CFG_ALL_TYPES</b> flag to <b>event_queue_cfg</b> or <b>RTE_SCHED_TYPE_ATOMIC</b> flag to <b>schedule_type</b>), then the value must be in the range of [1, <b>nb_event_queue_flows</b>], which was previously provided in <b>rte_event_dev_configure()</b>.</p>

<p>If the queue is not configured for atomic scheduling this value is ignored.</p>
<p>Definition at line <b>912</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t nb_atomic_order_sequences</h3>
<p>The maximum number of outstanding events waiting to be reordered by this queue. In other words, the number of entries in this queue’s reorder buffer. When the number of events in the reorder buffer reaches to <i>nb_atomic_order_sequences</i> then the scheduler cannot schedule the events from this queue and no events will be returned from dequeue until one or more entries are freed up/released.</p>

<p>If the queue is configured for ordered scheduling (by applying the <b>RTE_EVENT_QUEUE_CFG_ALL_TYPES</b> flag to <b>event_queue_cfg</b> or <b>RTE_SCHED_TYPE_ORDERED</b> flag to <b>schedule_type</b>), then the value must be in the range of [1, <b>nb_event_queue_flows</b>], which was previously supplied to <b>rte_event_dev_configure()</b>.</p>

<p>If the queue is not configured for ordered scheduling, then this value is ignored.</p>
<p>Definition at line <b>925</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t event_queue_cfg</h3>
<p>Queue cfg flags(EVENT_QUEUE_CFG_)</p>
<p>Definition at line <b>943</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t schedule_type</h3>
<p>Queue schedule type(RTE_SCHED_TYPE_*).</p>

<p>Valid when <b>RTE_EVENT_QUEUE_CFG_ALL_TYPES</b> flag is not set in <b>event_queue_cfg</b>.</p>

<p>If the <b>RTE_EVENT_QUEUE_CFG_ALL_TYPES</b> flag is set, then this field is ignored.</p>

<p><b>See also</b></p>
<p><b>RTE_SCHED_TYPE_ORDERED</b>, <b>RTE_SCHED_TYPE_ATOMIC</b>, <b>RTE_SCHED_TYPE_PARALLEL</b></p>
<p>Definition at line <b>945</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t priority</h3>
<p>Priority for this event queue relative to other event queues.</p>

<p>The requested priority should in the range of [<b>RTE_EVENT_DEV_PRIORITY_HIGHEST</b>, <b>RTE_EVENT_DEV_PRIORITY_LOWEST</b>]. The implementation shall normalize the requested priority to event device supported priority value.</p>

<p>Valid when the device has <b>RTE_EVENT_DEV_CAP_QUEUE_QOS</b> capability, ignored otherwise</p>
<p>Definition at line <b>955</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t weight</h3>
<p>Weight of the event queue relative to other event queues.</p>

<p>The requested weight should be in the range of [<b>RTE_EVENT_QUEUE_WEIGHT_HIGHEST</b>, <b>RTE_EVENT_QUEUE_WEIGHT_LOWEST</b>]. The implementation shall normalize the requested weight to event device supported weight value.</p>

<p>Valid when the device has <b>RTE_EVENT_DEV_CAP_QUEUE_QOS</b> capability, ignored otherwise.</p>
<p>Definition at line <b>966</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t affinity</h3>
<p>Affinity of the event queue relative to other event queues.</p>

<p>The requested affinity should be in the range of [<b>RTE_EVENT_QUEUE_AFFINITY_HIGHEST</b>, <b>RTE_EVENT_QUEUE_AFFINITY_LOWEST</b>]. The implementation shall normalize the requested affinity to event device supported affinity value.</p>

<p>Valid when the device has <b>RTE_EVENT_DEV_CAP_QUEUE_QOS</b> capability, ignored otherwise.</p>
<p>Definition at line <b>977</b> of file <b>rte_eventdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
