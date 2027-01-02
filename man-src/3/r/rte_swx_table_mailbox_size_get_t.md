---
title: "rte_swx_table_mailbox_size_get_t(3)"
name: "rte_swx_table_mailbox_size_get_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_table_mailbox_size_get_t/"
description: "rte_swx_table.h"
---

<p>rte_swx_table.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_os.h&gt;
#include 'rte_swx_hash_func.h'</code></pre><h3>Data Structures</h3><p>struct rte_swx_table_params struct rte_swx_table_entry struct rte_swx_table_ops</p><h3>Typedefs</h3><pre><code>typedef uint64_t(* rte_swx_table_footprint_get_t) (struct rte_swx_table_params *params, struct rte_swx_table_entry_list *entries, const char *args)
typedef uint64_t(* rte_swx_table_mailbox_size_get_t) (void)
typedef void *(* rte_swx_table_create_t) (struct rte_swx_table_params *params, struct rte_swx_table_entry_list *entries, const char *args, int numa_node)
typedef int(* rte_swx_table_add_t) (void *table, struct rte_swx_table_entry *entry)
typedef int(* rte_swx_table_delete_t) (void *table, struct rte_swx_table_entry *entry)
typedef int(* rte_swx_table_lookup_t) (void *table, void *mailbox, uint8_t **key, uint64_t *action_id, uint8_t **action_data, size_t *entry_id, int *hit)
typedef void(* rte_swx_table_free_t) (void *table)</code></pre><h3>Enumerations</h3><p>enum rte_swx_table_match_type { RTE_SWX_TABLE_MATCH_WILDCARD, RTE_SWX_TABLE_MATCH_LPM, RTE_SWX_TABLE_MATCH_EXACT }</p><h3>Functions</h3><pre><code>RTE_TAILQ_HEAD (rte_swx_table_entry_list, rte_swx_table_entry)</code></pre><h2>Detailed Description</h2>
<p>RTE SWX Table</p>

<p>Table interface.</p>
<p>Definition in file <b>rte_swx_table.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint64_t(* rte_swx_table_footprint_get_t) (struct <b>rte_swx_table_params</b> *params, struct rte_swx_table_entry_list *entries, const char *args)</h3>
<p>Table memory footprint get</p>

<p><b>Parameters</b></p>
<p><i>params</i> Table create parameters.
<br/>
<i>entries</i> Table entries.
<br/>
<i>args</i> Any additional table create arguments. It may be NULL.</p>
<p><b>Returns</b></p>
<p>Table memory footprint in bytes, if successful, or zero, on error.</p>
<p>Definition at line <b>133</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>typedef</b> uint64_t(* rte_swx_table_mailbox_size_get_t) (void)</h3>
<p>Table mailbox size get</p>

<p>The mailbox is used to store the context of a lookup operation that is in progress and it is passed as a parameter to the lookup operation. This allows for multiple concurrent lookup operations into the same table.</p>

<p><b>Returns</b></p>
<p>Table memory footprint in bytes, on success, or zero, on error.</p>
<p>Definition at line <b>148</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>typedef</b> void *(* rte_swx_table_create_t) (struct <b>rte_swx_table_params</b> *params, struct rte_swx_table_entry_list *entries, const char *args, int numa_node)</h3>
<p>Table create</p>

<p><b>Parameters</b></p>
<p><i>params</i> Table creation parameters.
<br/>
<i>entries</i> Entries to be added to the table at creation time.
<br/>
<i>args</i> Any additional table create arguments. It may be NULL.
<br/>
<i>numa_node</i> Non-Uniform Memory Access (NUMA) node.</p>
<p><b>Returns</b></p>
<p>Table handle, on success, or NULL, on error.</p>
<p>Definition at line <b>165</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>typedef</b> int(* rte_swx_table_add_t) (void *table, struct <b>rte_swx_table_entry</b> *entry)</h3>
<p>Table entry add</p>

<p><b>Parameters</b></p>
<p><i>table</i> Table handle.
<br/>
<i>entry</i> Entry to be added to the table.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid table handle, entry or entry field; -ENOSPC: Table full.</p>
<p>Definition at line <b>183</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>typedef</b> int(* rte_swx_table_delete_t) (void *table, struct <b>rte_swx_table_entry</b> *entry)</h3>
<p>Table entry delete</p>

<p><b>Parameters</b></p>
<p><i>table</i> Table handle.
<br/>
<i>entry</i> Entry to be deleted from the table. The entry <i>action_id</i> and <i>action_data</i> fields are ignored.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid table handle, entry or entry field; -ENOSPC: Table full.</p>
<p>Definition at line <b>200</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>typedef</b> int(* rte_swx_table_lookup_t) (void *table, void *mailbox, uint8_t **key, uint64_t *action_id, uint8_t **action_data, size_t *entry_id, int *hit)</h3>
<p>Table lookup</p>

<p>The table lookup operation searches a given key in the table and upon its completion it returns an indication of whether the key is found in the table (lookup hit) or not (lookup miss). In case of lookup hit, the action_id and the action_data associated with the key are also returned.</p>

<p>Multiple invocations of this function may be required in order to complete a single table lookup operation for a given table and a given lookup key. The completion of the table lookup operation is flagged by a return value of 1; in case of a return value of 0, the function must be invoked again with exactly the same arguments.</p>

<p>The mailbox argument is used to store the context of an on-going table lookup operation. The mailbox mechanism allows for multiple concurrent table lookup operations into the same table.</p>

<p>The typical reason an implementation may choose to split the table lookup operation into multiple steps is to hide the latency of the inherent memory read operations: before a read operation with the source data likely not in the CPU cache, the source data prefetch is issued and the table lookup operation is postponed in favor of some other unrelated work, which the CPU executes in parallel with the source data being fetched into the CPU cache; later on, the table lookup operation is resumed, this time with the source data likely to be read from the CPU cache with no CPU pipeline stall, which significantly improves the table lookup performance.</p>

<p>The table entry consists of the action ID and the action data. Each table entry is unique, although different table entries can have identical content, i.e. same values for the action ID and the action data. The table entry ID is also returned by the table lookup operation. It can be used to index into an external array of resources such as counters, registers or meters to identify the resource directly associated with the current table entry with no need to store the corresponding index into the table entry. The index of the external resource is thus auto-generated instead of being stored in the table entry.</p>

<p><b>Parameters</b></p>
<p><i>table</i> Table handle.
<br/>
<i>mailbox</i> Mailbox for the current table lookup operation.
<br/>
<i>key</i> Lookup key. Its size mult be equal to the table <i>key_size</i>. If the latter is zero, then the lookup key must be NULL.
<br/>
<i>action_id</i> ID of the action associated with the <i>key</i>. Must point to a valid 64-bit variable. Only valid when the function returns 1 and <i>hit</i> is set to true.
<br/>
<i>action_data</i> Action data for the <i>action_id</i> action. Must point to a valid array of table <i>action_data_size</i> bytes. Only valid when the function returns 1 and <i>hit</i> is set to true.
<br/>
<i>entry_id</i> Table entry unique ID. Must point to a valid 32-bit variable. Only valid when the function returns 1 and <i>hit</i> is set to true.
<br/>
<i>hit</i> Only valid when the function returns 1. Set to non-zero (true) on table lookup hit and to zero (false) on table lookup miss.</p>
<p><b>Returns</b></p>
<p>0 when the table lookup operation is not yet completed, and 1 when the table lookup operation is completed. No other return values are allowed.</p>
<p>Definition at line <b>265</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_table_free_t) (void *table)</h3>
<p>Table free</p>

<p><b>Parameters</b></p>
<p><i>table</i> Table handle.</p>
<p>Definition at line <b>280</b> of file <b>rte_swx_table.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_swx_table_match_type</b></h3>
<p>Match type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SWX_TABLE_MATCH_WILDCARD </i></b></dt> 
<dd>Wildcard Match (WM).</dd> 
<dt><b><i>RTE_SWX_TABLE_MATCH_LPM </i></b></dt> 
<dd>Longest Prefix Match (LPM).</dd> 
<dt><b><i>RTE_SWX_TABLE_MATCH_EXACT </i></b></dt> 
<dd>Exact Match (EM).</dd>
</dl>
<p>Definition at line <b>21</b> of file <b>rte_swx_table.h</b>.</p> <h2>Function Documentation</h2> <h3>RTE_TAILQ_HEAD (rte_swx_table_entry_list , <b>rte_swx_table_entry</b> )</h3>
<p>List of table entries.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
