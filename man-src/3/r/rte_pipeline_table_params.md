---
title: "rte_pipeline_table_params(3)"
name: "rte_pipeline_table_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pipeline_table_params/"
description: "rte_pipeline_table_params"
---

<p>rte_pipeline_table_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pipeline.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_table_ops * ops void * arg_create rte_pipeline_table_action_handler_hit f_action_hit rte_pipeline_table_action_handler_miss f_action_miss void * arg_ah uint32_t action_data_size</p><h2>Detailed Description</h2>
<p>Parameters for pipeline table creation. Action handlers have to be either both enabled or both disabled (they can be disabled by setting them to NULL).</p>
<p>Definition at line <b>301</b> of file <b>rte_pipeline.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_table_ops</b>* ops</h3>
<p>Table operations (specific to each table type)</p>
<p>Definition at line <b>303</b> of file <b>rte_pipeline.h</b>.</p> <h3>void* arg_create</h3>
<p>Opaque param to be passed to the table create operation when invoked</p>
<p>Definition at line <b>306</b> of file <b>rte_pipeline.h</b>.</p> <h3><b>rte_pipeline_table_action_handler_hit</b> f_action_hit</h3>
<p>Callback function to execute the user actions on input packets in case of lookup hit</p>
<p>Definition at line <b>309</b> of file <b>rte_pipeline.h</b>.</p> <h3><b>rte_pipeline_table_action_handler_miss</b> f_action_miss</h3>
<p>Callback function to execute the user actions on input packets in case of lookup miss</p>
<p>Definition at line <b>312</b> of file <b>rte_pipeline.h</b>.</p> <h3>void* arg_ah</h3>
<p>Opaque parameter to be passed to lookup hit and/or lookup miss action handlers when invoked</p>
<p>Definition at line <b>316</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint32_t action_data_size</h3>
<p>Memory size to be reserved per table entry for storing the user actions and their meta-data</p>
<p>Definition at line <b>319</b> of file <b>rte_pipeline.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
