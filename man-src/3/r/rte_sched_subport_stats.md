---
title: "rte_sched_subport_stats(3)"
name: "rte_sched_subport_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_sched_subport_stats/"
description: "rte_sched_subport_stats"
---

<p>rte_sched_subport_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_sched.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t n_pkts_tc [RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE] uint64_t n_pkts_tc_dropped [RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE] uint64_t n_bytes_tc [RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE] uint64_t n_bytes_tc_dropped [RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE] uint64_t n_pkts_cman_dropped [RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE]</p><h2>Detailed Description</h2>
<p>Subport statistics</p>
<p>Definition at line <b>234</b> of file <b>rte_sched.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t n_pkts_tc[<b>RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE</b>]</h3>
<p>Number of packets successfully written</p>
<p>Definition at line <b>236</b> of file <b>rte_sched.h</b>.</p> <h3>uint64_t n_pkts_tc_dropped[<b>RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE</b>]</h3>
<p>Number of packets dropped</p>
<p>Definition at line <b>239</b> of file <b>rte_sched.h</b>.</p> <h3>uint64_t n_bytes_tc[<b>RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE</b>]</h3>
<p>Number of bytes successfully written for each traffic class</p>
<p>Definition at line <b>242</b> of file <b>rte_sched.h</b>.</p> <h3>uint64_t n_bytes_tc_dropped[<b>RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE</b>]</h3>
<p>Number of bytes dropped for each traffic class</p>
<p>Definition at line <b>245</b> of file <b>rte_sched.h</b>.</p> <h3>uint64_t n_pkts_cman_dropped[<b>RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE</b>]</h3>
<p>Number of packets dropped by congestion management scheme</p>
<p>Definition at line <b>248</b> of file <b>rte_sched.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
