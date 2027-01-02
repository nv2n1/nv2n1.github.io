---
title: "rte_swx_match_field_params(3)"
name: "rte_swx_match_field_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_match_field_params/"
description: "rte_swx_match_field_params"
---

<p>rte_swx_match_field_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_pipeline.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name enum rte_swx_table_match_type match_type</p><h2>Detailed Description</h2>
<p>Match field parameters.</p>
<p>Definition at line <b>641</b> of file <b>rte_swx_pipeline.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Match field name. Must be either a field of one of the registered packet headers (&quot;h.header.field&quot;) or a field of the registered meta-data (&quot;m.field&quot;).</p>
<p>Definition at line <b>646</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>enum <b>rte_swx_table_match_type</b> match_type</h3>
<p>Match type of the field.</p>
<p>Definition at line <b>649</b> of file <b>rte_swx_pipeline.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
