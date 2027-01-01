---
title: "rte_bbdev_stats(3)"
name: "rte_bbdev_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_stats/"
description: "rte_bbdev_stats"
---

<p>rte_bbdev_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t enqueued_count uint64_t dequeued_count uint64_t enqueue_err_count uint64_t dequeue_err_count uint64_t enqueue_warn_count uint64_t dequeue_warn_count uint64_t enqueue_status_count [RTE_BBDEV_ENQ_STATUS_SIZE_MAX] uint64_t acc_offload_cycles uint16_t enqueue_depth_avail</p><h2>Detailed Description</h2>
<p>Device statistics.</p>
<p>Definition at line <b>268</b> of file <b>rte_bbdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t enqueued_count</h3>
<p>Count of all operations enqueued</p>
<p>Definition at line <b>269</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint64_t dequeued_count</h3>
<p>Count of all operations dequeued</p>
<p>Definition at line <b>270</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint64_t enqueue_err_count</h3>
<p>Total error count on operations enqueued</p>
<p>Definition at line <b>272</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint64_t dequeue_err_count</h3>
<p>Total error count on operations dequeued</p>
<p>Definition at line <b>274</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint64_t enqueue_warn_count</h3>
<p>Total warning count on operations enqueued.</p>
<p>Definition at line <b>276</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint64_t dequeue_warn_count</h3>
<p>Total warning count on operations dequeued.</p>
<p>Definition at line <b>278</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint64_t enqueue_status_count[RTE_BBDEV_ENQ_STATUS_SIZE_MAX]</h3>
<p>Total enqueue status count based on <i></i><b>rte_bbdev_enqueue_status</b><i></i><b> enum.</b></p>
<p>Definition at line <b>280</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint64_t acc_offload_cycles</h3>
<p>CPU cycles consumed by the (HW/SW) accelerator device to offload the enqueue request to its internal queues.</p>
<ul> <li>For a HW device this is the cycles consumed in MMIO write</li> <li>For a SW (vdev) device, this is the processing time of the bbdev operation</li>
</ul>
<p>Definition at line <b>287</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t enqueue_depth_avail</h3>
<p>Available number of enqueue batch on that queue.</p>
<p>Definition at line <b>289</b> of file <b>rte_bbdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
