---
title: "rte_flow_template_table_attr(3)"
name: "rte_flow_template_table_attr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_template_table_attr/"
description: "rte_flow_template_table_attr"
---

<p>rte_flow_template_table_attr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_flow_attr flow_attr uint32_t nb_flows uint32_t specialize enum rte_flow_table_insertion_type insertion_type enum rte_flow_table_hash_func hash_func</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Table attributes.</p>
<p>Definition at line <b>5953</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_flow_attr</b> flow_attr</h3>
<p>Flow attributes to be used in each rule generated from this table.</p>
<p>Definition at line <b>5957</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t nb_flows</h3>
<p>Maximum number of flow rules that this table holds.</p>
<p>Definition at line <b>5961</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t specialize</h3>
<p>Optional hint flags for driver optimization. The effect may vary in the different drivers. The functionality must not rely on the hints. Value is composed with RTE_FLOW_TABLE_SPECIALIZE_* based on application design choices. Misused hints may mislead the driver, it may result in an undefined behavior.</p>
<p>Definition at line <b>5970</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_table_insertion_type</b> insertion_type</h3>
<p>Insertion type for flow rules.</p>
<p>Definition at line <b>5974</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_table_hash_func</b> hash_func</h3>
<p>Hash calculation function for the packet matching.</p>
<p>Definition at line <b>5978</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
