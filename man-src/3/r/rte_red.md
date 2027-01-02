---
title: "rte_red(3)"
name: "rte_red"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_red/"
description: "rte_red"
---

<p>rte_red</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_red.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t avg uint32_t count uint64_t q_time</p><h2>Detailed Description</h2>
<p>RED run-time data</p>
<p>Definition at line <b>66</b> of file <b>rte_red.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t avg</h3>
<p>Average queue size (avg), scaled in fixed-point format</p>
<p>Definition at line <b>67</b> of file <b>rte_red.h</b>.</p> <h3>uint32_t count</h3>
<p>Number of packets since last marked packet (count)</p>
<p>Definition at line <b>68</b> of file <b>rte_red.h</b>.</p> <h3>uint64_t q_time</h3>
<p>Start of the queue idle time (q_time)</p>
<p>Definition at line <b>69</b> of file <b>rte_red.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
