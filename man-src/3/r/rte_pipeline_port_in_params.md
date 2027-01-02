---
title: "rte_pipeline_port_in_params(3)"
name: "rte_pipeline_port_in_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pipeline_port_in_params/"
description: "rte_pipeline_port_in_params"
---

<p>rte_pipeline_port_in_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pipeline.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_port_in_ops * ops void * arg_create rte_pipeline_port_in_action_handler f_action void * arg_ah uint32_t burst_size</p><h2>Detailed Description</h2>
<p>Parameters for pipeline input port creation</p>
<p>Definition at line <b>562</b> of file <b>rte_pipeline.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_port_in_ops</b>* ops</h3>
<p>Input port operations (specific to each table type)</p>
<p>Definition at line <b>564</b> of file <b>rte_pipeline.h</b>.</p> <h3>void* arg_create</h3>
<p>Opaque parameter to be passed to create operation when invoked</p>
<p>Definition at line <b>566</b> of file <b>rte_pipeline.h</b>.</p> <h3><b>rte_pipeline_port_in_action_handler</b> f_action</h3>
<p>Callback function to execute the user actions on input packets. Disabled if set to NULL.</p>
<p>Definition at line <b>570</b> of file <b>rte_pipeline.h</b>.</p> <h3>void* arg_ah</h3>
<p>Opaque parameter to be passed to the action handler when invoked</p>
<p>Definition at line <b>572</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint32_t burst_size</h3>
<p>Recommended burst size for the RX operation(in number of pkts)</p>
<p>Definition at line <b>575</b> of file <b>rte_pipeline.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
