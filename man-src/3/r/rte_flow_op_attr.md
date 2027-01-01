---
title: "rte_flow_op_attr(3)"
name: "rte_flow_op_attr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_op_attr/"
description: "rte_flow_op_attr"
---

<p>rte_flow_op_attr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t postpone:1</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Asynchronous operation attributes.</p>
<p>Definition at line <b>6104</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t postpone</h3>
<p>When set, the requested action will not be sent to the HW immediately. The application must call the rte_flow_queue_push to actually send it.</p>
<p>Definition at line <b>6109</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
