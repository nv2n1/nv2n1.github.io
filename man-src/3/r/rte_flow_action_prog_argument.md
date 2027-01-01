---
title: "rte_flow_action_prog_argument(3)"
name: "rte_flow_action_prog_argument"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_prog_argument/"
description: "rte_flow_action_prog_argument"
---

<p>rte_flow_action_prog_argument</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint32_t size const uint8_t * value</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice.</p>
<p>Program action argument configuration parameters.</p>

<p>For each action argument, its <i>size</i> must be non-zero and its <i>value</i> must point to a valid array of <i>size</i> bytes specified in network byte order.</p>

<p><b>See also</b></p>
<p>struct <b>rte_flow_action_prog</b></p>
<p>Definition at line <b>4211</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Argument name.</p>
<p>Definition at line <b>4213</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t size</h3>
<p>Argument size in bytes.</p>
<p>Definition at line <b>4215</b> of file <b>rte_flow.h</b>.</p> <h3>const uint8_t* value</h3>
<p>Argument value.</p>
<p>Definition at line <b>4217</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
