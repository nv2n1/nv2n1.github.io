---
title: "rte_port_eventdev_writer_nodrop_params(3)"
name: "rte_port_eventdev_writer_nodrop_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_eventdev_writer_nodrop_params/"
description: "rte_port_eventdev_writer_nodrop_params"
---

<p>rte_port_eventdev_writer_nodrop_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_eventdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t eventdev_id uint16_t port_id uint16_t queue_id uint32_t enq_burst_sz uint8_t sched_type uint8_t evt_op uint32_t n_retries</p><h2>Detailed Description</h2>
<p>Event_writer_nodrop port parameters.</p>
<p>Definition at line <b>64</b> of file <b>rte_port_eventdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t eventdev_id</h3>
<p>Eventdev Device ID.</p>
<p>Definition at line <b>66</b> of file <b>rte_port_eventdev.h</b>.</p> <h3>uint16_t port_id</h3>
<p>Eventdev Port ID.</p>
<p>Definition at line <b>69</b> of file <b>rte_port_eventdev.h</b>.</p> <h3>uint16_t queue_id</h3>
<p>Eventdev Queue ID.</p>
<p>Definition at line <b>72</b> of file <b>rte_port_eventdev.h</b>.</p> <h3>uint32_t enq_burst_sz</h3>
<p>Burst size to eventdev interface.</p>
<p>Definition at line <b>75</b> of file <b>rte_port_eventdev.h</b>.</p> <h3>uint8_t sched_type</h3>
<p>Scheduler synchronization type (RTE_SCHED_TYPE_*)</p>
<p>Definition at line <b>78</b> of file <b>rte_port_eventdev.h</b>.</p> <h3>uint8_t evt_op</h3>
<p>The type of eventdev enqueue operation - new/forward/release</p>
<p>Definition at line <b>81</b> of file <b>rte_port_eventdev.h</b>.</p> <h3>uint32_t n_retries</h3>
<p>Maximum number of retries, 0 for no limit.</p>
<p>Definition at line <b>84</b> of file <b>rte_port_eventdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
