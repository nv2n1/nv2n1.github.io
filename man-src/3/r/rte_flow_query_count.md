---
title: "rte_flow_query_count(3)"
name: "rte_flow_query_count"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_query_count/"
description: "rte_flow_query_count"
---

<p>rte_flow_query_count</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t reset:1 uint32_t hits_set:1 uint32_t bytes_set:1 uint32_t reserved:29 uint64_t hits uint64_t bytes</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ACTION_TYPE_COUNT (query)</p>

<p>Query structure to retrieve and reset flow rule counters.</p>
<p>Definition at line <b>3459</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t reset</h3>
<p>Reset counters after query [in].</p>
<p>Definition at line <b>3460</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t hits_set</h3>
<p>hits field is set [out].</p>
<p>Definition at line <b>3461</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t bytes_set</h3>
<p>bytes field is set [out].</p>
<p>Definition at line <b>3462</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved, must be zero [in, out].</p>
<p>Definition at line <b>3463</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t hits</h3>
<p>Number of hits for this rule [out].</p>
<p>Definition at line <b>3464</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t bytes</h3>
<p>Number of bytes through this rule [out].</p>
<p>Definition at line <b>3465</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
