---
title: "rte_swx_ctl_pipeline_selector_group_member_delete(3)"
name: "rte_swx_ctl_pipeline_selector_group_member_delete"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ctl_pipeline_selector_group_member_delete/"
description: "rte_swx_ctl.h"
---

<p>rte_swx_ctl.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_meter.h&gt;
#include 'rte_swx_port.h'
#include 'rte_swx_table.h'</code></pre><h3>Data Structures</h3><p>struct rte_swx_ctl_pipeline_info struct rte_swx_ctl_action_info struct rte_swx_ctl_action_arg_info struct rte_swx_ctl_table_info struct rte_swx_ctl_table_match_field_info struct rte_swx_ctl_table_action_info struct rte_swx_table_stats struct rte_swx_ctl_selector_info struct rte_swx_pipeline_selector_stats struct rte_swx_ctl_learner_info struct rte_swx_learner_stats struct rte_swx_pipeline_mirroring_session_params struct rte_swx_table_state struct rte_swx_ctl_regarray_info struct rte_swx_ctl_metarray_info struct rte_swx_ctl_meter_stats struct rte_swx_ctl_rss_info</p><h3>Macros</h3><pre><code>#define RTE_SWX_CTL_NAME_SIZE 64</code></pre><h3>Functions</h3><pre><code>__rte_experimental int rte_swx_ctl_pipeline_info_get (struct rte_swx_pipeline *p, struct rte_swx_ctl_pipeline_info *pipeline)
__rte_experimental int rte_swx_ctl_pipeline_numa_node_get (struct rte_swx_pipeline *p, int *numa_node)
__rte_experimental int rte_swx_ctl_pipeline_port_in_stats_read (struct rte_swx_pipeline *p, uint32_t port_id, struct rte_swx_port_in_stats *stats)
__rte_experimental int rte_swx_ctl_pipeline_port_out_stats_read (struct rte_swx_pipeline *p, uint32_t port_id, struct rte_swx_port_out_stats *stats)
__rte_experimental int rte_swx_ctl_action_info_get (struct rte_swx_pipeline *p, uint32_t action_id, struct rte_swx_ctl_action_info *action)
__rte_experimental int rte_swx_ctl_action_arg_info_get (struct rte_swx_pipeline *p, uint32_t action_id, uint32_t action_arg_id, struct rte_swx_ctl_action_arg_info *action_arg)
__rte_experimental int rte_swx_ctl_table_info_get (struct rte_swx_pipeline *p, uint32_t table_id, struct rte_swx_ctl_table_info *table)
__rte_experimental int rte_swx_ctl_table_match_field_info_get (struct rte_swx_pipeline *p, uint32_t table_id, uint32_t match_field_id, struct rte_swx_ctl_table_match_field_info *match_field)
__rte_experimental int rte_swx_ctl_table_action_info_get (struct rte_swx_pipeline *p, uint32_t table_id, uint32_t table_action_id, struct rte_swx_ctl_table_action_info *table_action)
__rte_experimental int rte_swx_ctl_table_ops_get (struct rte_swx_pipeline *p, uint32_t table_id, struct rte_swx_table_ops *table_ops, int *is_stub)
__rte_experimental int rte_swx_ctl_pipeline_table_stats_read (struct rte_swx_pipeline *p, const char *table_name, struct rte_swx_table_stats *stats)
__rte_experimental int rte_swx_ctl_selector_info_get (struct rte_swx_pipeline *p, uint32_t selector_id, struct rte_swx_ctl_selector_info *selector)
__rte_experimental int rte_swx_ctl_selector_group_id_field_info_get (struct rte_swx_pipeline *p, uint32_t selector_id, struct rte_swx_ctl_table_match_field_info *field)
__rte_experimental int rte_swx_ctl_selector_field_info_get (struct rte_swx_pipeline *p, uint32_t selector_id, uint32_t selector_field_id, struct rte_swx_ctl_table_match_field_info *field)
__rte_experimental int rte_swx_ctl_selector_member_id_field_info_get (struct rte_swx_pipeline *p, uint32_t selector_id, struct rte_swx_ctl_table_match_field_info *field)
__rte_experimental int rte_swx_ctl_pipeline_selector_stats_read (struct rte_swx_pipeline *p, const char *selector_name, struct rte_swx_pipeline_selector_stats *stats)
__rte_experimental int rte_swx_ctl_learner_info_get (struct rte_swx_pipeline *p, uint32_t learner_id, struct rte_swx_ctl_learner_info *learner)
__rte_experimental int rte_swx_ctl_learner_match_field_info_get (struct rte_swx_pipeline *p, uint32_t learner_id, uint32_t match_field_id, struct rte_swx_ctl_table_match_field_info *match_field)
__rte_experimental int rte_swx_ctl_learner_action_info_get (struct rte_swx_pipeline *p, uint32_t learner_id, uint32_t learner_action_id, struct rte_swx_ctl_table_action_info *learner_action)
__rte_experimental int rte_swx_ctl_pipeline_learner_timeout_get (struct rte_swx_pipeline *p, uint32_t learner_id, uint32_t timeout_id, uint32_t *timeout)
__rte_experimental int rte_swx_ctl_pipeline_learner_timeout_set (struct rte_swx_pipeline *p, uint32_t learner_id, uint32_t timeout_id, uint32_t timeout)
__rte_experimental int rte_swx_ctl_pipeline_learner_stats_read (struct rte_swx_pipeline *p, const char *learner_name, struct rte_swx_learner_stats *stats)
__rte_experimental int rte_swx_ctl_pipeline_mirroring_session_set (struct rte_swx_pipeline *p, uint32_t session_id, struct rte_swx_pipeline_mirroring_session_params *params)
__rte_experimental int rte_swx_pipeline_table_state_get (struct rte_swx_pipeline *p, struct rte_swx_table_state **table_state)
__rte_experimental int rte_swx_pipeline_table_state_set (struct rte_swx_pipeline *p, struct rte_swx_table_state *table_state)
__rte_experimental struct rte_swx_ctl_pipeline * rte_swx_ctl_pipeline_find (const char *name)
__rte_experimental struct rte_swx_ctl_pipeline * rte_swx_ctl_pipeline_create (struct rte_swx_pipeline *p)
__rte_experimental int rte_swx_ctl_pipeline_table_entry_add (struct rte_swx_ctl_pipeline *ctl, const char *table_name, struct rte_swx_table_entry *entry)
__rte_experimental int rte_swx_ctl_pipeline_table_default_entry_add (struct rte_swx_ctl_pipeline *ctl, const char *table_name, struct rte_swx_table_entry *entry)
__rte_experimental int rte_swx_ctl_pipeline_table_entry_delete (struct rte_swx_ctl_pipeline *ctl, const char *table_name, struct rte_swx_table_entry *entry)
__rte_experimental int rte_swx_ctl_pipeline_selector_group_add (struct rte_swx_ctl_pipeline *ctl, const char *selector_name, uint32_t *group_id)
__rte_experimental int rte_swx_ctl_pipeline_selector_group_delete (struct rte_swx_ctl_pipeline *ctl, const char *selector_name, uint32_t group_id)
__rte_experimental int rte_swx_ctl_pipeline_selector_group_member_add (struct rte_swx_ctl_pipeline *ctl, const char *selector_name, uint32_t group_id, uint32_t member_id, uint32_t member_weight)
__rte_experimental int rte_swx_ctl_pipeline_selector_group_member_delete (struct rte_swx_ctl_pipeline *ctl, const char *selector_name, uint32_t group_id, uint32_t member_id)
__rte_experimental int rte_swx_ctl_pipeline_learner_default_entry_add (struct rte_swx_ctl_pipeline *ctl, const char *learner_name, struct rte_swx_table_entry *entry)
__rte_experimental int rte_swx_ctl_pipeline_commit (struct rte_swx_ctl_pipeline *ctl, int abort_on_fail)
__rte_experimental void rte_swx_ctl_pipeline_abort (struct rte_swx_ctl_pipeline *ctl)
__rte_experimental struct rte_swx_table_entry * rte_swx_ctl_pipeline_table_entry_read (struct rte_swx_ctl_pipeline *ctl, const char *table_name, const char *string, int *is_blank_or_comment)
__rte_experimental struct rte_swx_table_entry * rte_swx_ctl_pipeline_learner_default_entry_read (struct rte_swx_ctl_pipeline *ctl, const char *learner_name, const char *string, int *is_blank_or_comment)
__rte_experimental int rte_swx_ctl_pipeline_table_fprintf (FILE *f, struct rte_swx_ctl_pipeline *ctl, const char *table_name)
__rte_experimental int rte_swx_ctl_pipeline_selector_fprintf (FILE *f, struct rte_swx_ctl_pipeline *ctl, const char *selector_name)
__rte_experimental int rte_swx_ctl_regarray_info_get (struct rte_swx_pipeline *p, uint32_t regarray_id, struct rte_swx_ctl_regarray_info *regarray)
__rte_experimental int rte_swx_ctl_pipeline_regarray_read (struct rte_swx_pipeline *p, const char *regarray_name, uint32_t regarray_index, uint64_t *value)
__rte_experimental int rte_swx_ctl_pipeline_regarray_write (struct rte_swx_pipeline *p, const char *regarray_name, uint32_t regarray_index, uint64_t value)
__rte_experimental int rte_swx_ctl_pipeline_regarray_read_with_key (struct rte_swx_pipeline *p, const char *regarray_name, const char *table_name, uint8_t *table_key, uint64_t *value)
__rte_experimental int rte_swx_ctl_pipeline_regarray_write_with_key (struct rte_swx_pipeline *p, const char *regarray_name, const char *table_name, uint8_t *table_key, uint64_t value)
__rte_experimental int rte_swx_ctl_metarray_info_get (struct rte_swx_pipeline *p, uint32_t metarray_id, struct rte_swx_ctl_metarray_info *metarray)
__rte_experimental int rte_swx_ctl_meter_profile_add (struct rte_swx_pipeline *p, const char *name, struct rte_meter_trtcm_params *params)
__rte_experimental int rte_swx_ctl_meter_profile_delete (struct rte_swx_pipeline *p, const char *name)
__rte_experimental int rte_swx_ctl_meter_reset (struct rte_swx_pipeline *p, const char *metarray_name, uint32_t metarray_index)
__rte_experimental int rte_swx_ctl_meter_set (struct rte_swx_pipeline *p, const char *metarray_name, uint32_t metarray_index, const char *profile_name)
__rte_experimental int rte_swx_ctl_meter_stats_read (struct rte_swx_pipeline *p, const char *metarray_name, uint32_t metarray_index, struct rte_swx_ctl_meter_stats *stats)
__rte_experimental int rte_swx_ctl_meter_reset_with_key (struct rte_swx_pipeline *p, const char *metarray_name, const char *table_name, uint8_t *table_key)
__rte_experimental int rte_swx_ctl_meter_set_with_key (struct rte_swx_pipeline *p, const char *metarray_name, const char *table_name, uint8_t *table_key, const char *profile_name)
__rte_experimental int rte_swx_ctl_meter_stats_read_with_key (struct rte_swx_pipeline *p, const char *metarray_name, const char *table_name, uint8_t *table_key, struct rte_swx_ctl_meter_stats *stats)
__rte_experimental int rte_swx_ctl_rss_info_get (struct rte_swx_pipeline *p, uint32_t rss_obj_id, struct rte_swx_ctl_rss_info *rss)
__rte_experimental int rte_swx_ctl_pipeline_rss_key_size_read (struct rte_swx_pipeline *p, const char *rss_obj_name, uint32_t *key_size)
__rte_experimental int rte_swx_ctl_pipeline_rss_key_read (struct rte_swx_pipeline *p, const char *rss_obj_name, uint8_t *key)
__rte_experimental int rte_swx_ctl_pipeline_rss_key_write (struct rte_swx_pipeline *p, const char *rss_obj_name, uint32_t key_size, uint8_t *key)
__rte_experimental void rte_swx_ctl_pipeline_free (struct rte_swx_ctl_pipeline *ctl)</code></pre><h2>Detailed Description</h2>
<p>RTE SWX Pipeline Control</p>
<p>Definition in file <b>rte_swx_ctl.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SWX_CTL_NAME_SIZE 64</h3>
<p>Name size.</p>
<p>Definition at line <b>29</b> of file <b>rte_swx_ctl.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_swx_ctl_pipeline_info_get (struct rte_swx_pipeline * p, struct <b>rte_swx_ctl_pipeline_info</b> * pipeline)</h3>
<p>Pipeline info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>pipeline</i> Pipeline info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_numa_node_get (struct rte_swx_pipeline * p, int * numa_node)</h3>
<p>Pipeline NUMA node get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>numa_node</i> Pipeline NUMA node.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_port_in_stats_read (struct rte_swx_pipeline * p, uint32_t port_id, struct <b>rte_swx_port_in_stats</b> * stats)</h3>
<p>Input port statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>port_id</i> Port ID (0 .. <i>n_ports_in</i> - 1).
<br/>
<i>stats</i> Input port stats.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_port_out_stats_read (struct rte_swx_pipeline * p, uint32_t port_id, struct <b>rte_swx_port_out_stats</b> * stats)</h3>
<p>Output port statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>port_id</i> Port ID (0 .. <i>n_ports_out</i> - 1).
<br/>
<i>stats</i> Output port stats.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_action_info_get (struct rte_swx_pipeline * p, uint32_t action_id, struct <b>rte_swx_ctl_action_info</b> * action)</h3>
<p>Action info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>action_id</i> Action ID (0 .. <i>n_actions</i> - 1).
<br/>
<i>action</i> Action info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_action_arg_info_get (struct rte_swx_pipeline * p, uint32_t action_id, uint32_t action_arg_id, struct <b>rte_swx_ctl_action_arg_info</b> * action_arg)</h3>
<p>Action argument info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>action_id</i> Action ID (0 .. <i>n_actions</i> - 1).
<br/>
<i>action_arg_id</i> Action ID (0 .. <i>n_args</i> - 1).
<br/>
<i>action_arg</i> Action argument info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_table_info_get (struct rte_swx_pipeline * p, uint32_t table_id, struct <b>rte_swx_ctl_table_info</b> * table)</h3>
<p>Table info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>table_id</i> Table ID (0 .. <i>n_tables</i> - 1).
<br/>
<i>table</i> Table info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_table_match_field_info_get (struct rte_swx_pipeline * p, uint32_t table_id, uint32_t match_field_id, struct <b>rte_swx_ctl_table_match_field_info</b> * match_field)</h3>
<p>Table match field info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>table_id</i> Table ID (0 .. <i>n_tables</i>).
<br/>
<i>match_field_id</i> Match field ID (0 .. <i>n_match_fields</i> - 1).
<br/>
<i>match_field</i> Table match field info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_table_action_info_get (struct rte_swx_pipeline * p, uint32_t table_id, uint32_t table_action_id, struct <b>rte_swx_ctl_table_action_info</b> * table_action)</h3>
<p>Table action info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>table_id</i> Table ID (0 .. <i>n_tables</i>).
<br/>
<i>table_action_id</i> Action index within the set of table actions (0 .. table n_actions - 1). Not to be confused with the action ID, which works at the pipeline level (0 .. pipeline n_actions - 1), which is precisely what this function returns as part of <i>table_action</i>.
<br/>
<i>table_action</i> Table action info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_table_ops_get (struct rte_swx_pipeline * p, uint32_t table_id, struct <b>rte_swx_table_ops</b> * table_ops, int * is_stub)</h3>
<p>Table operations get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>table_id</i> Table ID (0 .. <i>n_tables</i>).
<br/>
<i>table_ops</i> Table operations. Only valid when function returns success and <i>is_stub</i> is zero (false).
<br/>
<i>is_stub</i> A stub table is a table with no match fields. No &quot;regular&quot; table entries (i.e. entries other than the default entry) can be added to such a table, therefore the lookup operation always results in lookup miss. Non-zero (true) when the current table is a stub table, zero (false) otherwise.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_table_stats_read (struct rte_swx_pipeline * p, const char * table_name, struct <b>rte_swx_table_stats</b> * stats)</h3>
<p>Table statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>table_name</i> Table name.
<br/>
<i>stats</i> Table stats. Must point to a pre-allocated structure. The <i>n_pkts_action</i> field also needs to be pre-allocated as array of pipeline <i>n_actions</i> elements. The pipeline actions that are not valid for the current table have their associated <i>n_pkts_action</i> element always set to zero.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_selector_info_get (struct rte_swx_pipeline * p, uint32_t selector_id, struct <b>rte_swx_ctl_selector_info</b> * selector)</h3>
<p>Selector table info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>selector_id</i> Selector table ID (0 .. <i>n_selectors</i> - 1).
<br/>
<i>selector</i> Selector table info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_selector_group_id_field_info_get (struct rte_swx_pipeline * p, uint32_t selector_id, struct <b>rte_swx_ctl_table_match_field_info</b> * field)</h3>
<p>Selector table &quot;group ID&quot; field info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>selector_id</i> Selector table ID (0 .. <i>n_selectors</i>).
<br/>
<i>field</i> Selector table &quot;group ID&quot; field info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_selector_field_info_get (struct rte_swx_pipeline * p, uint32_t selector_id, uint32_t selector_field_id, struct <b>rte_swx_ctl_table_match_field_info</b> * field)</h3>
<p>Sselector table selector field info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>selector_id</i> Selector table ID (0 .. <i>n_selectors</i>).
<br/>
<i>selector_field_id</i> Selector table selector field ID (0 .. <i>n_selector_fields</i> - 1).
<br/>
<i>field</i> Selector table selector field info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_selector_member_id_field_info_get (struct rte_swx_pipeline * p, uint32_t selector_id, struct <b>rte_swx_ctl_table_match_field_info</b> * field)</h3>
<p>Selector table &quot;member ID&quot; field info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>selector_id</i> Selector table ID (0 .. <i>n_selectors</i>).
<br/>
<i>field</i> Selector table &quot;member ID&quot; field info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_selector_stats_read (struct rte_swx_pipeline * p, const char * selector_name, struct <b>rte_swx_pipeline_selector_stats</b> * stats)</h3>
<p>Selector table statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>selector_name</i> Selector table name.
<br/>
<i>stats</i> Selector table stats. Must point to a pre-allocated structure.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_learner_info_get (struct rte_swx_pipeline * p, uint32_t learner_id, struct <b>rte_swx_ctl_learner_info</b> * learner)</h3>
<p>Learner table info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>learner_id</i> Learner table ID (0 .. <i>n_learners</i> - 1).
<br/>
<i>learner</i> Learner table info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_learner_match_field_info_get (struct rte_swx_pipeline * p, uint32_t learner_id, uint32_t match_field_id, struct <b>rte_swx_ctl_table_match_field_info</b> * match_field)</h3>
<p>Learner table match field info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>learner_id</i> Learner table ID (0 .. <i>n_learners</i> - 1).
<br/>
<i>match_field_id</i> Match field ID (0 .. <i>n_match_fields</i> - 1).
<br/>
<i>match_field</i> Learner table match field info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_learner_action_info_get (struct rte_swx_pipeline * p, uint32_t learner_id, uint32_t learner_action_id, struct <b>rte_swx_ctl_table_action_info</b> * learner_action)</h3>
<p>Learner table action info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>learner_id</i> Learner table ID (0 .. <i>n_learners</i> - 1).
<br/>
<i>learner_action_id</i> Action index within the set of learner table actions (0 .. learner table n_actions - 1). Not to be confused with the pipeline-leve action ID (0 .. pipeline n_actions - 1), which is precisely what this function returns as part of the <i>learner_action</i>.
<br/>
<i>learner_action</i> Learner action info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_learner_timeout_get (struct rte_swx_pipeline * p, uint32_t learner_id, uint32_t timeout_id, uint32_t * timeout)</h3>
<p>Learner table timeout get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>learner_id</i> Learner table ID (0 .. <i>n_learners</i> - 1).
<br/>
<i>timeout_id</i> Timeout ID.
<br/>
<i>timeout</i> Timeout value measured in seconds. Must be non-NULL.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_learner_timeout_set (struct rte_swx_pipeline * p, uint32_t learner_id, uint32_t timeout_id, uint32_t timeout)</h3>
<p>Learner table timeout set</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>learner_id</i> Learner table ID (0 .. <i>n_learners</i> - 1).
<br/>
<i>timeout_id</i> Timeout ID.
<br/>
<i>timeout</i> Timeout value measured in seconds.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_learner_stats_read (struct rte_swx_pipeline * p, const char * learner_name, struct <b>rte_swx_learner_stats</b> * stats)</h3>
<p>Learner table statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>learner_name</i> Learner table name.
<br/>
<i>stats</i> Learner table stats. Must point to a pre-allocated structure. The <i>n_pkts_action</i> field also needs to be pre-allocated as array of pipeline <i>n_actions</i> elements. The pipeline actions that are not valid for the current learner table have their associated <i>n_pkts_action</i> element always set to zero.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_mirroring_session_set (struct rte_swx_pipeline * p, uint32_t session_id, struct <b>rte_swx_pipeline_mirroring_session_params</b> * params)</h3>
<p>Packet mirroring session set</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>session_id</i> Packet mirroring session ID.
<br/>
<i>params</i> Packet mirroring session parameters.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -EEXIST: Pipeline was already built successfully.</p> <h3>__rte_experimental int rte_swx_pipeline_table_state_get (struct rte_swx_pipeline * p, struct <b>rte_swx_table_state</b> ** table_state)</h3>
<p>Pipeline table state get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>table_state</i> After successful execution, the <i>table_state</i> contains the pointer to the current pipeline table state, which is an array of <i>n_tables</i> elements, with array element i containing the state of the i-th pipeline table. The pipeline continues to own all the data structures directly or indirectly referenced by the <i>table_state</i> until the subsequent successful invocation of function <i>rte_swx_pipeline_table_state_set</i>.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_pipeline_table_state_set (struct rte_swx_pipeline * p, struct <b>rte_swx_table_state</b> * table_state)</h3>
<p>Pipeline table state set</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>table_state</i> After successful execution, the pipeline table state is updated to this <i>table_state</i>. The ownership of all the data structures directly or indirectly referenced by this <i>table_state</i> is passed from the caller to the pipeline.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental struct rte_swx_ctl_pipeline * rte_swx_ctl_pipeline_find (const char * name)</h3>
<p>Pipeline control find</p>

<p><b>Parameters</b></p>
<p><i>name</i> Pipeline name.</p>
<p><b>Returns</b></p>
<p>Valid pipeline control handle if found or NULL otherwise.</p> <h3>__rte_experimental struct rte_swx_ctl_pipeline * rte_swx_ctl_pipeline_create (struct rte_swx_pipeline * p)</h3>
<p>Pipeline control create</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.</p>
<p><b>Returns</b></p>
<p>Pipeline control handle, on success, or NULL, on error.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_table_entry_add (struct rte_swx_ctl_pipeline * ctl, const char * table_name, struct <b>rte_swx_table_entry</b> * entry)</h3>
<p>Pipeline table entry add</p>

<p>Schedule entry for addition to table or update as part of the next commit operation.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>table_name</i> Table name.
<br/>
<i>entry</i> Entry to be added to the table.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_table_default_entry_add (struct rte_swx_ctl_pipeline * ctl, const char * table_name, struct <b>rte_swx_table_entry</b> * entry)</h3>
<p>Pipeline table default entry add</p>

<p>Schedule table default entry update as part of the next commit operation.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>table_name</i> Table name.
<br/>
<i>entry</i> The new table default entry. The <i>key</i> and <i>key_mask</i> entry fields are ignored.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_table_entry_delete (struct rte_swx_ctl_pipeline * ctl, const char * table_name, struct <b>rte_swx_table_entry</b> * entry)</h3>
<p>Pipeline table entry delete</p>

<p>Schedule entry for deletion from table as part of the next commit operation. Request is silently discarded if no such entry exists.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>table_name</i> Table name.
<br/>
<i>entry</i> Entry to be deleted from the table. The <i>action_id</i> and <i>action_data</i> entry fields are ignored.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_selector_group_add (struct rte_swx_ctl_pipeline * ctl, const char * selector_name, uint32_t * group_id)</h3>
<p>Pipeline selector table group add</p>

<p>Add a new group to a selector table. This operation is executed before this function returns and its result is independent of the result of the next commit operation.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>selector_name</i> Selector table name.
<br/>
<i>group_id</i> The ID of the new group. Only valid when the function call is successful. This group is initially empty, i.e. it does not contain any members.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOSPC: All groups are currently in use, no group available.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_selector_group_delete (struct rte_swx_ctl_pipeline * ctl, const char * selector_name, uint32_t group_id)</h3>
<p>Pipeline selector table group delete</p>

<p>Schedule a group for deletion as part of the next commit operation. The group to be deleted can be empty or non-empty.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>selector_name</i> Selector table name.
<br/>
<i>group_id</i> Group to be deleted from the selector table.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough memory.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_selector_group_member_add (struct rte_swx_ctl_pipeline * ctl, const char * selector_name, uint32_t group_id, uint32_t member_id, uint32_t member_weight)</h3>
<p>Pipeline selector table member add to group</p>

<p>Schedule the operation to add a new member to an existing group as part of the next commit operation. If this member is already in this group, the member weight is updated to the new value. A weight of zero means this member is to be deleted from the group.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>selector_name</i> Selector table name.
<br/>
<i>group_id</i> The group ID.
<br/>
<i>member_id</i> The member to be added to the group.
<br/>
<i>member_weight</i> Member weight.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough memory; -ENOSPC: The group is full.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_selector_group_member_delete (struct rte_swx_ctl_pipeline * ctl, const char * selector_name, uint32_t group_id, uint32_t member_id)</h3>
<p>Pipeline selector table member delete from group</p>

<p>Schedule the operation to delete a member from an existing group as part of the next commit operation.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>selector_name</i> Selector table name.
<br/>
<i>group_id</i> The group ID. Must be valid.
<br/>
<i>member_id</i> The member to be added to the group. Must be valid.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_learner_default_entry_add (struct rte_swx_ctl_pipeline * ctl, const char * learner_name, struct <b>rte_swx_table_entry</b> * entry)</h3>
<p>Pipeline learner table default entry add</p>

<p>Schedule learner table default entry update as part of the next commit operation.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>learner_name</i> Learner table name.
<br/>
<i>entry</i> The new table default entry. The <i>key</i> and <i>key_mask</i> entry fields are ignored.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_commit (struct rte_swx_ctl_pipeline * ctl, int abort_on_fail)</h3>
<p>Pipeline commit</p>

<p>Perform all the scheduled table work.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>abort_on_fail</i> When non-zero (false), all the scheduled work is discarded after a failed commit. Otherwise, the scheduled work is still kept pending for the next commit.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental void rte_swx_ctl_pipeline_abort (struct rte_swx_ctl_pipeline * ctl)</h3>
<p>Pipeline abort</p>

<p>Discard all the scheduled table work.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.</p> <h3>__rte_experimental struct <b>rte_swx_table_entry</b> * rte_swx_ctl_pipeline_table_entry_read (struct rte_swx_ctl_pipeline * ctl, const char * table_name, const char * string, int * is_blank_or_comment)</h3>
<p>Pipeline table entry read</p>

<p>Read table entry from string.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>table_name</i> Table name.
<br/>
<i>string</i> String containing the table entry.
<br/>
<i>is_blank_or_comment</i> On error, this argument provides an indication of whether <i>string</i> contains an invalid table entry (set to zero) or a blank or comment line that should typically be ignored (set to a non-zero value).</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental struct <b>rte_swx_table_entry</b> * rte_swx_ctl_pipeline_learner_default_entry_read (struct rte_swx_ctl_pipeline * ctl, const char * learner_name, const char * string, int * is_blank_or_comment)</h3>
<p>Pipeline learner table default entry read</p>

<p>Read learner table default entry from string.</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle.
<br/>
<i>learner_name</i> Learner table name.
<br/>
<i>string</i> String containing the learner table default entry.
<br/>
<i>is_blank_or_comment</i> On error, this argument provides an indication of whether <i>string</i> contains an invalid table entry (set to zero) or a blank or comment line that should typically be ignored (set to a non-zero value).</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_table_fprintf (FILE * f, struct rte_swx_ctl_pipeline * ctl, const char * table_name)</h3>
<p>Pipeline table print to file</p>

<p>Print all the table entries to file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> Output file.
<br/>
<i>ctl</i> Pipeline control handle.
<br/>
<i>table_name</i> Table name.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_selector_fprintf (FILE * f, struct rte_swx_ctl_pipeline * ctl, const char * selector_name)</h3>
<p>Pipeline selector print to file</p>

<p>Print all the selector entries to file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> Output file.
<br/>
<i>ctl</i> Pipeline control handle.
<br/>
<i>selector_name</i> Selector table name.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_regarray_info_get (struct rte_swx_pipeline * p, uint32_t regarray_id, struct <b>rte_swx_ctl_regarray_info</b> * regarray)</h3>
<p>Register array info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>regarray_id</i> Register array ID (0 .. <i>n_regarrays</i> - 1).
<br/>
<i>regarray</i> Register array info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_regarray_read (struct rte_swx_pipeline * p, const char * regarray_name, uint32_t regarray_index, uint64_t * value)</h3>
<p>Register read</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>regarray_name</i> Register array name.
<br/>
<i>regarray_index</i> Register index within the array (0 .. <i>size</i> - 1).
<br/>
<i>value</i> Current register value.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_regarray_write (struct rte_swx_pipeline * p, const char * regarray_name, uint32_t regarray_index, uint64_t value)</h3>
<p>Register write</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>regarray_name</i> Register array name.
<br/>
<i>regarray_index</i> Register index within the array (0 .. <i>size</i> - 1).
<br/>
<i>value</i> Value to be written to the register.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_regarray_read_with_key (struct rte_swx_pipeline * p, const char * regarray_name, const char * table_name, uint8_t * table_key, uint64_t * value)</h3>
<p>Register read with table key lookup</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>regarray_name</i> Register array name.
<br/>
<i>table_name</i> Regular or learner table name.
<br/>
<i>table_key</i> Table key.
<br/>
<i>value</i> Current register value.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough memory.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_regarray_write_with_key (struct rte_swx_pipeline * p, const char * regarray_name, const char * table_name, uint8_t * table_key, uint64_t value)</h3>
<p>Register write with table key lookup</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>regarray_name</i> Register array name.
<br/>
<i>table_name</i> Regular or learner table name.
<br/>
<i>table_key</i> Table key.
<br/>
<i>value</i> Value to be written to the register.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough memory.</p> <h3>__rte_experimental int rte_swx_ctl_metarray_info_get (struct rte_swx_pipeline * p, uint32_t metarray_id, struct <b>rte_swx_ctl_metarray_info</b> * metarray)</h3>
<p>Meter array info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>metarray_id</i> Meter array ID (0 .. <i>n_metarrays</i> - 1).
<br/>
<i>metarray</i> Meter array info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_meter_profile_add (struct rte_swx_pipeline * p, const char * name, struct <b>rte_meter_trtcm_params</b> * params)</h3>
<p>Meter profile add</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Meter profile name.
<br/>
<i>params</i> Meter profile parameters.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Meter profile with this name already exists.</p> <h3>__rte_experimental int rte_swx_ctl_meter_profile_delete (struct rte_swx_pipeline * p, const char * name)</h3>
<p>Meter profile delete</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Meter profile name.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -EBUSY: Meter profile is currently in use.</p> <h3>__rte_experimental int rte_swx_ctl_meter_reset (struct rte_swx_pipeline * p, const char * metarray_name, uint32_t metarray_index)</h3>
<p>Meter reset</p>

<p>Reset a meter within a given meter array to use the default profile that causes all the input packets to be colored as green. It is the responsibility of the control plane to make sure this meter is not used by the data plane pipeline before calling this function.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>metarray_name</i> Meter array name.
<br/>
<i>metarray_index</i> Meter index within the meter array.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_meter_set (struct rte_swx_pipeline * p, const char * metarray_name, uint32_t metarray_index, const char * profile_name)</h3>
<p>Meter set</p>

<p>Set a meter within a given meter array to use a specific profile. It is the responsibility of the control plane to make sure this meter is not used by the data plane pipeline before calling this function.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>metarray_name</i> Meter array name.
<br/>
<i>metarray_index</i> Meter index within the meter array.
<br/>
<i>profile_name</i> Existing meter profile name.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_meter_stats_read (struct rte_swx_pipeline * p, const char * metarray_name, uint32_t metarray_index, struct <b>rte_swx_ctl_meter_stats</b> * stats)</h3>
<p>Meter statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>metarray_name</i> Meter array name.
<br/>
<i>metarray_index</i> Meter index within the meter array.
<br/>
<i>stats</i> Meter statistics counters.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_meter_reset_with_key (struct rte_swx_pipeline * p, const char * metarray_name, const char * table_name, uint8_t * table_key)</h3>
<p>Meter reset with table key lookup</p>

<p>Reset a meter within a given meter array to use the default profile that causes all the input packets to be colored as green. It is the responsibility of the control plane to make sure this meter is not used by the data plane pipeline before calling this function.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>metarray_name</i> Meter array name.
<br/>
<i>table_name</i> Regular or learner table name.
<br/>
<i>table_key</i> Table key.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_meter_set_with_key (struct rte_swx_pipeline * p, const char * metarray_name, const char * table_name, uint8_t * table_key, const char * profile_name)</h3>
<p>Meter set with table key lookup</p>

<p>Set a meter within a given meter array to use a specific profile. It is the responsibility of the control plane to make sure this meter is not used by the data plane pipeline before calling this function.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>metarray_name</i> Meter array name.
<br/>
<i>table_name</i> Regular or learner table name.
<br/>
<i>table_key</i> Table key.
<br/>
<i>profile_name</i> Existing meter profile name.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_meter_stats_read_with_key (struct rte_swx_pipeline * p, const char * metarray_name, const char * table_name, uint8_t * table_key, struct <b>rte_swx_ctl_meter_stats</b> * stats)</h3>
<p>Meter statistics counters read with table key lookup</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>metarray_name</i> Meter array name.
<br/>
<i>table_name</i> Regular or learner table name.
<br/>
<i>table_key</i> Table key.
<br/>
<i>stats</i> Meter statistics counters.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_rss_info_get (struct rte_swx_pipeline * p, uint32_t rss_obj_id, struct <b>rte_swx_ctl_rss_info</b> * rss)</h3>
<p>RSS object info get</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>rss_obj_id</i> RSS object ID (0 .. <i>n_rss</i> - 1).
<br/>
<i>rss</i> RSS object info.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_rss_key_size_read (struct rte_swx_pipeline * p, const char * rss_obj_name, uint32_t * key_size)</h3>
<p>RSS object key size read</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>rss_obj_name</i> RSS object name.
<br/>
<i>key_size</i> RSS key size in bytes.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_rss_key_read (struct rte_swx_pipeline * p, const char * rss_obj_name, uint8_t * key)</h3>
<p>RSS object key read</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>rss_obj_name</i> RSS object name.
<br/>
<i>key</i> RSS key. Must be pre-allocated by the caller to store <i>key_size</i> bytes.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_ctl_pipeline_rss_key_write (struct rte_swx_pipeline * p, const char * rss_obj_name, uint32_t key_size, uint8_t * key)</h3>
<p>RSS object key write</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>rss_obj_name</i> RSS object name.
<br/>
<i>key_size</i> RSS key size in bytes. Must be at least 4 and a power of 2.
<br/>
<i>key</i> RSS key.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental void rte_swx_ctl_pipeline_free (struct rte_swx_ctl_pipeline * ctl)</h3>
<p>Pipeline control free</p>

<p><b>Parameters</b></p>
<p><i>ctl</i> Pipeline control handle. If ctl is NULL, no operation is performed.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
