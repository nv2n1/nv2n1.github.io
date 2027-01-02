---
title: "rte_tm_node_stats(3)"
name: "rte_tm_node_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tm_node_stats/"
description: "rte_tm_node_stats"
---

<p>rte_tm_node_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tm.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t n_pkts uint64_t n_bytes struct { uint64_t n_pkts_dropped [RTE_COLORS] uint64_t n_bytes_dropped [RTE_COLORS] uint64_t n_pkts_queued uint64_t n_bytes_queued } leaf</p><h2>Detailed Description</h2>
<p>Node statistics counters</p>
<p>Definition at line <b>130</b> of file <b>rte_tm.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t n_pkts</h3>
<p>Number of packets scheduled from current node.</p>
<p>Definition at line <b>132</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t n_bytes</h3>
<p>Number of bytes scheduled from current node.</p>
<p>Definition at line <b>135</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t n_pkts_dropped[<b>RTE_COLORS</b>]</h3>
<p>Number of packets dropped by current leaf node per each color.</p>
<p>Definition at line <b>142</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t n_bytes_dropped[<b>RTE_COLORS</b>]</h3>
<p>Number of bytes dropped by current leaf node per each color.</p>
<p>Definition at line <b>147</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t n_pkts_queued</h3>
<p>Number of packets currently waiting in the packet queue of current leaf node.</p>
<p>Definition at line <b>152</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t n_bytes_queued</h3>
<p>Number of bytes currently waiting in the packet queue of current leaf node.</p>
<p>Definition at line <b>157</b> of file <b>rte_tm.h</b>.</p> <h3>struct { ... } leaf</h3>
<p>Statistics counters for leaf nodes only.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
