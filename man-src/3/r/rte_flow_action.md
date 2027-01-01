---
title: "rte_flow_action(3)"
name: "rte_flow_action"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action/"
description: "rte_flow_action"
---

<p>rte_flow_action</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_flow_action_type type const void * conf</p><h2>Detailed Description</h2>
<p>Definition of a single action.</p>

<p>A list of actions is terminated by a END action.</p>

<p>For simple actions without a configuration object, conf remains NULL.</p>
<p>Definition at line <b>4291</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_flow_action_type</b> type</h3>
<p>Action type.</p>
<p>Definition at line <b>4292</b> of file <b>rte_flow.h</b>.</p> <h3>const void* conf</h3>
<p>Pointer to action configuration object.</p>
<p>Definition at line <b>4293</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
