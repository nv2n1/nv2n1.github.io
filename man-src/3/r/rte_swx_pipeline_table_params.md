---
title: "rte_swx_pipeline_table_params(3)"
name: "rte_swx_pipeline_table_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_pipeline_table_params/"
description: "rte_swx_pipeline_table_params"
---

<p>rte_swx_pipeline_table_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_pipeline.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_swx_match_field_params * fields uint32_t n_fields const char ** action_names int * action_is_for_table_entries int * action_is_for_default_entry uint32_t n_actions const char * default_action_name const char * default_action_args int default_action_is_const const char * hash_func_name</p><h2>Detailed Description</h2>
<p>Pipeline table parameters.</p>
<p>Definition at line <b>653</b> of file <b>rte_swx_pipeline.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_swx_match_field_params</b>* fields</h3>
<p>The set of match fields for the current table. Restriction: All the match fields of the current table need to be part of the same struct, i.e. either all the match fields are part of the same header or all the match fields are part of the meta-data.</p>
<p>Definition at line <b>659</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>uint32_t n_fields</h3>
<p>The number of match fields for the current table. If set to zero, no &quot;regular&quot; entries (i.e. entries other than the default entry) can be added to the current table and the match process always results in lookup miss.</p>
<p>Definition at line <b>666</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>const char** action_names</h3>
<p>The set of actions for the current table.</p>
<p>Definition at line <b>669</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>int* action_is_for_table_entries</h3>
<p>Array of <i>n_actions</i> flags. For each action, the associated flag indicates whether the action can be assigned to regular table entries (when non-zero, i.e. true) or not (when zero, i.e. false). When set to NULL, it defaults to true for all actions.</p>
<p>Definition at line <b>676</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>int* action_is_for_default_entry</h3>
<p>Array of <i>n_actions</i> flags. For each action, the associated flag indicates whether the action can be assigned to the default table entry (when non-zero, i.e. true) or not (when zero, i.e. false). When set to NULL, it defaults to true for all actions.</p>
<p>Definition at line <b>683</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>uint32_t n_actions</h3>
<p>The number of actions for the current table. Must be at least one.</p>
<p>Definition at line <b>687</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>const char* default_action_name</h3>
<p>The default table action that gets executed on lookup miss. Must be one of the table actions included in the <i>action_names</i>.</p>
<p>Definition at line <b>692</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>const char* default_action_args</h3>
<p>Default action arguments. Specified as a string with the format &quot;ARG0_NAME ARG0_VALUE ...&quot;. The number of arguments in this string must match exactly the number of arguments of the default action. Must be NULL if the default action does not have any arguments.</p>
<p>Definition at line <b>699</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>int default_action_is_const</h3>
<p>If non-zero (true), then the default action of the current table cannot be changed. If zero (false), then the default action can be changed in the future with another action from the <i>action_names</i> list.</p>
<p>Definition at line <b>706</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>const char* hash_func_name</h3>
<p>Hash function name. When not set to NULL, it must point to one of the hash functions that were registered for the current pipeline. Ignored by the table implementation when not needed. When needed but NULL, the table implementation will select the hash function to use.</p>
<p>Definition at line <b>713</b> of file <b>rte_swx_pipeline.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
