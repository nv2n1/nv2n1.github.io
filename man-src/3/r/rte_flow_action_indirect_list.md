---
title: "rte_flow_action_indirect_list(3)"
name: "rte_flow_action_indirect_list"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_indirect_list/"
description: "rte_flow_action_indirect_list"
---

<p>rte_flow_action_indirect_list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_flow_action_list_handle * handle const void ** conf</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Configure INDIRECT_LIST flow action.</p>

<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_INDIRECT_LIST</b></p>
<p>Definition at line <b>6694</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_flow_action_list_handle* handle</h3>
<p>Indirect action list handle</p>
<p>Definition at line <b>6696</b> of file <b>rte_flow.h</b>.</p> <h3>const void** conf</h3>
<p>Flow mutable configuration array. NULL if the handle has no flow mutable configuration update. Otherwise, if the handle was created with list A1 / A2 .. An / END size of conf is n. conf[i] points to flow mutable update of Ai in the handle actions list or NULL if Ai has no update.</p>
<p>Definition at line <b>6705</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
