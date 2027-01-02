---
title: "rte_pipeline_port_out_params(3)"
name: "rte_pipeline_port_out_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pipeline_port_out_params/"
description: "rte_pipeline_port_out_params"
---

<p>rte_pipeline_port_out_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pipeline.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_port_out_ops * ops void * arg_create rte_pipeline_port_out_action_handler f_action void * arg_ah</p><h2>Detailed Description</h2>
<p>Parameters for pipeline output port creation. The action handlers have to be either both enabled or both disabled (by setting them to NULL). When enabled, the pipeline selects between them at different moments, based on the number of packets that have to be sent to the same output port.</p>
<p>Definition at line <b>697</b> of file <b>rte_pipeline.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_port_out_ops</b>* ops</h3>
<p>Output port operations (specific to each table type)</p>
<p>Definition at line <b>699</b> of file <b>rte_pipeline.h</b>.</p> <h3>void* arg_create</h3>
<p>Opaque parameter to be passed to create operation when invoked</p>
<p>Definition at line <b>701</b> of file <b>rte_pipeline.h</b>.</p> <h3><b>rte_pipeline_port_out_action_handler</b> f_action</h3>
<p>Callback function executing the user actions on bust of input packets</p>
<p>Definition at line <b>705</b> of file <b>rte_pipeline.h</b>.</p> <h3>void* arg_ah</h3>
<p>Opaque parameter to be passed to the action handler when invoked</p>
<p>Definition at line <b>707</b> of file <b>rte_pipeline.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
