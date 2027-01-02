---
title: "rte_flow_query_age(3)"
name: "rte_flow_query_age"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_query_age/"
description: "rte_flow_query_age"
---

<p>rte_flow_query_age</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t reserved:6 uint32_t aged:1 uint32_t sec_since_last_hit_valid:1 uint32_t sec_since_last_hit:24</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ACTION_TYPE_AGE (query)</p>

<p>Query structure to retrieve the aging status information of a shared AGE action, or a flow rule using the AGE action.</p>
<p>Definition at line <b>3398</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t reserved</h3>
<p>Reserved, must be zero.</p>
<p>Definition at line <b>3399</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t aged</h3>
<p>1 if aging timeout expired, 0 otherwise.</p>
<p>Definition at line <b>3400</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t sec_since_last_hit_valid</h3>
<p>sec_since_last_hit value is valid.</p>
<p>Definition at line <b>3402</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t sec_since_last_hit</h3>
<p>Seconds since last traffic hit.</p>
<p>Definition at line <b>3403</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
