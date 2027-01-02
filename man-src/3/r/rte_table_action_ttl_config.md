---
title: "rte_table_action_ttl_config(3)"
name: "rte_table_action_ttl_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_ttl_config/"
description: "rte_table_action_ttl_config"
---

<p>rte_table_action_ttl_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>int drop int n_packets_enabled</p><h2>Detailed Description</h2>
<p>RTE_TABLE_ACTION_TTL TTL action configuration (per table action profile).</p>
<p>Definition at line <b>612</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>int drop</h3>
<p>When non-zero, the input packets whose updated IPv4 Time to Live (TTL) field or IPv6 Hop Limit (HL) field is zero are dropped. When zero, the input packets whose updated IPv4 TTL field or IPv6 HL field is zero are forwarded as usual (typically for debugging purpose).</p>
<p>Definition at line <b>619</b> of file <b>rte_table_action.h</b>.</p> <h3>int n_packets_enabled</h3>
<p>When non-zero, the <i>n_packets</i> stats counter for TTL action is enabled, otherwise disabled.</p>

<p><b>See also</b></p>
<p>struct <b>rte_table_action_ttl_counters</b></p>
<p>Definition at line <b>626</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
