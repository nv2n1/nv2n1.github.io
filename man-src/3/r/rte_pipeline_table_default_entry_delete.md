---
title: "rte_pipeline_table_default_entry_delete(3)"
name: "rte_pipeline_table_default_entry_delete"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pipeline_table_default_entry_delete/"
description: "rte_pipeline.h"
---

<p>rte_pipeline.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_port.h&gt;
#include &lt;rte_table.h&gt;
#include &lt;rte_common.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pipeline_params struct rte_pipeline_port_in_stats struct rte_pipeline_port_out_stats struct rte_pipeline_table_stats struct rte_pipeline_table_entry struct rte_pipeline_table_params struct rte_pipeline_port_in_params struct rte_pipeline_port_out_params</p><h3>Macros</h3><pre><code>#define RTE_PIPELINE_TABLE_MAX 64
#define RTE_PIPELINE_PORT_IN_MAX 64
#define RTE_PIPELINE_PORT_OUT_MAX 64</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_pipeline_table_action_handler_hit) (struct rte_pipeline *p, struct rte_mbuf **pkts, uint64_t pkts_mask, struct rte_pipeline_table_entry **entries, void *arg)
typedef int(* rte_pipeline_table_action_handler_miss) (struct rte_pipeline *p, struct rte_mbuf **pkts, uint64_t pkts_mask, struct rte_pipeline_table_entry *entry, void *arg)
typedef int(* rte_pipeline_port_in_action_handler) (struct rte_pipeline *p, struct rte_mbuf **pkts, uint32_t n, void *arg)
typedef int(* rte_pipeline_port_out_action_handler) (struct rte_pipeline *p, struct rte_mbuf **pkts, uint64_t pkts_mask, void *arg)</code></pre><h3>Enumerations</h3><p>enum rte_pipeline_action { RTE_PIPELINE_ACTION_DROP = 0, RTE_PIPELINE_ACTION_PORT, RTE_PIPELINE_ACTION_PORT_META, RTE_PIPELINE_ACTION_TABLE, RTE_PIPELINE_ACTIONS }</p><h3>Functions</h3><pre><code>struct rte_pipeline * rte_pipeline_create (struct rte_pipeline_params *params)
int rte_pipeline_free (struct rte_pipeline *p)
int rte_pipeline_check (struct rte_pipeline *p)
int rte_pipeline_run (struct rte_pipeline *p)
int rte_pipeline_flush (struct rte_pipeline *p)
int rte_pipeline_table_create (struct rte_pipeline *p, struct rte_pipeline_table_params *params, uint32_t *table_id)
int rte_pipeline_table_default_entry_add (struct rte_pipeline *p, uint32_t table_id, struct rte_pipeline_table_entry *default_entry, struct rte_pipeline_table_entry **default_entry_ptr)
int rte_pipeline_table_default_entry_delete (struct rte_pipeline *p, uint32_t table_id, struct rte_pipeline_table_entry *entry)
int rte_pipeline_table_entry_add (struct rte_pipeline *p, uint32_t table_id, void *key, struct rte_pipeline_table_entry *entry, int *key_found, struct rte_pipeline_table_entry **entry_ptr)
int rte_pipeline_table_entry_delete (struct rte_pipeline *p, uint32_t table_id, void *key, int *key_found, struct rte_pipeline_table_entry *entry)
int rte_pipeline_table_entry_add_bulk (struct rte_pipeline *p, uint32_t table_id, void **keys, struct rte_pipeline_table_entry **entries, uint32_t n_keys, int *key_found, struct rte_pipeline_table_entry **entries_ptr)
int rte_pipeline_table_entry_delete_bulk (struct rte_pipeline *p, uint32_t table_id, void **keys, uint32_t n_keys, int *key_found, struct rte_pipeline_table_entry **entries)
int rte_pipeline_table_stats_read (struct rte_pipeline *p, uint32_t table_id, struct rte_pipeline_table_stats *stats, int clear)
int rte_pipeline_port_in_create (struct rte_pipeline *p, struct rte_pipeline_port_in_params *params, uint32_t *port_id)
int rte_pipeline_port_in_connect_to_table (struct rte_pipeline *p, uint32_t port_id, uint32_t table_id)
int rte_pipeline_port_in_enable (struct rte_pipeline *p, uint32_t port_id)
int rte_pipeline_port_in_disable (struct rte_pipeline *p, uint32_t port_id)
int rte_pipeline_port_in_stats_read (struct rte_pipeline *p, uint32_t port_id, struct rte_pipeline_port_in_stats *stats, int clear)
int rte_pipeline_port_out_create (struct rte_pipeline *p, struct rte_pipeline_port_out_params *params, uint32_t *port_id)
int rte_pipeline_port_out_stats_read (struct rte_pipeline *p, uint32_t port_id, struct rte_pipeline_port_out_stats *stats, int clear)
int rte_pipeline_port_out_packet_insert (struct rte_pipeline *p, uint32_t port_id, struct rte_mbuf *pkt)
int rte_pipeline_ah_packet_hijack (struct rte_pipeline *p, uint64_t pkts_mask)
int rte_pipeline_ah_packet_drop (struct rte_pipeline *p, uint64_t pkts_mask)</code></pre><h2>Detailed Description</h2>
<p>RTE Pipeline</p>

<p>This tool is part of the DPDK Packet Framework tool suite and provides a standard methodology (logically similar to OpenFlow) for rapid development of complex packet processing pipelines out of ports, tables and actions.</p>

<p><b>Basic operation.</b> A pipeline is constructed by connecting its input ports to its output ports through a chain of lookup tables. As result of lookup operation into the current table, one of the table entries (or the default table entry, in case of lookup miss) is identified to provide the actions to be executed on the current packet and the associated action meta-data. The behavior of user actions is defined through the configurable table action handler, while the reserved actions define the next hop for the current packet (either another table, an output port or packet drop) and are handled transparently by the framework.</p>

<p><b>Initialization and run-time flows.</b> Once all the pipeline elements (input ports, tables, output ports) have been created, input ports connected to tables, table action handlers configured, tables populated with the initial set of entries (actions and action meta-data) and input ports enabled, the pipeline runs automatically, pushing packets from input ports to tables and output ports. At each table, the identified user actions are being executed, resulting in action meta-data (stored in the table entry) and packet meta-data (stored with the packet descriptor) being updated. The pipeline tables can have further updates and input ports can be disabled or enabled later on as required.</p>

<p><b>Multi-core scaling.</b> Typically, each CPU core will run its own pipeline instance. Complex application-level pipelines can be implemented by interconnecting multiple CPU core-level pipelines in tree-like topologies, as the same port devices (e.g. SW rings) can serve as output ports for the pipeline running on CPU core A, as well as input ports for the pipeline running on CPU core B. This approach enables the application development using the pipeline (CPU cores connected serially), cluster/run-to-completion (CPU cores connected in parallel) or mixed (pipeline of CPU core clusters) programming models.</p>

<p><b>Thread safety.</b> It is possible to have multiple pipelines running on the same CPU core, but it is not allowed (for thread safety reasons) to have multiple CPU cores running the same pipeline instance.</p>
<p>Definition in file <b>rte_pipeline.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PIPELINE_TABLE_MAX 64</h3>
<p>Maximum number of tables allowed for any given pipeline instance. The value of this parameter cannot be changed.</p>
<p>Definition at line <b>200</b> of file <b>rte_pipeline.h</b>.</p> <h3>#define RTE_PIPELINE_PORT_IN_MAX 64</h3>
<p>Maximum number of input ports allowed for any given pipeline instance. The value of this parameter cannot be changed.</p>
<p>Definition at line <b>531</b> of file <b>rte_pipeline.h</b>.</p> <h3>#define RTE_PIPELINE_PORT_OUT_MAX 64</h3>
<p>Maximum number of output ports allowed for any given pipeline instance. The value of this parameter cannot be changed.</p>
<p>Definition at line <b>662</b> of file <b>rte_pipeline.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_pipeline_table_action_handler_hit) (struct rte_pipeline *p, struct <b>rte_mbuf</b> **pkts, uint64_t pkts_mask, struct <b>rte_pipeline_table_entry</b> **entries, void *arg)</h3>
<p>Pipeline table action handler on lookup hit</p>

<p>The action handler can decide to drop packets by resetting the associated packet bit in the pkts_mask parameter. In this case, the action handler is required not to free the packet buffer, which will be freed eventually by the pipeline.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>pkts</i> Burst of input packets specified as array of up to 64 pointers to struct <b>rte_mbuf</b>
<br/>
<i>pkts_mask</i> 64-bit bitmask specifying which packets in the input burst are valid. When pkts_mask bit n is set, then element n of pkts array is pointing to a valid packet and element n of entries array is pointing to a valid table entry associated with the packet, with the association typically done by the table lookup operation. Otherwise, element n of pkts array and element n of entries array will not be accessed.
<br/>
<i>entries</i> Set of table entries specified as array of up to 64 pointers to struct <b>rte_pipeline_table_entry</b>
<br/>
<i>arg</i> Opaque parameter registered by the user at the pipeline table creation time</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>255</b> of file <b>rte_pipeline.h</b>.</p> <h3><b>typedef</b> int(* rte_pipeline_table_action_handler_miss) (struct rte_pipeline *p, struct <b>rte_mbuf</b> **pkts, uint64_t pkts_mask, struct <b>rte_pipeline_table_entry</b> *entry, void *arg)</h3>
<p>Pipeline table action handler on lookup miss</p>

<p>The action handler can decide to drop packets by resetting the associated packet bit in the pkts_mask parameter. In this case, the action handler is required not to free the packet buffer, which will be freed eventually by the pipeline.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>pkts</i> Burst of input packets specified as array of up to 64 pointers to struct <b>rte_mbuf</b>
<br/>
<i>pkts_mask</i> 64-bit bitmask specifying which packets in the input burst are valid. When pkts_mask bit n is set, then element n of pkts array is pointing to a valid packet. Otherwise, element n of pkts array will not be accessed.
<br/>
<i>entry</i> Single table entry associated with all the valid packets from the input burst, specified as pointer to struct <b>rte_pipeline_table_entry</b>. This entry is the pipeline table default entry that is associated by the table lookup operation with the input packets that have resulted in lookup miss.
<br/>
<i>arg</i> Opaque parameter registered by the user at the pipeline table creation time</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>291</b> of file <b>rte_pipeline.h</b>.</p> <h3><b>typedef</b> int(* rte_pipeline_port_in_action_handler) (struct rte_pipeline *p, struct <b>rte_mbuf</b> **pkts, uint32_t n, void *arg)</h3>
<p>Pipeline input port action handler</p>

<p>The action handler can decide to drop packets by resetting the associated packet bit in the pkts_mask parameter. In this case, the action handler is required not to free the packet buffer, which will be freed eventually by the pipeline.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>pkts</i> Burst of input packets specified as array of up to 64 pointers to struct <b>rte_mbuf</b>
<br/>
<i>n</i> Number of packets in the input burst. This parameter specifies that elements 0 to (n-1) of pkts array are valid.
<br/>
<i>arg</i> Opaque parameter registered by the user at the pipeline table creation time</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>555</b> of file <b>rte_pipeline.h</b>.</p> <h3><b>typedef</b> int(* rte_pipeline_port_out_action_handler) (struct rte_pipeline *p, struct <b>rte_mbuf</b> **pkts, uint64_t pkts_mask, void *arg)</h3>
<p>Pipeline output port action handler</p>

<p>The action handler can decide to drop packets by resetting the associated packet bit in the pkts_mask parameter. In this case, the action handler is required not to free the packet buffer, which will be freed eventually by the pipeline.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>pkts</i> Burst of input packets specified as array of up to 64 pointers to struct <b>rte_mbuf</b>
<br/>
<i>pkts_mask</i> 64-bit bitmask specifying which packets in the input burst are valid. When pkts_mask bit n is set, then element n of pkts array is pointing to a valid packet. Otherwise, element n of pkts array will not be accessed.
<br/>
<i>arg</i> Opaque parameter registered by the user at the pipeline table creation time</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>687</b> of file <b>rte_pipeline.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_pipeline_action</b></h3>
<p>Reserved actions</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PIPELINE_ACTION_DROP </i></b></dt> 
<dd>Drop the packet</dd> 
<dt><b><i>RTE_PIPELINE_ACTION_PORT </i></b></dt> 
<dd>Send packet to output port</dd> 
<dt><b><i>RTE_PIPELINE_ACTION_PORT_META </i></b></dt> 
<dd>Send packet to output port read from packet meta-data</dd> 
<dt><b><i>RTE_PIPELINE_ACTION_TABLE </i></b></dt> 
<dd>Send packet to table</dd> 
<dt><b><i>RTE_PIPELINE_ACTIONS </i></b></dt> 
<dd>Number of reserved actions</dd>
</dl>
<p>Definition at line <b>178</b> of file <b>rte_pipeline.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_pipeline * rte_pipeline_create (struct <b>rte_pipeline_params</b> * params)</h3>
<p>Pipeline create</p>

<p><b>Parameters</b></p>
<p><i>params</i> Parameters for pipeline creation</p>
<p><b>Returns</b></p>
<p>Handle to pipeline instance on success or NULL otherwise</p> <h3>int rte_pipeline_free (struct rte_pipeline * p)</h3>
<p>Pipeline free</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_check (struct rte_pipeline * p)</h3>
<p>Pipeline consistency check</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_run (struct rte_pipeline * p)</h3>
<p>Pipeline run</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance</p>
<p><b>Returns</b></p>
<p>Number of packets read and processed</p> <h3>int rte_pipeline_flush (struct rte_pipeline * p)</h3>
<p>Pipeline flush</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_table_create (struct rte_pipeline * p, struct <b>rte_pipeline_table_params</b> * params, uint32_t * table_id)</h3>
<p>Pipeline table create</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>params</i> Parameters for pipeline table creation
<br/>
<i>table_id</i> Table ID. Valid only within the scope of table IDs of the current pipeline. Only returned after a successful invocation.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_table_default_entry_add (struct rte_pipeline * p, uint32_t table_id, struct <b>rte_pipeline_table_entry</b> * default_entry, struct <b>rte_pipeline_table_entry</b> ** default_entry_ptr)</h3>
<p>Pipeline table default entry add</p>

<p>The contents of the table default entry is updated with the provided actions and meta-data. When the default entry is not configured (by using this function), the built-in default entry has the action &quot;Drop&quot; and meta-data set to all-zeros.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>table_id</i> Table ID (returned by previous invocation of pipeline table create)
<br/>
<i>default_entry</i> New contents for the table default entry
<br/>
<i>default_entry_ptr</i> On successful invocation, pointer to the default table entry which can be used for further read-write accesses to this table entry. This pointer is valid until the default entry is deleted or re-added.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_table_default_entry_delete (struct rte_pipeline * p, uint32_t table_id, struct <b>rte_pipeline_table_entry</b> * entry)</h3>
<p>Pipeline table default entry delete</p>

<p>The new contents of the table default entry is set to reserved action &quot;Dropthe packet&quot; with meta-data cleared (i.e. set to all-zeros).</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>table_id</i> Table ID (returned by previous invocation of pipeline table create)
<br/>
<i>entry</i> On successful invocation, when entry points to a valid buffer, the previous contents of the table default entry (as it was just before the delete operation) is copied to this buffer</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_table_entry_add (struct rte_pipeline * p, uint32_t table_id, void * key, struct <b>rte_pipeline_table_entry</b> * entry, int * key_found, struct <b>rte_pipeline_table_entry</b> ** entry_ptr)</h3>
<p>Pipeline table entry add</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>table_id</i> Table ID (returned by previous invocation of pipeline table create)
<br/>
<i>key</i> Table entry key
<br/>
<i>entry</i> New contents for the table entry identified by key
<br/>
<i>key_found</i> On successful invocation, set to TRUE (value different than 0) if key was already present in the table before the add operation and to FALSE (value 0) if not
<br/>
<i>entry_ptr</i> On successful invocation, pointer to the table entry associated with key. This can be used for further read-write accesses to this table entry and is valid until the key is deleted from the table or re-added (usually for associating different actions and/or action meta-data to the current key)</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_table_entry_delete (struct rte_pipeline * p, uint32_t table_id, void * key, int * key_found, struct <b>rte_pipeline_table_entry</b> * entry)</h3>
<p>Pipeline table entry delete</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>table_id</i> Table ID (returned by previous invocation of pipeline table create)
<br/>
<i>key</i> Table entry key
<br/>
<i>key_found</i> On successful invocation, set to TRUE (value different than 0) if key was found in the table before the delete operation and to FALSE (value 0) if not
<br/>
<i>entry</i> On successful invocation, when key is found in the table and entry points to a valid buffer, the table entry contents (as it was before the delete was performed) is copied to this buffer</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_table_entry_add_bulk (struct rte_pipeline * p, uint32_t table_id, void ** keys, struct <b>rte_pipeline_table_entry</b> ** entries, uint32_t n_keys, int * key_found, struct <b>rte_pipeline_table_entry</b> ** entries_ptr)</h3>
<p>Pipeline table entry add bulk</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>table_id</i> Table ID (returned by previous invocation of pipeline table create)
<br/>
<i>keys</i> Array containing table entry keys
<br/>
<i>entries</i> Array containing new contents for every table entry identified by key
<br/>
<i>n_keys</i> Number of keys to add
<br/>
<i>key_found</i> On successful invocation, key_found for every item in the array is set to TRUE (value different than 0) if key was already present in the table before the add operation and to FALSE (value 0) if not
<br/>
<i>entries_ptr</i> On successful invocation, array *entries_ptr stores pointer to every table entry associated with key. This can be used for further read-write accesses to this table entry and is valid until the key is deleted from the table or re-added (usually for associating different actions and/or action meta-data to the current key)</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_table_entry_delete_bulk (struct rte_pipeline * p, uint32_t table_id, void ** keys, uint32_t n_keys, int * key_found, struct <b>rte_pipeline_table_entry</b> ** entries)</h3>
<p>Pipeline table entry delete bulk</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>table_id</i> Table ID (returned by previous invocation of pipeline table create)
<br/>
<i>keys</i> Array containing table entry keys
<br/>
<i>n_keys</i> Number of keys to delete
<br/>
<i>key_found</i> On successful invocation, key_found for every item in the array is set to TRUE (value different than 0) if key was found in the table before the delete operation and to FALSE (value 0) if not
<br/>
<i>entries</i> If entries pointer is NULL, this pointer is ignored for every entry found. Else, after successful invocation, if specific key is found in the table and entry points to a valid buffer, the table entry contents (as it was before the delete was performed) is copied to this buffer.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_table_stats_read (struct rte_pipeline * p, uint32_t table_id, struct <b>rte_pipeline_table_stats</b> * stats, int clear)</h3>
<p>Read pipeline table stats.</p>

<p>This function reads table statistics identified by <i>table_id</i> of given pipeline <i>p</i>.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance.
<br/>
<i>table_id</i> Port ID what stats will be returned.
<br/>
<i>stats</i> Statistics buffer.
<br/>
<i>clear</i> If not 0 clear stats after reading.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_port_in_create (struct rte_pipeline * p, struct <b>rte_pipeline_port_in_params</b> * params, uint32_t * port_id)</h3>
<p>Pipeline input port create</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>params</i> Parameters for pipeline input port creation
<br/>
<i>port_id</i> Input port ID. Valid only within the scope of input port IDs of the current pipeline. Only returned after a successful invocation.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_port_in_connect_to_table (struct rte_pipeline * p, uint32_t port_id, uint32_t table_id)</h3>
<p>Pipeline input port connect to table</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>port_id</i> Port ID (returned by previous invocation of pipeline input port create)
<br/>
<i>table_id</i> Table ID (returned by previous invocation of pipeline table create)</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_port_in_enable (struct rte_pipeline * p, uint32_t port_id)</h3>
<p>Pipeline input port enable</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>port_id</i> Port ID (returned by previous invocation of pipeline input port create)</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_port_in_disable (struct rte_pipeline * p, uint32_t port_id)</h3>
<p>Pipeline input port disable</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>port_id</i> Port ID (returned by previous invocation of pipeline input port create)</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_port_in_stats_read (struct rte_pipeline * p, uint32_t port_id, struct <b>rte_pipeline_port_in_stats</b> * stats, int clear)</h3>
<p>Read pipeline port in stats.</p>

<p>This function reads port in statistics identified by <i>port_id</i> of given pipeline <i>p</i>.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance.
<br/>
<i>port_id</i> Port ID what stats will be returned.
<br/>
<i>stats</i> Statistics buffer.
<br/>
<i>clear</i> If not 0 clear stats after reading.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_port_out_create (struct rte_pipeline * p, struct <b>rte_pipeline_port_out_params</b> * params, uint32_t * port_id)</h3>
<p>Pipeline output port create</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>params</i> Parameters for pipeline output port creation
<br/>
<i>port_id</i> Output port ID. Valid only within the scope of output port IDs of the current pipeline. Only returned after a successful invocation.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_port_out_stats_read (struct rte_pipeline * p, uint32_t port_id, struct <b>rte_pipeline_port_out_stats</b> * stats, int clear)</h3>
<p>Read pipeline port out stats.</p>

<p>This function reads port out statistics identified by <i>port_id</i> of given pipeline <i>p</i>.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance.
<br/>
<i>port_id</i> Port ID what stats will be returned.
<br/>
<i>stats</i> Statistics buffer.
<br/>
<i>clear</i> If not 0 clear stats after reading.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_port_out_packet_insert (struct rte_pipeline * p, uint32_t port_id, struct <b>rte_mbuf</b> * pkt)</h3>
<p>Action handler packet insert to output port</p>

<p>This function can be called by any input/output port or table action handler to send a packet out through one of the pipeline output ports. This packet is generated by the action handler, i.e. this packet is not part of the burst of packets read from one of the pipeline input ports and currently processed by the pipeline (this packet is not an element of the pkts array input parameter of the action handler).</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>port_id</i> Output port ID (returned by previous invocation of pipeline output port create) to send the packet specified by pkt
<br/>
<i>pkt</i> New packet generated by the action handler</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_ah_packet_hijack (struct rte_pipeline * p, uint64_t pkts_mask)</h3>
<p>Action handler packet hijack</p>

<p>This function can be called by any input/output port or table action handler to hijack selected packets from the burst of packets read from one of the pipeline input ports and currently processed by the pipeline. The hijacked packets are removed from any further pipeline processing, with the action handler now having the full ownership for these packets.</p>

<p>The action handler can further send the hijacked packets out through any pipeline output port by calling the rte_pipeline_ah_port_out_packet_insert() function. The action handler can also drop these packets by calling the <b>rte_pktmbuf_free()</b> function, although a better alternative is provided by the action handler using the <b>rte_pipeline_ah_packet_drop()</b> function.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>pkts_mask</i> 64-bit bitmask specifying which of the packets handed over for processing to the action handler is to be hijacked by the action handler. When pkts_mask bit n is set, then element n of the pkts array (input argument to the action handler) is hijacked.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h3>int rte_pipeline_ah_packet_drop (struct rte_pipeline * p, uint64_t pkts_mask)</h3>
<p>Action handler packet drop</p>

<p>This function is called by the pipeline action handlers (port in/out, table) to drop the packets selected using packet mask.</p>

<p>This function can be called by any input/output port or table action handler to drop selected packets from the burst of packets read from one of the pipeline input ports and currently processed by the pipeline. The dropped packets are removed from any further pipeline processing and the packet buffers are eventually freed to their buffer pool.</p>

<p>This function updates the drop statistics counters correctly, therefore the recommended approach for dropping packets by the action handlers is to call this function as opposed to the action handler hijacking the packets first and then dropping them invisibly to the pipeline (by using the <b>rte_pktmbuf_free()</b> function).</p>

<p><b>Parameters</b></p>
<p><i>p</i> Handle to pipeline instance
<br/>
<i>pkts_mask</i> 64-bit bitmask specifying which of the packets handed over for processing to the action handler is to be dropped by the action handler. When pkts_mask bit n is set, then element n of the pkts array (input argument to the action handler) is dropped.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
