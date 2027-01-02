---
title: "rte_table_action_stats_config(3)"
name: "rte_table_action_stats_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_stats_config/"
description: "rte_table_action_stats_config"
---

<p>rte_table_action_stats_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>int n_packets_enabled int n_bytes_enabled</p><h2>Detailed Description</h2>
<p>RTE_TABLE_ACTION_STATS Stats action configuration (per table action profile).</p>
<p>Definition at line <b>650</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>int n_packets_enabled</h3>
<p>When non-zero, the <i>n_packets</i> stats counter is enabled, otherwise disabled.</p>

<p><b>See also</b></p>
<p>struct <b>rte_table_action_stats_counters</b></p>
<p>Definition at line <b>656</b> of file <b>rte_table_action.h</b>.</p> <h3>int n_bytes_enabled</h3>
<p>When non-zero, the <i>n_bytes</i> stats counter is enabled, otherwise disabled.</p>

<p><b>See also</b></p>
<p>struct <b>rte_table_action_stats_counters</b></p>
<p>Definition at line <b>663</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
