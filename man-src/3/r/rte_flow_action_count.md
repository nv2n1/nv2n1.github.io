---
title: "rte_flow_action_count(3)"
name: "rte_flow_action_count"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_count/"
description: "rte_flow_action_count"
---

<p>rte_flow_action_count</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t id</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ACTION_TYPE_COUNT</p>

<p>Adds a counter action to a matched flow.</p>

<p>If more than one count action is specified in a single flow rule, then each action must specify a unique ID.</p>

<p>Counters can be retrieved and reset through <b>rte_flow_query()</b><b>, see </b>struct <b>rte_flow_query_count</b><b>.</b></p>

<p>For ports within the same switch domain then the counter ID namespace extends to all ports within that switch domain.</p>
<p>Definition at line <b>3450</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t id</h3>
<p>Counter ID.</p>
<p>Definition at line <b>3451</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
