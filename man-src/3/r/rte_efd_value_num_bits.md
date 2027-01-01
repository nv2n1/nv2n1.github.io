---
title: "RTE_EFD_VALUE_NUM_BITS(3)"
name: "rte_efd_value_num_bits"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_efd_value_num_bits/"
description: "rte_efd.h"
---

<p>rte_efd.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_EFD_VALUE_NUM_BITS (8)
#define RTE_EFD_BURST_MAX (32)
#define RTE_EFD_NAMESIZE 32</code></pre><h3>Functions</h3><pre><code>struct rte_efd_table * rte_efd_create (const char *name, uint32_t max_num_rules, uint32_t key_len, uint64_t online_cpu_socket_bitmask, uint8_t offline_cpu_socket)
void rte_efd_free (struct rte_efd_table *table)
struct rte_efd_table * rte_efd_find_existing (const char *name)
int rte_efd_update (struct rte_efd_table *table, unsigned int socket_id, const void *key, efd_value_t value)
int rte_efd_delete (struct rte_efd_table *table, unsigned int socket_id, const void *key, efd_value_t *prev_value)
efd_value_t rte_efd_lookup (const struct rte_efd_table *table, unsigned int socket_id, const void *key)
void rte_efd_lookup_bulk (const struct rte_efd_table *table, unsigned int socket_id, int num_keys, const void **key_list, efd_value_t *value_list)</code></pre><h2>Detailed Description</h2>
<p>RTE EFD Table</p>
<p>Definition in file <b>rte_efd.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_EFD_VALUE_NUM_BITS (8)</h3>
<p>!!! This parameter should be adjusted for your application !!!</p>

<p>This parameter adjusts the number of bits of value that can be stored in the table. For example, setting the number of bits to 3 will allow storing 8 values in the table (between 0 and 7).</p>

<p>This number directly affects the performance of both lookups and insertion. In general, performance decreases as more bits are stored in the table.</p>

<p>This number is directly proportional to the size of the online region used for lookups.</p>

<p>Note that due to the way the CPU operates on memory, best lookup performance will be achieved when RTE_EFD_VALUE_NUM_BITS is a multiple of 8. These values align the hash indexes on 16-byte boundaries. The greatest performance drop is moving from 8-&gt;9 bits, 16-&gt;17 bits, etc.</p>

<p>This value must be between 1 and 32</p>
<p>Definition at line <b>65</b> of file <b>rte_efd.h</b>.</p> <h3>#define RTE_EFD_BURST_MAX (32)</h3>
<p>Maximum number of keys that can be looked up in one call to efd_lookup_bulk</p>
<p>Definition at line <b>99</b> of file <b>rte_efd.h</b>.</p> <h3>#define RTE_EFD_NAMESIZE 32</h3>
<p>Maximum number of characters in efd name.</p>
<p>Definition at line <b>103</b> of file <b>rte_efd.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_efd_table * rte_efd_create (const char * name, uint32_t max_num_rules, uint32_t key_len, uint64_t online_cpu_socket_bitmask, uint8_t offline_cpu_socket)</h3>
<p>Creates an EFD table with a single offline region and multiple per-socket internally-managed copies of the online table used for lookups</p>

<p><b>Parameters</b></p>
<p><i>name</i> EFD table name
<br/>
<i>max_num_rules</i> Minimum number of rules the table should be sized to hold. Will be rounded up to the next smallest valid table size
<br/>
<i>key_len</i> Length of the key
<br/>
<i>online_cpu_socket_bitmask</i> Bitmask specifying which sockets should get a copy of the online table. LSB = socket 0, etc.
<br/>
<i>offline_cpu_socket</i> Identifies the socket where the offline table will be allocated (and most efficiently accessed in the case of updates/insertions)</p>
<p><b>Returns</b></p>
<p>EFD table, or NULL if table allocation failed or the bitmask is invalid</p> <h3>void rte_efd_free (struct rte_efd_table * table)</h3>
<p>Releases the resources from an EFD table</p>

<p><b>Parameters</b></p>
<p><i>table</i> Pointer to table allocated with <b>rte_efd_create()</b>. If table is NULL, no operation is performed.</p> <h3>struct rte_efd_table * rte_efd_find_existing (const char * name)</h3>
<p>Find an existing EFD table object and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the EFD table as passed to <b>rte_efd_create()</b></p>
<p><b>Returns</b></p>
<p>Pointer to EFD table or NULL if object not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - value not available for return</dd>
</dl> <h3>int rte_efd_update (struct rte_efd_table * table, unsigned int socket_id, const void * key, efd_value_t value)</h3>
<p>Computes an updated table entry for the supplied key/value pair. The update is then immediately applied to the provided table and all socket-local copies of the chunks are updated. This operation is not multi-thread safe and should only be called one from thread.</p>

<p><b>Parameters</b></p>
<p><i>table</i> EFD table to reference
<br/>
<i>socket_id</i> Socket ID to use to lookup existing value (ideally caller's socket id)
<br/>
<i>key</i> EFD table key to modify
<br/>
<i>value</i> Value to associate with the key</p>
<p><b>Returns</b></p>
<p>RTE_EFD_UPDATE_WARN_GROUP_FULL Operation is insert, and the last available space in the key's group was just used Future inserts may fail as groups fill up This operation was still successful, and entry contains a valid update RTE_EFD_UPDATE_FAILED Either the EFD failed to find a suitable perfect hash or the group was full This is a fatal error, and the table is now in an indeterminate state RTE_EFD_UPDATE_NO_CHANGE Operation resulted in no change to the table (same value already exists) 0 - success</p> <h3>int rte_efd_delete (struct rte_efd_table * table, unsigned int socket_id, const void * key, efd_value_t * prev_value)</h3>
<p>Removes any value currently associated with the specified key from the table This operation is not multi-thread safe and should only be called from one thread.</p>

<p><b>Parameters</b></p>
<p><i>table</i> EFD table to reference
<br/>
<i>socket_id</i> Socket ID to use to lookup existing value (ideally caller's socket id)
<br/>
<i>key</i> EFD table key to delete
<br/>
<i>prev_value</i> If not NULL, will store the previous value here before deleting it</p>
<p><b>Returns</b></p>
<p>0 - successfully found and deleted the key nonzero otherwise</p> <h3>efd_value_t rte_efd_lookup (const struct rte_efd_table * table, unsigned int socket_id, const void * key)</h3>
<p>Looks up the value associated with a key This operation is multi-thread safe.</p>

<p>NOTE: Lookups will <i>always</i> succeed - this is a property of using a perfect hash table. If the specified key was never inserted, a pseudorandom answer will be returned. There is no way to know based on the lookup if the key was ever inserted originally, so this must be tracked elsewhere.</p>

<p><b>Parameters</b></p>
<p><i>table</i> EFD table to reference
<br/>
<i>socket_id</i> Socket ID to use to lookup existing value (ideally caller's socket id)
<br/>
<i>key</i> EFD table key to look up</p>
<p><b>Returns</b></p>
<p>Value associated with the key, or random junk if they key was never inserted</p> <h3>void rte_efd_lookup_bulk (const struct rte_efd_table * table, unsigned int socket_id, int num_keys, const void ** key_list, efd_value_t * value_list)</h3>
<p>Looks up the value associated with several keys. This operation is multi-thread safe.</p>

<p>NOTE: Lookups will <i>always</i> succeed - this is a property of using a perfect hash table. If the specified key was never inserted, a pseudorandom answer will be returned. There is no way to know based on the lookup if the key was ever inserted originally, so this must be tracked elsewhere.</p>

<p><b>Parameters</b></p>
<p><i>table</i> EFD table to reference
<br/>
<i>socket_id</i> Socket ID to use to lookup existing value (ideally caller's socket id)
<br/>
<i>num_keys</i> Number of keys in the key_list array, must be less than RTE_EFD_BURST_MAX
<br/>
<i>key_list</i> Array of num_keys pointers which point to keys to look up
<br/>
<i>value_list</i> Array of size num_keys where lookup values will be stored</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
