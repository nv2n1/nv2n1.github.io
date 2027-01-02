---
title: "rte_swx_table_selector_mailbox_size_get(3)"
name: "rte_swx_table_selector_mailbox_size_get"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_table_selector_mailbox_size_get/"
description: "rte_swx_table_selector.h"
---

<p>rte_swx_table_selector.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include 'rte_swx_table.h'</code></pre><h3>Data Structures</h3><p>struct rte_swx_table_selector_params struct rte_swx_table_selector_member struct rte_swx_table_selector_group</p><h3>Functions</h3><pre><code>RTE_TAILQ_HEAD (rte_swx_table_selector_member_list, rte_swx_table_selector_member)
__rte_experimental uint64_t rte_swx_table_selector_footprint_get (uint32_t n_groups_max, uint32_t n_members_per_group_max)
__rte_experimental uint64_t rte_swx_table_selector_mailbox_size_get (void)
__rte_experimental void * rte_swx_table_selector_create (struct rte_swx_table_selector_params *params, struct rte_swx_table_selector_group **groups, int numa_node)
__rte_experimental int rte_swx_table_selector_group_set (void *table, uint32_t group_id, struct rte_swx_table_selector_group *group)
__rte_experimental int rte_swx_table_selector_select (void *table, void *mailbox, uint8_t **group_id_buffer, uint8_t **selector_buffer, uint8_t **member_id_buffer)
__rte_experimental void rte_swx_table_selector_free (void *table)</code></pre><h2>Detailed Description</h2>
<p>RTE SWX Selector Table</p>

<p>Selector table interface.</p>
<p>Definition in file <b>rte_swx_table_selector.h</b>.</p> <h2>Function Documentation</h2> <h3>RTE_TAILQ_HEAD (rte_swx_table_selector_member_list , <b>rte_swx_table_selector_member</b> )</h3>
<p>List of group members.</p> <h3>__rte_experimental uint64_t rte_swx_table_selector_footprint_get (uint32_t n_groups_max, uint32_t n_members_per_group_max)</h3>
<p>Selector table memory footprint get</p>

<p><b>Parameters</b></p>
<p><i>n_groups_max</i> Maximum number of groups. Must be non-zero.
<br/>
<i>n_members_per_group_max</i> Maximum number of members per group. Must be non-zero.</p>
<p><b>Returns</b></p>
<p>Selector table memory footprint in bytes.</p> <h3>__rte_experimental uint64_t rte_swx_table_selector_mailbox_size_get (void )</h3>
<p>Selector table mailbox size get</p>

<p>The mailbox is used to store the context of a select operation that is in progress and it is passed as a parameter to the select operation. This allows for multiple concurrent select operations into the same table.</p>

<p><b>Returns</b></p>
<p>Selector table mailbox footprint in bytes.</p> <h3>__rte_experimental void * rte_swx_table_selector_create (struct <b>rte_swx_table_selector_params</b> * params, struct <b>rte_swx_table_selector_group</b> ** groups, int numa_node)</h3>
<p>Selector table create</p>

<p><b>Parameters</b></p>
<p><i>params</i> Selector table creation parameters.
<br/>
<i>groups</i> Groups to be added to the table at creation time. When NULL, it signifies that all groups are invalid, otherwise it points to a pre-allocated array of size <i>n_groups_max</i>, where a NULL element indicates that the associated group is invalid.
<br/>
<i>numa_node</i> Non-Uniform Memory Access (NUMA) node.</p>
<p><b>Returns</b></p>
<p>Table handle, on success, or NULL, on error.</p> <h3>__rte_experimental int rte_swx_table_selector_group_set (void * table, uint32_t group_id, struct <b>rte_swx_table_selector_group</b> * group)</h3>
<p>Group set</p>

<p><b>Parameters</b></p>
<p><i>table</i> Selector table handle.
<br/>
<i>group_id</i> Group ID.
<br/>
<i>group</i> Group parameters.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument(s); -ENOSPC: Too many group members.</p> <h3>__rte_experimental int rte_swx_table_selector_select (void * table, void * mailbox, uint8_t ** group_id_buffer, uint8_t ** selector_buffer, uint8_t ** member_id_buffer)</h3>
<p>Selector table select</p>

<p>This operation selects a member from the given group based on a hasing scheme.</p>

<p>Multiple invocations of this function may be required in order to complete a single select operation for a given table and a given group ID. The completion of the operation is flagged by a return value of 1; in case of a return value of 0, the function must be invoked again with exactly the same arguments.</p>

<p>The mailbox argument is used to store the context of each on-going operation. The mailbox mechanism allows for multiple concurrent select operations into the same table.</p>

<p>The typical reason an implementation may choose to split the operation into multiple steps is to hide the latency of the inherent memory read operations: before a read operation with the source data likely not in the CPU cache, the source data prefetch is issued and the operation is postponed in favor of some other unrelated work, which the CPU executes in parallel with the source data being fetched into the CPU cache; later on, the operation is resumed, this time with the source data likely to be read from the CPU cache with no CPU pipeline stall, which significantly improves the operation performance.</p>

<p><b>Parameters</b></p>
<p><i>table</i> Selector table handle.
<br/>
<i>mailbox</i> Mailbox for the current operation.
<br/>
<i>group_id_buffer</i> Buffer where the input group ID is located at offset <i>group_id_offset</i>.
<br/>
<i>selector_buffer</i> Buffer where the key to select a member within the identified group is located starting from offset <i>selector_offset</i>. Its size must be equal to the table <i>selector_size</i>.
<br/>
<i>member_id_buffer</i> Buffer where the output member ID is to be placed at offset <i>member_id_offset</i>.</p>
<p><b>Returns</b></p>
<p>0 when the operation is not yet completed, and 1 when the operation is complete. No other return values are allowed.</p> <h3>__rte_experimental void rte_swx_table_selector_free (void * table)</h3>
<p>Selector table free</p>

<p><b>Parameters</b></p>
<p><i>table</i> Selector table handle.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
