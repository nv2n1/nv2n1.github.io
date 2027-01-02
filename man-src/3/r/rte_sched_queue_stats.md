---
title: "rte_sched_queue_stats(3)"
name: "rte_sched_queue_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_sched_queue_stats/"
description: "rte_sched_queue_stats"
---

<p>rte_sched_queue_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_sched.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t n_pkts uint64_t n_pkts_dropped uint64_t n_pkts_cman_dropped uint64_t n_bytes uint64_t n_bytes_dropped</p><h2>Detailed Description</h2>
<p>Queue statistics</p>
<p>Definition at line <b>252</b> of file <b>rte_sched.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t n_pkts</h3>
<p>Packets successfully written</p>
<p>Definition at line <b>254</b> of file <b>rte_sched.h</b>.</p> <h3>uint64_t n_pkts_dropped</h3>
<p>Packets dropped</p>
<p>Definition at line <b>257</b> of file <b>rte_sched.h</b>.</p> <h3>uint64_t n_pkts_cman_dropped</h3>
<p>Packets dropped by congestion management scheme</p>
<p>Definition at line <b>260</b> of file <b>rte_sched.h</b>.</p> <h3>uint64_t n_bytes</h3>
<p>Bytes successfully written</p>
<p>Definition at line <b>263</b> of file <b>rte_sched.h</b>.</p> <h3>uint64_t n_bytes_dropped</h3>
<p>Bytes dropped</p>
<p>Definition at line <b>266</b> of file <b>rte_sched.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
