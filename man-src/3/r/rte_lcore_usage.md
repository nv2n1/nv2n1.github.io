---
title: "rte_lcore_usage(3)"
name: "rte_lcore_usage"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_lcore_usage/"
description: "rte_lcore_usage"
---

<p>rte_lcore_usage</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_lcore.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t total_cycles uint64_t busy_cycles</p><h2>Detailed Description</h2>
<p>lcore usage statistics.</p>
<p>Definition at line <b>332</b> of file <b>rte_lcore.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t total_cycles</h3>
<p>The total amount of time that the application has been running on this lcore, in TSC cycles.</p>
<p>Definition at line <b>337</b> of file <b>rte_lcore.h</b>.</p> <h3>uint64_t busy_cycles</h3>
<p>The amount of time the application was busy, handling some workload on this lcore, in TSC cycles.</p>
<p>Definition at line <b>342</b> of file <b>rte_lcore.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
