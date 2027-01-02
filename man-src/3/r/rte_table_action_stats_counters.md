---
title: "rte_table_action_stats_counters(3)"
name: "rte_table_action_stats_counters"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_stats_counters/"
description: "rte_table_action_stats_counters"
---

<p>rte_table_action_stats_counters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t n_packets uint64_t n_bytes int n_packets_valid int n_bytes_valid</p><h2>Detailed Description</h2>
<p>Stats action counters (per table rule).</p>
<p>Definition at line <b>682</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t n_packets</h3>
<p>Number of packets. Valid only when <i>n_packets_valid</i> is non-zero.</p>
<p>Definition at line <b>684</b> of file <b>rte_table_action.h</b>.</p> <h3>uint64_t n_bytes</h3>
<p>Number of bytes. Valid only when <i>n_bytes_valid</i> is non-zero.</p>
<p>Definition at line <b>687</b> of file <b>rte_table_action.h</b>.</p> <h3>int n_packets_valid</h3>
<p>When non-zero, the <i>n_packets</i> field is valid, otherwise invalid.</p>
<p>Definition at line <b>690</b> of file <b>rte_table_action.h</b>.</p> <h3>int n_bytes_valid</h3>
<p>When non-zero, the <i>n_bytes</i> field is valid, otherwise invalid.</p>
<p>Definition at line <b>693</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
