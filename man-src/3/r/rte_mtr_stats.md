---
title: "rte_mtr_stats(3)"
name: "rte_mtr_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mtr_stats/"
description: "rte_mtr_stats"
---

<p>rte_mtr_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mtr.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t n_pkts [RTE_COLORS] uint64_t n_bytes [RTE_COLORS] uint64_t n_pkts_dropped uint64_t n_bytes_dropped</p><h2>Detailed Description</h2>
<p>Statistics counters</p>
<p>Definition at line <b>90</b> of file <b>rte_mtr.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t n_pkts[<b>RTE_COLORS</b>]</h3>
<p>Number of packets passed by the policer (per color).</p>
<p>Definition at line <b>92</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t n_bytes[<b>RTE_COLORS</b>]</h3>
<p>Number of bytes passed by the policer (per color).</p>
<p>Definition at line <b>95</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t n_pkts_dropped</h3>
<p>Number of packets dropped by the policer.</p>
<p>Definition at line <b>98</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t n_bytes_dropped</h3>
<p>Number of bytes passed by the policer.</p>
<p>Definition at line <b>101</b> of file <b>rte_mtr.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
