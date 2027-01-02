---
title: "rte_pipeline_table_stats(3)"
name: "rte_pipeline_table_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pipeline_table_stats/"
description: "rte_pipeline_table_stats"
---

<p>rte_pipeline_table_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pipeline.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_table_stats stats uint64_t n_pkts_dropped_by_lkp_hit_ah uint64_t n_pkts_dropped_by_lkp_miss_ah uint64_t n_pkts_dropped_lkp_hit uint64_t n_pkts_dropped_lkp_miss</p><h2>Detailed Description</h2>
<p>Pipeline table stats.</p>
<p>Definition at line <b>105</b> of file <b>rte_pipeline.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_table_stats</b> stats</h3>
<p>Table stats.</p>
<p>Definition at line <b>107</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint64_t n_pkts_dropped_by_lkp_hit_ah</h3>
<p>Number of packets dropped by lookup hit action handler.</p>
<p>Definition at line <b>110</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint64_t n_pkts_dropped_by_lkp_miss_ah</h3>
<p>Number of packets dropped by lookup miss action handler.</p>
<p>Definition at line <b>113</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint64_t n_pkts_dropped_lkp_hit</h3>
<p>Number of packets dropped by pipeline in behalf of this table based on action specified in table entry.</p>
<p>Definition at line <b>117</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint64_t n_pkts_dropped_lkp_miss</h3>
<p>Number of packets dropped by pipeline in behalf of this table based on action specified in table entry.</p>
<p>Definition at line <b>121</b> of file <b>rte_pipeline.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
