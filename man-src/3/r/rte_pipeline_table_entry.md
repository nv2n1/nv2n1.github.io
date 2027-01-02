---
title: "rte_pipeline_table_entry(3)"
name: "rte_pipeline_table_entry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pipeline_table_entry/"
description: "rte_pipeline_table_entry"
---

<p>rte_pipeline_table_entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pipeline.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_pipeline_action action uint8_t action_data []</p><h2>Detailed Description</h2>
<p>Head format for the table entry of any pipeline table. For any given pipeline table, all table entries should have the same size and format. For any given pipeline table, the table entry has to start with a head of this structure, which contains the reserved actions and their associated meta-data, and then optionally continues with user actions and their associated meta-data. As all the currently defined reserved actions are mutually exclusive, only one reserved action can be set per table entry.</p>
<p>Definition at line <b>211</b> of file <b>rte_pipeline.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_pipeline_action</b> action</h3>
<p>Reserved action</p>
<p>Definition at line <b>213</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint32_t port_id</h3>
<p>Output port ID (meta-data for &quot;Send packet to output port&quot; action)</p>
<p>Definition at line <b>218</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint32_t table_id</h3>
<p>Table ID (meta-data for &quot;Send packet to table&quot; action)</p>
<p>Definition at line <b>220</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint8_t action_data[]</h3>
<p>Start of table entry area for user defined actions and meta-data</p>
<p>Definition at line <b>223</b> of file <b>rte_pipeline.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
