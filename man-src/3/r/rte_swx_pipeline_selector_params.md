---
title: "rte_swx_pipeline_selector_params(3)"
name: "rte_swx_pipeline_selector_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_pipeline_selector_params/"
description: "rte_swx_pipeline_selector_params"
---

<p>rte_swx_pipeline_selector_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_pipeline.h&gt;</code></pre><h3>Data Fields</h3><p>const char * group_id_field_name const char ** selector_field_names uint32_t n_selector_fields const char * member_id_field_name uint32_t n_groups_max uint32_t n_members_per_group_max</p><h2>Detailed Description</h2>
<p>Pipeline selector table parameters.</p>
<p>Definition at line <b>752</b> of file <b>rte_swx_pipeline.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* group_id_field_name</h3>
<p>The group ID field. Input into the selection operation. Restriction: This field must be a meta-data field.</p>
<p>Definition at line <b>756</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>const char** selector_field_names</h3>
<p>The set of fields used to select (through a hashing scheme) the member within the current group. Inputs into the selection operation. Restriction: All the selector fields must be part of the same struct, i.e. part of the same header or part of the meta-data structure.</p>
<p>Definition at line <b>763</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>uint32_t n_selector_fields</h3>
<p>The number of selector fields. Must be non-zero.</p>
<p>Definition at line <b>766</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>const char* member_id_field_name</h3>
<p>The member ID field. Output from the selection operation. Restriction: This field must be a meta-data field.</p>
<p>Definition at line <b>771</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>uint32_t n_groups_max</h3>
<p>Maximum number of groups. Must be non-zero.</p>
<p>Definition at line <b>774</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>uint32_t n_members_per_group_max</h3>
<p>Maximum number of members per group. Must be non-zero.</p>
<p>Definition at line <b>777</b> of file <b>rte_swx_pipeline.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
