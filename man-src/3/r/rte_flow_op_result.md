---
title: "rte_flow_op_result(3)"
name: "rte_flow_op_result"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_op_result/"
description: "rte_flow_op_result"
---

<p>rte_flow_op_result</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_flow_op_status status void * user_data</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Asynchronous operation result.</p>
<p>Definition at line <b>6386</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_flow_op_status</b> status</h3>
<p>Returns the status of the operation that this completion signals.</p>
<p>Definition at line <b>6390</b> of file <b>rte_flow.h</b>.</p> <h3>void* user_data</h3>
<p>The user data that will be returned on the completion events.</p>
<p>Definition at line <b>6394</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
