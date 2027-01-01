---
title: "rte_event(3)"
name: "rte_event"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event/"
description: "rte_event"
---

<p>rte_event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eventdev.h&gt;</code></pre><h2>Detailed Description</h2>
<p>The generic <i></i><b>rte_event</b><i></i><b> structure to hold the event attributes for dequeue and enqueue operation</b></p>
<p>Definition at line <b>1676</b> of file <b>rte_eventdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t flow_id</h3>
<p>Target flow identifier for the enqueue and dequeue operation.</p>

<p>For <b>RTE_SCHED_TYPE_ATOMIC</b>, this field is used to identify a flow for atomicity within a queue &amp; priority level, such that events from each individual flow will only be scheduled to one port at a time.</p>

<p>This field is preserved between enqueue and dequeue when a device reports the <b>RTE_EVENT_DEV_CAP_CARRY_FLOW_ID</b> capability. Otherwise the value is implementation dependent on dequeue.</p>
<p>Definition at line <b>1682</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t sub_event_type</h3>
<p>Sub-event types based on the event source.</p>

<p>This field is preserved between enqueue and dequeue.</p>

<p><b>See also</b></p>
<p><b>RTE_EVENT_TYPE_CPU</b></p>
<p>Definition at line <b>1694</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint32_t event_type</h3>
<p>Event type to classify the event source. (RTE_EVENT_TYPE_*)</p>

<p>This field is preserved between enqueue and dequeue</p>
<p>Definition at line <b>1701</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t op</h3>
<p>The type of event enqueue operation - new/forward/ etc.</p>

<p>This field is <i>not</i> preserved across an instance and is implementation dependent on dequeue.</p>

<p><b>See also</b></p>
<p><b>RTE_EVENT_OP_NEW</b></p>
<p><b>RTE_EVENT_OP_FORWARD</b></p>

<p><b>RTE_EVENT_OP_RELEASE</b></p> <p>Definition at line <b>1706</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t rsvd</h3>
<p>Reserved for future use.</p>

<p>Should be set to zero when initializing event structures.</p>

<p>When forwarding or releasing existing events dequeued from the scheduler, this field can be ignored.</p>
<p>Definition at line <b>1716</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t sched_type</h3>
<p>Scheduler synchronization type (RTE_SCHED_TYPE_*) associated with flow id on a given event queue for the enqueue and dequeue operation.</p>

<p>This field is used to determine the scheduling type for events sent to queues where <b>RTE_EVENT_QUEUE_CFG_ALL_TYPES</b> is configured. For queues where only a single scheduling type is available, this field must be set to match the configured scheduling type.</p>

<p>This field is preserved between enqueue and dequeue.</p>

<p><b>See also</b></p>
<p><b>RTE_SCHED_TYPE_ORDERED</b></p>
<p><b>RTE_SCHED_TYPE_ATOMIC</b></p>

<p><b>RTE_SCHED_TYPE_PARALLEL</b></p> <p>Definition at line <b>1724</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t queue_id</h3>
<p>Targeted event queue identifier for the enqueue or dequeue operation. The value must be less than <b>nb_event_queues</b> which was previously supplied to <b>rte_event_dev_configure()</b>.</p>

<p>This field is preserved between enqueue on dequeue.</p>
<p>Definition at line <b>1741</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t priority</h3>
<p>Event priority relative to other events in the event queue. The requested priority should in the range of [<b>RTE_EVENT_DEV_PRIORITY_HIGHEST</b>, <b>RTE_EVENT_DEV_PRIORITY_LOWEST</b>].</p>

<p>The implementation shall normalize the requested priority to supported priority value. [For devices with where the supported priority range is a power-of-2, the normalization will be done via bit-shifting, so only the highest log2(num_priorities) bits will be used by the event device]</p>

<p>Valid when the device has <b>RTE_EVENT_DEV_CAP_EVENT_QOS</b> capability and this field is preserved between enqueue and dequeue, though with possible loss of precision due to normalization and subsequent de-normalization. (For example, if a device only supports 8 priority levels, only the high 3 bits of this field will be used by that device, and hence only the value of those 3 bits are guaranteed to be preserved between enqueue and dequeue.)</p>

<p>Ignored when device does not support <b>RTE_EVENT_DEV_CAP_EVENT_QOS</b> capability, and it is implementation dependent if this field is preserved between enqueue and dequeue.</p>
<p>Definition at line <b>1749</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t impl_opaque</h3>
<p>Opaque field for event device use.</p>

<p>An event driver implementation may use this field to hold an implementation specific value to share between dequeue and enqueue operation.</p>

<p>The application must not modify this field. Its value is implementation dependent on dequeue, and must be returned unmodified on enqueue when op type is <b>RTE_EVENT_OP_FORWARD</b> or <b>RTE_EVENT_OP_RELEASE</b>. This field is ignored on events with op type <b>RTE_EVENT_OP_NEW</b>.</p>
<p>Definition at line <b>1773</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint64_t u64</h3>
<p>Opaque 64-bit value</p>
<p>Definition at line <b>1791</b> of file <b>rte_eventdev.h</b>.</p> <h3>void* event_ptr</h3>
<p>Opaque event pointer</p>
<p>Definition at line <b>1793</b> of file <b>rte_eventdev.h</b>.</p> <h3>struct <b>rte_mbuf</b>* mbuf</h3>
<p>mbuf pointer if dequeued event is associated with mbuf</p>
<p>Definition at line <b>1795</b> of file <b>rte_eventdev.h</b>.</p> <h3>struct rte_event_vector* vec</h3>
<p>Event vector pointer.</p>
<p>Definition at line <b>1797</b> of file <b>rte_eventdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
