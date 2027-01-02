---
title: "rte_table_action_dscp_table_entry(3)"
name: "rte_table_action_dscp_table_entry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_dscp_table_entry/"
description: "rte_table_action_dscp_table_entry"
---

<p>rte_table_action_dscp_table_entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t tc_id uint32_t tc_queue_id enum rte_color color</p><h2>Detailed Description</h2>
<p>Differentiated Services Code Point (DSCP) translation table entry.</p>
<p>Definition at line <b>191</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t tc_id</h3>
<p>Traffic class. Used by the meter or the traffic management actions. Has to be strictly smaller than <i>RTE_TABLE_ACTION_TC_MAX</i>. Traffic class 0 is the highest priority.</p>
<p>Definition at line <b>196</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t tc_queue_id</h3>
<p>Traffic class queue. Used by the traffic management action. Has to be strictly smaller than <i>RTE_TABLE_ACTION_TC_QUEUE_MAX</i>.</p>
<p>Definition at line <b>201</b> of file <b>rte_table_action.h</b>.</p> <h3>enum <b>rte_color</b> color</h3>
<p>Packet color. Used by the meter action as the packet input color for the color aware mode of the traffic metering algorithm.</p>
<p>Definition at line <b>206</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
