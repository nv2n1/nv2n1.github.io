---
title: "rte_table_action_mtr_counters_tc(3)"
name: "rte_table_action_mtr_counters_tc"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_mtr_counters_tc/"
description: "rte_table_action_mtr_counters_tc"
---

<p>rte_table_action_mtr_counters_tc</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t n_packets [RTE_COLORS] uint64_t n_bytes [RTE_COLORS] int n_packets_valid int n_bytes_valid</p><h2>Detailed Description</h2>
<p>Meter action statistics counters per traffic class.</p>
<p>Definition at line <b>266</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t n_packets[<b>RTE_COLORS</b>]</h3>
<p>Number of packets per color at the output of the traffic metering and before the policer actions are executed. Only valid when <i>n_packets_valid</i> is non-zero.</p>
<p>Definition at line <b>271</b> of file <b>rte_table_action.h</b>.</p> <h3>uint64_t n_bytes[<b>RTE_COLORS</b>]</h3>
<p>Number of packet bytes per color at the output of the traffic metering and before the policer actions are executed. Only valid when <i>n_bytes_valid</i> is non-zero.</p>
<p>Definition at line <b>277</b> of file <b>rte_table_action.h</b>.</p> <h3>int n_packets_valid</h3>
<p>When non-zero, the <i>n_packets</i> field is valid.</p>
<p>Definition at line <b>280</b> of file <b>rte_table_action.h</b>.</p> <h3>int n_bytes_valid</h3>
<p>When non-zero, the <i>n_bytes</i> field is valid.</p>
<p>Definition at line <b>283</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
