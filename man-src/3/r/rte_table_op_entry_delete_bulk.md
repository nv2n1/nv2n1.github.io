---
title: "rte_table_op_entry_delete_bulk(3)"
name: "rte_table_op_entry_delete_bulk"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_op_entry_delete_bulk/"
description: "rte_table.h"
---

<p>rte_table.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_port.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_table_stats struct rte_table_ops</p><h3>Typedefs</h3><pre><code>typedef void *(* rte_table_op_create) (void *params, int socket_id, uint32_t entry_size)
typedef int(* rte_table_op_free) (void *table)
typedef int(* rte_table_op_entry_add) (void *table, void *key, void *entry, int *key_found, void **entry_ptr)
typedef int(* rte_table_op_entry_delete) (void *table, void *key, int *key_found, void *entry)
typedef int(* rte_table_op_entry_add_bulk) (void *table, void **keys, void **entries, uint32_t n_keys, int *key_found, void **entries_ptr)
typedef int(* rte_table_op_entry_delete_bulk) (void *table, void **keys, uint32_t n_keys, int *key_found, void **entries)
typedef int(* rte_table_op_lookup) (void *table, struct rte_mbuf **pkts, uint64_t pkts_mask, uint64_t *lookup_hit_mask, void **entries)
typedef int(* rte_table_op_stats_read) (void *table, struct rte_table_stats *stats, int clear)</code></pre><h2>Detailed Description</h2>
<p>RTE Table</p>

<p>This tool is part of the DPDK Packet Framework tool suite and provides a standard interface to implement different types of lookup tables for data plane processing.</p>

<p>Virtually any search algorithm that can uniquely associate data to a lookup key can be fitted under this lookup table abstraction. For the flow table use-case, the lookup key is an n-tuple of packet fields that uniquely identifies a traffic flow, while data represents actions and action meta-data associated with the same traffic flow.</p>
<p>Definition in file <b>rte_table.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void *(* rte_table_op_create) (void *params, int socket_id, uint32_t entry_size)</h3>
<p>Lookup table create</p>

<p><b>Parameters</b></p>
<p><i>params</i> Parameters for lookup table creation. The underlying data structure is different for each lookup table type.
<br/>
<i>socket_id</i> CPU socket ID (e.g. for memory allocation purpose)
<br/>
<i>entry_size</i> Data size of each lookup table entry (measured in bytes)</p>
<p><b>Returns</b></p>
<p>Handle to lookup table instance</p>
<p>Definition at line <b>47</b> of file <b>rte_table.h</b>.</p> <h3><b>typedef</b> int(* rte_table_op_free) (void *table)</h3>
<p>Lookup table free</p>

<p><b>Parameters</b></p>
<p><i>table</i> Handle to lookup table instance</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>58</b> of file <b>rte_table.h</b>.</p> <h3><b>typedef</b> int(* rte_table_op_entry_add) (void *table, void *key, void *entry, int *key_found, void **entry_ptr)</h3>
<p>Lookup table entry add</p>

<p><b>Parameters</b></p>
<p><i>table</i> Handle to lookup table instance
<br/>
<i>key</i> Lookup key
<br/>
<i>entry</i> Data to be associated with the current key. This parameter has to point to a valid memory buffer where the first entry_size bytes (table create parameter) are populated with the data.
<br/>
<i>key_found</i> After successful invocation, *key_found is set to a value different than 0 if the current key is already present in the table and to 0 if not. This pointer has to be set to a valid memory location before the table entry add function is called.
<br/>
<i>entry_ptr</i> After successful invocation, *entry_ptr stores the handle to the table entry containing the data associated with the current key. This handle can be used to perform further read-write accesses to this entry. This handle is valid until the key is deleted from the table or the same key is re-added to the table, typically to associate it with different data. This pointer has to be set to a valid memory location before the function is called.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>87</b> of file <b>rte_table.h</b>.</p> <h3><b>typedef</b> int(* rte_table_op_entry_delete) (void *table, void *key, int *key_found, void *entry)</h3>
<p>Lookup table entry delete</p>

<p><b>Parameters</b></p>
<p><i>table</i> Handle to lookup table instance
<br/>
<i>key</i> Lookup key
<br/>
<i>key_found</i> After successful invocation, *key_found is set to a value different than 0 if the current key was present in the table before the delete operation was performed and to 0 if not. This pointer has to be set to a valid memory location before the table entry delete function is called.
<br/>
<i>entry</i> After successful invocation, if the key is found in the table (*key found is different than 0 after function call is completed) and entry points to a valid buffer (entry is set to a value different than NULL before the function is called), then the first entry_size bytes (table create parameter) in *entry store a copy of table entry that contained the data associated with the current key before the key was deleted.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>116</b> of file <b>rte_table.h</b>.</p> <h3><b>typedef</b> int(* rte_table_op_entry_add_bulk) (void *table, void **keys, void **entries, uint32_t n_keys, int *key_found, void **entries_ptr)</h3>
<p>Lookup table entry add bulk</p>

<p><b>Parameters</b></p>
<p><i>table</i> Handle to lookup table instance
<br/>
<i>keys</i> Array containing lookup keys
<br/>
<i>entries</i> Array containing data to be associated with each key. Every item in the array has to point to a valid memory buffer where the first entry_size bytes (table create parameter) are populated with the data.
<br/>
<i>n_keys</i> Number of keys to add
<br/>
<i>key_found</i> After successful invocation, key_found for every item in the array is set to a value different than 0 if the current key is already present in the table and to 0 if not. This pointer has to be set to a valid memory location before the table entry add function is called.
<br/>
<i>entries_ptr</i> After successful invocation, array *entries_ptr stores the handle to the table entry containing the data associated with every key. This handle can be used to perform further read-write accesses to this entry. This handle is valid until the key is deleted from the table or the same key is re-added to the table, typically to associate it with different data. This pointer has to be set to a valid memory location before the function is called.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>151</b> of file <b>rte_table.h</b>.</p> <h3><b>typedef</b> int(* rte_table_op_entry_delete_bulk) (void *table, void **keys, uint32_t n_keys, int *key_found, void **entries)</h3>
<p>Lookup table entry delete bulk</p>

<p><b>Parameters</b></p>
<p><i>table</i> Handle to lookup table instance
<br/>
<i>keys</i> Array containing lookup keys
<br/>
<i>n_keys</i> Number of keys to delete
<br/>
<i>key_found</i> After successful invocation, key_found for every item in the array is set to a value different than 0if the current key was present in the table before the delete operation was performed and to 0 if not. This pointer has to be set to a valid memory location before the table entry delete function is called.
<br/>
<i>entries</i> If entries pointer is NULL, this pointer is ignored for every entry found. Else, after successful invocation, if specific key is found in the table (key_found is different than 0 for this item after function call is completed) and item of entry array points to a valid buffer (entry is set to a value different than NULL before the function is called), then the first entry_size bytes (table create parameter) in *entry store a copy of table entry that contained the data associated with the current key before the key was deleted.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>186</b> of file <b>rte_table.h</b>.</p> <h3><b>typedef</b> int(* rte_table_op_lookup) (void *table, struct <b>rte_mbuf</b> **pkts, uint64_t pkts_mask, uint64_t *lookup_hit_mask, void **entries)</h3>
<p>Lookup table lookup</p>

<p><b>Parameters</b></p>
<p><i>table</i> Handle to lookup table instance
<br/>
<i>pkts</i> Burst of input packets specified as array of up to 64 pointers to struct <b>rte_mbuf</b>
<br/>
<i>pkts_mask</i> 64-bit bitmask specifying which packets in the input burst are valid. When pkts_mask bit n is set, then element n of pkts array is pointing to a valid packet. Otherwise, element n of pkts array does not point to a valid packet, therefore it will not be accessed.
<br/>
<i>lookup_hit_mask</i> Once the table lookup operation is completed, this 64-bit bitmask specifies which of the valid packets in the input burst resulted in lookup hit. For each valid input packet (pkts_mask bit n is set), the following are true on lookup hit: lookup_hit_mask bit n is set, element n of entries array is valid and it points to the lookup table entry that was hit. For each valid input packet (pkts_mask bit n is set), the following are true on lookup miss: lookup_hit_mask bit n is not set and element n of entries array is not valid.
<br/>
<i>entries</i> Once the table lookup operation is completed, this array provides the lookup table entries that were hit, as described above. It is required that this array is always pre-allocated by the caller of this function with exactly 64 elements. The implementation is allowed to speculatively modify the elements of this array, so elements marked as invalid in lookup_hit_mask once the table lookup operation is completed might have been modified by this function.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>226</b> of file <b>rte_table.h</b>.</p> <h3><b>typedef</b> int(* rte_table_op_stats_read) (void *table, struct <b>rte_table_stats</b> *stats, int clear)</h3>
<p>Lookup table stats read</p>

<p><b>Parameters</b></p>
<p><i>table</i> Handle to lookup table instance
<br/>
<i>stats</i> Handle to table stats struct to copy data
<br/>
<i>clear</i> Flag indicating that stats should be cleared after read</p>
<p><b>Returns</b></p>
<p>Error code or 0 on success.</p>
<p>Definition at line <b>246</b> of file <b>rte_table.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
