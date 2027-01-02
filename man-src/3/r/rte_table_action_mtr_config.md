---
title: "rte_table_action_mtr_config(3)"
name: "rte_table_action_mtr_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_mtr_config/"
description: "rte_table_action_mtr_config"
---

<p>rte_table_action_mtr_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_table_action_meter_algorithm alg uint32_t n_tc int n_packets_enabled int n_bytes_enabled</p><h2>Detailed Description</h2>
<p>Meter action configuration (per table action profile).</p>
<p>Definition at line <b>287</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_table_action_meter_algorithm</b> alg</h3>
<p>Meter algorithm.</p>
<p>Definition at line <b>289</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t n_tc</h3>
<p>Number of traffic classes. Each traffic class has its own traffic meter and policer instances. Needs to be equal to either 1 or to <i>RTE_TABLE_ACTION_TC_MAX</i>.</p>
<p>Definition at line <b>295</b> of file <b>rte_table_action.h</b>.</p> <h3>int n_packets_enabled</h3>
<p>When non-zero, the <i>n_packets</i> meter stats counter is enabled, otherwise it is disabled.</p>

<p><b>See also</b></p>
<p>struct <b>rte_table_action_mtr_counters_tc</b></p>
<p>Definition at line <b>302</b> of file <b>rte_table_action.h</b>.</p> <h3>int n_bytes_enabled</h3>
<p>When non-zero, the <i>n_bytes</i> meter stats counter is enabled, otherwise it is disabled.</p>

<p><b>See also</b></p>
<p>struct <b>rte_table_action_mtr_counters_tc</b></p>
<p>Definition at line <b>309</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
