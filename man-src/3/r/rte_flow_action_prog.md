---
title: "rte_flow_action_prog(3)"
name: "rte_flow_action_prog"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_prog/"
description: "rte_flow_action_prog"
---

<p>rte_flow_action_prog</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint32_t args_num const struct rte_flow_action_prog_argument * args</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice.</p>
<p>RTE_FLOW_ACTION_TYPE_PROG</p>

<p>Program action configuration parameters.</p>

<p>Each action can have zero or more arguments. When <i>args_num</i> is non-zero, the <i>args</i> parameter must point to a valid array of <i>args_num</i> elements.</p>

<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_PROG</b></p>
<p>Definition at line <b>4233</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Action name.</p>
<p>Definition at line <b>4235</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t args_num</h3>
<p>Number of action arguments.</p>
<p>Definition at line <b>4237</b> of file <b>rte_flow.h</b>.</p> <h3>const struct <b>rte_flow_action_prog_argument</b>* args</h3>
<p>Action arguments array.</p>
<p>Definition at line <b>4239</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
