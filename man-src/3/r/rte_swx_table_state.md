---
title: "rte_swx_table_state(3)"
name: "rte_swx_table_state"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_table_state/"
description: "rte_swx_table_state"
---

<p>rte_swx_table_state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ctl.h&gt;</code></pre><h3>Data Fields</h3><p>void * obj uint64_t default_action_id uint8_t * default_action_data</p><h2>Detailed Description</h2>
<p>Table state.</p>
<p>Definition at line <b>764</b> of file <b>rte_swx_ctl.h</b>.</p> <h2>Field Documentation</h2> <h3>void* obj</h3>
<p>Table object.</p>
<p>Definition at line <b>766</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint64_t default_action_id</h3>
<p>Action ID of the table default action.</p>
<p>Definition at line <b>769</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint8_t* default_action_data</h3>
<p>Action data of the table default action. Ignored when the action data size is zero; otherwise, action data size bytes are meaningful.</p>
<p>Definition at line <b>774</b> of file <b>rte_swx_ctl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
