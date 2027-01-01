---
title: "RTE_HASH_EXTRA_FLAGS_TRANS_MEM_SUPPORT(3)"
name: "rte_hash_extra_flags_trans_mem_support"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_hash_extra_flags_trans_mem_support/"
description: "rte_hash.h"
---

<p>rte_hash.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stddef.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_rcu_qsbr.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_hash_parameters struct rte_hash_rcu_config</p><h3>Macros</h3><pre><code>#define RTE_HASH_ENTRIES_MAX (1 &lt;&lt; 30)
#define RTE_HASH_NAMESIZE 32
#define RTE_HASH_LOOKUP_BULK_MAX 64
#define RTE_HASH_EXTRA_FLAGS_TRANS_MEM_SUPPORT 0x01
#define RTE_HASH_EXTRA_FLAGS_MULTI_WRITER_ADD 0x02
#define RTE_HASH_EXTRA_FLAGS_RW_CONCURRENCY 0x04
#define RTE_HASH_EXTRA_FLAGS_EXT_TABLE 0x08
#define RTE_HASH_EXTRA_FLAGS_NO_FREE_ON_DEL 0x10
#define RTE_HASH_EXTRA_FLAGS_RW_CONCURRENCY_LF 0x20</code></pre><h3>Typedefs</h3><pre><code>typedef uint32_t hash_sig_t
typedef uint32_t(* rte_hash_function) (const void *key, uint32_t key_len, uint32_t init_val)
typedef int(* rte_hash_cmp_eq_t) (const void *key1, const void *key2, size_t key_len)
typedef void(* rte_hash_free_key_data) (void *p, void *key_data)</code></pre><h3>Enumerations</h3><p>enum rte_hash_qsbr_mode { RTE_HASH_QSBR_MODE_DQ = 0, RTE_HASH_QSBR_MODE_SYNC }</p><h3>Functions</h3><pre><code>void rte_hash_free (struct rte_hash *h)
struct rte_hash * rte_hash_create (const struct rte_hash_parameters *params) __rte_malloc __rte_dealloc(rte_hash_free
struct rte_hash void rte_hash_set_cmp_func (struct rte_hash *h, rte_hash_cmp_eq_t func)
struct rte_hash * rte_hash_find_existing (const char *name)
void rte_hash_reset (struct rte_hash *h)
int32_t rte_hash_count (const struct rte_hash *h)
int32_t rte_hash_max_key_id (const struct rte_hash *h)
int rte_hash_add_key_data (const struct rte_hash *h, const void *key, void *data)
int32_t rte_hash_add_key_with_hash_data (const struct rte_hash *h, const void *key, hash_sig_t sig, void *data)
int32_t rte_hash_add_key (const struct rte_hash *h, const void *key)
int32_t rte_hash_add_key_with_hash (const struct rte_hash *h, const void *key, hash_sig_t sig)
int32_t rte_hash_del_key (const struct rte_hash *h, const void *key)
int32_t rte_hash_del_key_with_hash (const struct rte_hash *h, const void *key, hash_sig_t sig)
int rte_hash_get_key_with_position (const struct rte_hash *h, const int32_t position, void **key)
int rte_hash_free_key_with_position (const struct rte_hash *h, const int32_t position)
int rte_hash_lookup_data (const struct rte_hash *h, const void *key, void **data)
int rte_hash_lookup_with_hash_data (const struct rte_hash *h, const void *key, hash_sig_t sig, void **data)
int32_t rte_hash_lookup (const struct rte_hash *h, const void *key)
int32_t rte_hash_lookup_with_hash (const struct rte_hash *h, const void *key, hash_sig_t sig)
hash_sig_t rte_hash_hash (const struct rte_hash *h, const void *key)
int rte_hash_lookup_bulk_data (const struct rte_hash *h, const void **keys, uint32_t num_keys, uint64_t *hit_mask, void *data[])
int rte_hash_lookup_with_hash_bulk (const struct rte_hash *h, const void **keys, hash_sig_t *sig, uint32_t num_keys, int32_t *positions)
int rte_hash_lookup_with_hash_bulk_data (const struct rte_hash *h, const void **keys, hash_sig_t *sig, uint32_t num_keys, uint64_t *hit_mask, void *data[])
int rte_hash_lookup_bulk (const struct rte_hash *h, const void **keys, uint32_t num_keys, int32_t *positions)
int32_t rte_hash_iterate (const struct rte_hash *h, const void **key, void **data, uint32_t *next)
int rte_hash_rcu_qsbr_add (struct rte_hash *h, struct rte_hash_rcu_config *cfg)
__rte_experimental int rte_hash_rcu_qsbr_dq_reclaim (struct rte_hash *h, unsigned int *freed, unsigned int *pending, unsigned int *available)</code></pre><h2>Detailed Description</h2>
<p>RTE Hash Table</p>
<p>Definition in file <b>rte_hash.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_HASH_ENTRIES_MAX (1 &lt;&lt; 30)</h3>
<p>Maximum size of hash table that can be created.</p>
<p>Definition at line <b>25</b> of file <b>rte_hash.h</b>.</p> <h3>#define RTE_HASH_NAMESIZE 32</h3>
<p>Maximum number of characters in hash name.</p>
<p>Definition at line <b>28</b> of file <b>rte_hash.h</b>.</p> <h3>#define RTE_HASH_LOOKUP_BULK_MAX 64</h3>
<p>Maximum number of keys that can be searched for using rte_hash_lookup_bulk.</p>
<p>Definition at line <b>31</b> of file <b>rte_hash.h</b>.</p> <h3>#define RTE_HASH_EXTRA_FLAGS_TRANS_MEM_SUPPORT 0x01</h3>
<p>Enable Hardware transactional memory support.</p>
<p>Definition at line <b>35</b> of file <b>rte_hash.h</b>.</p> <h3>#define RTE_HASH_EXTRA_FLAGS_MULTI_WRITER_ADD 0x02</h3>
<p>Default behavior of insertion, single writer/multi writer</p>
<p>Definition at line <b>38</b> of file <b>rte_hash.h</b>.</p> <h3>#define RTE_HASH_EXTRA_FLAGS_RW_CONCURRENCY 0x04</h3>
<p>Flag to support reader writer concurrency</p>
<p>Definition at line <b>41</b> of file <b>rte_hash.h</b>.</p> <h3>#define RTE_HASH_EXTRA_FLAGS_EXT_TABLE 0x08</h3>
<p>Flag to indicate the extendable bucket table feature should be used</p>
<p>Definition at line <b>44</b> of file <b>rte_hash.h</b>.</p> <h3>#define RTE_HASH_EXTRA_FLAGS_NO_FREE_ON_DEL 0x10</h3>
<p>Flag to disable freeing of key index on hash delete. Refer to rte_hash_del_xxx APIs for more details. This is enabled by default when RTE_HASH_EXTRA_FLAGS_RW_CONCURRENCY_LF is enabled. However, if internal RCU is enabled, freeing of internal memory/index is done on delete</p>
<p>Definition at line <b>52</b> of file <b>rte_hash.h</b>.</p> <h3>#define RTE_HASH_EXTRA_FLAGS_RW_CONCURRENCY_LF 0x20</h3>
<p>Flag to support lock free reader writer concurrency. Both single writer and multi writer use cases are supported.</p>
<p>Definition at line <b>57</b> of file <b>rte_hash.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint32_t <b>hash_sig_t</b></h3>
<p>The type of hash value of a key. It should be a value of at least 32bit with fully random pattern.</p>
<p>Definition at line <b>63</b> of file <b>rte_hash.h</b>.</p> <h3><b>typedef</b> uint32_t(* rte_hash_function) (const void *key, uint32_t key_len, uint32_t init_val)</h3>
<p>Type of function that can be used for calculating the hash value.</p>
<p>Definition at line <b>66</b> of file <b>rte_hash.h</b>.</p> <h3><b>typedef</b> int(* rte_hash_cmp_eq_t) (const void *key1, const void *key2, size_t key_len)</h3>
<p>Type of function used to compare the hash key.</p>
<p>Definition at line <b>70</b> of file <b>rte_hash.h</b>.</p> <h3><b>typedef</b> void(* rte_hash_free_key_data) (void *p, void *key_data)</h3>
<p>Type of function used to free data stored in the key. Required when using internal RCU to allow application to free key-data once the key is returned to the ring of free key-slots.</p>
<p>Definition at line <b>77</b> of file <b>rte_hash.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_hash_qsbr_mode</b></h3>
<p>RCU reclamation modes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_HASH_QSBR_MODE_DQ </i></b></dt> 
<dd>Create defer queue for reclaim.</dd> 
<dt><b><i>RTE_HASH_QSBR_MODE_SYNC </i></b></dt> 
<dd>Use blocking mode reclaim. No defer queue created.</dd>
</dl>
<p>Definition at line <b>94</b> of file <b>rte_hash.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_hash_free (struct <b>rte_hash</b> * h)</h3>
<p>De-allocate all memory used by hash table.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to free, if NULL, the function does nothing.</p> <h3>struct <b>rte_hash</b> * rte_hash_create (const struct <b>rte_hash_parameters</b> * params)</h3>
<p>Create a new hash table.</p>

<p><b>Parameters</b></p>
<p><i>params</i> Parameters used to create and initialise the hash table.</p>
<p><b>Returns</b></p>
<p>Pointer to hash table structure that is used in future hash table operations, or NULL on error, with error code set in rte_errno. Possible rte_errno errors include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>E_RTE_SECONDARY - function was called from a secondary process instance</li> <li>ENOENT - missing entry</li> <li>EINVAL - invalid parameter passed to function</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3>struct <b>rte_hash</b> void rte_hash_set_cmp_func (struct <b>rte_hash</b> * h, <b>rte_hash_cmp_eq_t</b> func)</h3>
<p>Set a new hash compare function other than the default one.</p>

<p><b>Note</b></p>
<p>Function pointer does not work with multi-process, so do not use it in multi-process mode.</p>
<p><b>Parameters</b></p>
<p><i>h</i> Hash table for which the function is to be changed
<br/>
<i>func</i> New compare function</p> <h3>struct <b>rte_hash</b> * rte_hash_find_existing (const char * name)</h3>
<p>Find an existing hash table object and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the hash table as passed to <b>rte_hash_create()</b></p>
<p><b>Returns</b></p>
<p>Pointer to hash table or NULL if object not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - value not available for return</dd>
</dl> <h3>void rte_hash_reset (struct <b>rte_hash</b> * h)</h3>
<p>Reset all hash structure, by zeroing all entries. When RTE_HASH_EXTRA_FLAGS_RW_CONCURRENCY_LF is enabled, it is application's responsibility to make sure that none of the readers are referencing the hash table while calling this API.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to reset</p> <h3>int32_t rte_hash_count (const struct <b>rte_hash</b> * h)</h3>
<p>Return the number of keys in the hash table</p>
<p><b>Parameters</b></p>
<p><i>h</i> Hash table to query from</p>
<p><b>Returns</b></p> <ul> <li>-EINVAL if parameters are invalid</li> <li>A value indicating how many keys were inserted in the table.</li>
</ul> <h3>int32_t rte_hash_max_key_id (const struct <b>rte_hash</b> * h)</h3>
<p>Return the maximum key value ID that could possibly be returned by rte_hash_add_key function.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to query from</p>
<p><b>Returns</b></p> <ul> <li>-EINVAL if parameters are invalid</li> <li>A value indicating the max key ID of key slots present in the table.</li>
</ul> <h3>int rte_hash_add_key_data (const struct <b>rte_hash</b> * h, const void * key, void * data)</h3>
<p>Add a key-value pair to an existing hash table. This operation is not multi-thread safe and should only be called from one thread by default. Thread safety can be enabled by setting flag during table creation. If the key exists already in the table, this API updates its value with 'data' passed in this API. If RCU is configured with a free_key_data_func callback, the old data is automatically deferred-freed via RCU. Otherwise, it is the responsibility of the application to manage any memory associated with the old value. The readers might still be using the old value even after this API has returned.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to add the key to.
<br/>
<i>key</i> Key to add to the hash table.
<br/>
<i>data</i> Data to add to the hash table.</p>
<p><b>Returns</b></p> <ul> <li>0 if added successfully</li> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOSPC if there is no space in the hash for this key.</li>
</ul> <h3>int32_t rte_hash_add_key_with_hash_data (const struct <b>rte_hash</b> * h, const void * key, <b>hash_sig_t</b> sig, void * data)</h3>
<p>Add a key-value pair with a pre-computed hash value to an existing hash table. This operation is not multi-thread safe and should only be called from one thread by default. Thread safety can be enabled by setting flag during table creation. If the key exists already in the table, this API updates its value with 'data' passed in this API. If RCU is configured with a free_key_data_func callback, the old data is automatically deferred-freed via RCU. Otherwise, it is the responsibility of the application to manage any memory associated with the old value. The readers might still be using the old value even after this API has returned.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to add the key to.
<br/>
<i>key</i> Key to add to the hash table.
<br/>
<i>sig</i> Precomputed hash value for 'key'
<br/>
<i>data</i> Data to add to the hash table.</p>
<p><b>Returns</b></p> <ul> <li>0 if added successfully</li> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOSPC if there is no space in the hash for this key.</li>
</ul> <h3>int32_t rte_hash_add_key (const struct <b>rte_hash</b> * h, const void * key)</h3>
<p>Add a key to an existing hash table. This operation is not multi-thread safe and should only be called from one thread by default. Thread safety can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to add the key to.
<br/>
<i>key</i> Key to add to the hash table.</p>
<p><b>Returns</b></p> <ul> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOSPC if there is no space in the hash for this key.</li> <li>A non-negative value that can be used by the caller as an offset into an array of user data. This value is unique for this key. This unique key id may be larger than the user specified entry count when RTE_HASH_EXTRA_FLAGS_MULTI_WRITER_ADD flag is set.</li>
</ul> <h3>int32_t rte_hash_add_key_with_hash (const struct <b>rte_hash</b> * h, const void * key, <b>hash_sig_t</b> sig)</h3>
<p>Add a key to an existing hash table. This operation is not multi-thread safe and should only be called from one thread by default. Thread safety can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to add the key to.
<br/>
<i>key</i> Key to add to the hash table.
<br/>
<i>sig</i> Precomputed hash value for 'key'.</p>
<p><b>Returns</b></p> <ul> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOSPC if there is no space in the hash for this key.</li> <li>A non-negative value that can be used by the caller as an offset into an array of user data. This value is unique for this key. This unique key ID may be larger than the user specified entry count when RTE_HASH_EXTRA_FLAGS_MULTI_WRITER_ADD flag is set.</li>
</ul> <h3>int32_t rte_hash_del_key (const struct <b>rte_hash</b> * h, const void * key)</h3>
<p>Remove a key from an existing hash table. This operation is not multi-thread safe and should only be called from one thread by default. Thread safety can be enabled by setting flag during table creation. If RTE_HASH_EXTRA_FLAGS_NO_FREE_ON_DEL or RTE_HASH_EXTRA_FLAGS_RW_CONCURRENCY_LF is enabled and internal RCU is NOT enabled, the key index returned by rte_hash_add_key_xxx APIs will not be freed by this API. rte_hash_free_key_with_position API must be called additionally to free the index associated with the key. rte_hash_free_key_with_position API should be called after all the readers have stopped referencing the entry corresponding to this key. RCU mechanisms could be used to determine such a state.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to remove the key from.
<br/>
<i>key</i> Key to remove from the hash table.</p>
<p><b>Returns</b></p> <ul> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOENT if the key is not found.</li> <li>A non-negative value that can be used by the caller as an offset into an array of user data. This value is unique for this key, and is the same value that was returned when the key was added.</li>
</ul> <h3>int32_t rte_hash_del_key_with_hash (const struct <b>rte_hash</b> * h, const void * key, <b>hash_sig_t</b> sig)</h3>
<p>Remove a key from an existing hash table. This operation is not multi-thread safe and should only be called from one thread by default. Thread safety can be enabled by setting flag during table creation. If RTE_HASH_EXTRA_FLAGS_NO_FREE_ON_DEL or RTE_HASH_EXTRA_FLAGS_RW_CONCURRENCY_LF is enabled and internal RCU is NOT enabled, the key index returned by rte_hash_add_key_xxx APIs will not be freed by this API. rte_hash_free_key_with_position API must be called additionally to free the index associated with the key. rte_hash_free_key_with_position API should be called after all the readers have stopped referencing the entry corresponding to this key. RCU mechanisms could be used to determine such a state.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to remove the key from.
<br/>
<i>key</i> Key to remove from the hash table.
<br/>
<i>sig</i> Precomputed hash value for 'key'.</p>
<p><b>Returns</b></p> <ul> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOENT if the key is not found.</li> <li>A non-negative value that can be used by the caller as an offset into an array of user data. This value is unique for this key, and is the same value that was returned when the key was added.</li>
</ul> <h3>int rte_hash_get_key_with_position (const struct <b>rte_hash</b> * h, const int32_t position, void ** key)</h3>
<p>Find a key in the hash table given the position. This operation is multi-thread safe with regarding to other lookup threads. Read-write concurrency can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to get the key from.
<br/>
<i>position</i> Position returned when the key was inserted.
<br/>
<i>key</i> Output containing a pointer to the key</p>
<p><b>Returns</b></p> <ul> <li>0 if retrieved successfully</li> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOENT if no valid key is found in the given position.</li>
</ul> <h3>int rte_hash_free_key_with_position (const struct <b>rte_hash</b> * h, const int32_t position)</h3>
<p>Free a hash key in the hash table given the position of the key. This operation is not multi-thread safe and should only be called from one thread by default. Thread safety can be enabled by setting flag during table creation. If RTE_HASH_EXTRA_FLAGS_NO_FREE_ON_DEL or RTE_HASH_EXTRA_FLAGS_RW_CONCURRENCY_LF is enabled and internal RCU is NOT enabled, the key index returned by rte_hash_del_key_xxx APIs must be freed using this API. This API should be called after all the readers have stopped referencing the entry corresponding to this key. RCU mechanisms could be used to determine such a state. This API does not validate if the key is already freed.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to free the key from.
<br/>
<i>position</i> Position returned when the key was deleted.</p>
<p><b>Returns</b></p> <ul> <li>0 if freed successfully</li> <li>-EINVAL if the parameters are invalid.</li>
</ul> <h3>int rte_hash_lookup_data (const struct <b>rte_hash</b> * h, const void * key, void ** data)</h3>
<p>Find a key-value pair in the hash table. This operation is multi-thread safe with regarding to other lookup threads. Read-write concurrency can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to look in.
<br/>
<i>key</i> Key to find.
<br/>
<i>data</i> Output with pointer to data returned from the hash table.</p>
<p><b>Returns</b></p> <ul> <li>A non-negative value that can be used by the caller as an offset into an array of user data. This value is unique for this key, and is the same value that was returned when the key was added.</li> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOENT if the key is not found.</li>
</ul> <h3>int rte_hash_lookup_with_hash_data (const struct <b>rte_hash</b> * h, const void * key, <b>hash_sig_t</b> sig, void ** data)</h3>
<p>Find a key-value pair with a pre-computed hash value to an existing hash table. This operation is multi-thread safe with regarding to other lookup threads. Read-write concurrency can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to look in.
<br/>
<i>key</i> Key to find.
<br/>
<i>sig</i> Precomputed hash value for 'key'
<br/>
<i>data</i> Output with pointer to data returned from the hash table.</p>
<p><b>Returns</b></p> <ul> <li>A non-negative value that can be used by the caller as an offset into an array of user data. This value is unique for this key, and is the same value that was returned when the key was added.</li> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOENT if the key is not found.</li>
</ul> <h3>int32_t rte_hash_lookup (const struct <b>rte_hash</b> * h, const void * key)</h3>
<p>Find a key in the hash table. This operation is multi-thread safe with regarding to other lookup threads. Read-write concurrency can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to look in.
<br/>
<i>key</i> Key to find.</p>
<p><b>Returns</b></p> <ul> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOENT if the key is not found.</li> <li>A non-negative value that can be used by the caller as an offset into an array of user data. This value is unique for this key, and is the same value that was returned when the key was added.</li>
</ul> <h3>int32_t rte_hash_lookup_with_hash (const struct <b>rte_hash</b> * h, const void * key, <b>hash_sig_t</b> sig)</h3>
<p>Find a key in the hash table. This operation is multi-thread safe with regarding to other lookup threads. Read-write concurrency can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to look in.
<br/>
<i>key</i> Key to find.
<br/>
<i>sig</i> Precomputed hash value for 'key'.</p>
<p><b>Returns</b></p> <ul> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOENT if the key is not found.</li> <li>A non-negative value that can be used by the caller as an offset into an array of user data. This value is unique for this key, and is the same value that was returned when the key was added.</li>
</ul> <h3><b>hash_sig_t</b> rte_hash_hash (const struct <b>rte_hash</b> * h, const void * key)</h3>
<p>Calc a hash value by key. This operation is not multi-process safe.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to look in.
<br/>
<i>key</i> Key to find.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>hash value</dd>
</dl> <h3>int rte_hash_lookup_bulk_data (const struct <b>rte_hash</b> * h, const void ** keys, uint32_t num_keys, uint64_t * hit_mask, void * data[])</h3>
<p>Find multiple keys in the hash table. This operation is multi-thread safe with regarding to other lookup threads. Read-write concurrency can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to look in.
<br/>
<i>keys</i> A pointer to a list of keys to look for.
<br/>
<i>num_keys</i> How many keys are in the keys list (less than RTE_HASH_LOOKUP_BULK_MAX).
<br/>
<i>hit_mask</i> Output containing a bitmask with all successful lookups.
<br/>
<i>data</i> Output containing array of data returned from all the successful lookups.</p>
<p><b>Returns</b></p>
<p>-EINVAL if there's an error, otherwise number of successful lookups.</p> <h3>int rte_hash_lookup_with_hash_bulk (const struct <b>rte_hash</b> * h, const void ** keys, <b>hash_sig_t</b> * sig, uint32_t num_keys, int32_t * positions)</h3>
<p>Find multiple keys in the hash table with precomputed hash value array. This operation is multi-thread safe with regarding to other lookup threads. Read-write concurrency can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to look in.
<br/>
<i>keys</i> A pointer to a list of keys to look for.
<br/>
<i>sig</i> A pointer to a list of precomputed hash values for keys.
<br/>
<i>num_keys</i> How many keys are in the keys list (less than RTE_HASH_LOOKUP_BULK_MAX).
<br/>
<i>positions</i> Output containing a list of values, corresponding to the list of keys that can be used by the caller as an offset into an array of user data. These values are unique for each key, and are the same values that were returned when each key was added. If a key in the list was not found, then -ENOENT will be the value.</p>
<p><b>Returns</b></p>
<p>-EINVAL if there's an error, otherwise 0.</p> <h3>int rte_hash_lookup_with_hash_bulk_data (const struct <b>rte_hash</b> * h, const void ** keys, <b>hash_sig_t</b> * sig, uint32_t num_keys, uint64_t * hit_mask, void * data[])</h3>
<p>Find multiple keys in the hash table with precomputed hash value array. This operation is multi-thread safe with regarding to other lookup threads. Read-write concurrency can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to look in.
<br/>
<i>keys</i> A pointer to a list of keys to look for.
<br/>
<i>sig</i> A pointer to a list of precomputed hash values for keys.
<br/>
<i>num_keys</i> How many keys are in the keys list (less than RTE_HASH_LOOKUP_BULK_MAX).
<br/>
<i>hit_mask</i> Output containing a bitmask with all successful lookups.
<br/>
<i>data</i> Output containing array of data returned from all the successful lookups.</p>
<p><b>Returns</b></p>
<p>-EINVAL if there's an error, otherwise number of successful lookups.</p> <h3>int rte_hash_lookup_bulk (const struct <b>rte_hash</b> * h, const void ** keys, uint32_t num_keys, int32_t * positions)</h3>
<p>Find multiple keys in the hash table. This operation is multi-thread safe with regarding to other lookup threads. Read-write concurrency can be enabled by setting flag during table creation.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to look in.
<br/>
<i>keys</i> A pointer to a list of keys to look for.
<br/>
<i>num_keys</i> How many keys are in the keys list (less than RTE_HASH_LOOKUP_BULK_MAX).
<br/>
<i>positions</i> Output containing a list of values, corresponding to the list of keys that can be used by the caller as an offset into an array of user data. These values are unique for each key, and are the same values that were returned when each key was added. If a key in the list was not found, then -ENOENT will be the value.</p>
<p><b>Returns</b></p>
<p>-EINVAL if there's an error, otherwise 0.</p> <h3>int32_t rte_hash_iterate (const struct <b>rte_hash</b> * h, const void ** key, void ** data, uint32_t * next)</h3>
<p>Iterate through the hash table, returning key-value pairs.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Hash table to iterate
<br/>
<i>key</i> Output containing the key where current iterator was pointing at
<br/>
<i>data</i> Output containing the data associated with key. Returns NULL if data was not stored.
<br/>
<i>next</i> Pointer to iterator. Should be 0 to start iterating the hash table. Iterator is incremented after each call of this function.</p>
<p><b>Returns</b></p>
<p>Position where key was stored, if successful.</p><ul> <li>-EINVAL if the parameters are invalid.</li> <li>-ENOENT if end of the hash table.</li>
</ul> <h3>int rte_hash_rcu_qsbr_add (struct <b>rte_hash</b> * h, struct <b>rte_hash_rcu_config</b> * cfg)</h3>
<p>Associate RCU QSBR variable with a Hash object. This API should be called to enable the integrated RCU QSBR support and should be called immediately after creating the Hash object.</p>

<p><b>Parameters</b></p>
<p><i>h</i> the hash object to add RCU QSBR
<br/>
<i>cfg</i> RCU QSBR configuration</p>
<p><b>Returns</b></p>
<p>On success - 0 On error - 1 with error code set in rte_errno. Possible rte_errno codes are:</p><ul> <li>EINVAL - invalid pointer</li> <li>EEXIST - already added QSBR</li> <li>ENOMEM - memory allocation failure</li>
</ul> <h3>__rte_experimental int rte_hash_rcu_qsbr_dq_reclaim (struct <b>rte_hash</b> * h, unsigned int * freed, unsigned int * pending, unsigned int * available)</h3>
<p>Reclaim resources from the defer queue. This API reclaim the resources from the defer queue if rcu is enabled.</p>

<p><b>Parameters</b></p>
<p><i>h</i> The hash object to reclaim resources.
<br/>
<i>freed</i> Number of resources that were freed.
<br/>
<i>pending</i> Number of resources pending on the defer queue. This number might not be accurate if multi-thread safety is configured.
<br/>
<i>available</i> Number of resources that can be added to the defer queue. This number might not be accurate if multi-thread safety is configured.</p>
<p><b>Returns</b></p>
<p>On success - 0 On error - 1 with error code set in rte_errno. Possible rte_errno codes are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - invalid pointer</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
