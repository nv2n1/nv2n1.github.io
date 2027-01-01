---
title: "rte_fbk_hash_delete_key_with_bucket(3)"
name: "rte_fbk_hash_delete_key_with_bucket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_fbk_hash_delete_key_with_bucket/"
description: "rte_fbk_hash.h"
---

<p>rte_fbk_hash.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;errno.h&gt;
#include &lt;string.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_hash_crc.h&gt;
#include &lt;rte_jhash.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_fbk_hash_params union rte_fbk_hash_entry struct rte_fbk_hash_table</p><h3>Macros</h3><pre><code>#define RTE_FBK_HASH_INIT_VAL_DEFAULT 0xFFFFFFFF
#define RTE_FBK_HASH_ENTRIES_MAX (1 &lt;&lt; 20)
#define RTE_FBK_HASH_ENTRIES_PER_BUCKET_MAX 256
#define RTE_FBK_HASH_NAMESIZE 32</code></pre><h3>Typedefs</h3><pre><code>typedef uint32_t(* rte_fbk_hash_fn) (uint32_t key, uint32_t init_val)</code></pre><h3>Functions</h3><p>static uint32_t rte_fbk_hash_get_bucket (const struct rte_fbk_hash_table *ht, uint32_t key) static int rte_fbk_hash_add_key_with_bucket (struct rte_fbk_hash_table *ht, uint32_t key, uint16_t value, uint32_t bucket) static int rte_fbk_hash_add_key (struct rte_fbk_hash_table *ht, uint32_t key, uint16_t value) static int rte_fbk_hash_delete_key_with_bucket (struct rte_fbk_hash_table *ht, uint32_t key, uint32_t bucket) static int rte_fbk_hash_delete_key (struct rte_fbk_hash_table *ht, uint32_t key) static int rte_fbk_hash_lookup_with_bucket (const struct rte_fbk_hash_table *ht, uint32_t key, uint32_t bucket) static int rte_fbk_hash_lookup (const struct rte_fbk_hash_table *ht, uint32_t key) static void rte_fbk_hash_clear_all (struct rte_fbk_hash_table *ht) static double rte_fbk_hash_get_load_factor (struct rte_fbk_hash_table *ht) struct rte_fbk_hash_table * rte_fbk_hash_find_existing (const char *name) void rte_fbk_hash_free (struct rte_fbk_hash_table *ht) struct rte_fbk_hash_table * rte_fbk_hash_create (const struct rte_fbk_hash_params *params) __rte_malloc __rte_dealloc(rte_fbk_hash_free</p><h2>Detailed Description</h2>
<p>This is a hash table implementation for four byte keys (fbk).</p>

<p>Note that the return value of the add function should always be checked as, if a bucket is full, the key is not added even if there is space in other buckets. This keeps the lookup function very simple and therefore fast.</p>
<p>Definition in file <b>rte_fbk_hash.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_FBK_HASH_INIT_VAL_DEFAULT 0xFFFFFFFF</h3>
<p>Initialising value used when calculating hash.</p>
<p>Definition at line <b>33</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>#define RTE_FBK_HASH_ENTRIES_MAX (1 &lt;&lt; 20)</h3>
<p>The maximum number of entries in the hash table that is supported.</p>
<p>Definition at line <b>37</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>#define RTE_FBK_HASH_ENTRIES_PER_BUCKET_MAX 256</h3>
<p>The maximum number of entries in each bucket that is supported.</p>
<p>Definition at line <b>40</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>#define RTE_FBK_HASH_NAMESIZE 32</h3>
<p>Maximum size of string for naming the hash.</p>
<p>Definition at line <b>43</b> of file <b>rte_fbk_hash.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint32_t(* rte_fbk_hash_fn) (uint32_t key, uint32_t init_val)</h3>
<p>Type of function that can be used for calculating the hash value.</p>
<p>Definition at line <b>46</b> of file <b>rte_fbk_hash.h</b>.</p> <h2>Function Documentation</h2> <h3>uint32_t rte_fbk_hash_get_bucket (const struct <b>rte_fbk_hash_table</b> * ht, uint32_t key) [inline], [static]</h3>
<p>Find the offset into hash table of the bucket containing a particular key.</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Pointer to hash table.
<br/>
<i>key</i> Key to calculate bucket for.</p>
<p><b>Returns</b></p>
<p>Offset into hash table.</p>
<p>Definition at line <b>95</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>int rte_fbk_hash_add_key_with_bucket (struct <b>rte_fbk_hash_table</b> * ht, uint32_t key, uint16_t value, uint32_t bucket) [inline], [static]</h3>
<p>Add a key to an existing hash table with bucket id. This operation is not multi-thread safe and should only be called from one thread.</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Hash table to add the key to.
<br/>
<i>key</i> Key to add to the hash table.
<br/>
<i>value</i> Value to associate with key.
<br/>
<i>bucket</i> Bucket to associate with key.</p>
<p><b>Returns</b></p>
<p>0 if ok, or negative value on error.</p>
<p>Definition at line <b>118</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>int rte_fbk_hash_add_key (struct <b>rte_fbk_hash_table</b> * ht, uint32_t key, uint16_t value) [inline], [static]</h3>
<p>Add a key to an existing hash table. This operation is not multi-thread safe and should only be called from one thread.</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Hash table to add the key to.
<br/>
<i>key</i> Key to add to the hash table.
<br/>
<i>value</i> Value to associate with key.</p>
<p><b>Returns</b></p>
<p>0 if ok, or negative value on error.</p>
<p>Definition at line <b>163</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>int rte_fbk_hash_delete_key_with_bucket (struct <b>rte_fbk_hash_table</b> * ht, uint32_t key, uint32_t bucket) [inline], [static]</h3>
<p>Remove a key with a given bucket id from an existing hash table. This operation is not multi-thread safe and should only be called from one thread.</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Hash table to remove the key from.
<br/>
<i>key</i> Key to remove from the hash table.
<br/>
<i>bucket</i> Bucket id associate with key.</p>
<p><b>Returns</b></p>
<p>0 if ok, or negative value on error.</p>
<p>Definition at line <b>185</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>int rte_fbk_hash_delete_key (struct <b>rte_fbk_hash_table</b> * ht, uint32_t key) [inline], [static]</h3>
<p>Remove a key from an existing hash table. This operation is not multi-thread safe and should only be called from one thread.</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Hash table to remove the key from.
<br/>
<i>key</i> Key to remove from the hash table.</p>
<p><b>Returns</b></p>
<p>0 if ok, or negative value on error.</p>
<p>Definition at line <b>228</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>int rte_fbk_hash_lookup_with_bucket (const struct <b>rte_fbk_hash_table</b> * ht, uint32_t key, uint32_t bucket) [inline], [static]</h3>
<p>Find a key in the hash table with a given bucketid. This operation is multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Hash table to look in.
<br/>
<i>key</i> Key to find.
<br/>
<i>bucket</i> Bucket associate to the key.</p>
<p><b>Returns</b></p>
<p>The value that was associated with the key, or negative value on error.</p>
<p>Definition at line <b>248</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>int rte_fbk_hash_lookup (const struct <b>rte_fbk_hash_table</b> * ht, uint32_t key) [inline], [static]</h3>
<p>Find a key in the hash table. This operation is multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Hash table to look in.
<br/>
<i>key</i> Key to find.</p>
<p><b>Returns</b></p>
<p>The value that was associated with the key, or negative value on error.</p>
<p>Definition at line <b>278</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>void rte_fbk_hash_clear_all (struct <b>rte_fbk_hash_table</b> * ht) [inline], [static]</h3>
<p>Delete all entries in a hash table. This operation is not multi-thread safe and should only be called from one thread.</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Hash table to delete entries in.</p>
<p>Definition at line <b>292</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>double rte_fbk_hash_get_load_factor (struct <b>rte_fbk_hash_table</b> * ht) [inline], [static]</h3>
<p>Find what fraction of entries are being used.</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Hash table to find how many entries are being used in.</p>
<p><b>Returns</b></p>
<p>Load factor of the hash table, or negative value on error.</p>
<p>Definition at line <b>307</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>struct <b>rte_fbk_hash_table</b> * rte_fbk_hash_find_existing (const char * name)</h3>
<p>Performs a lookup for an existing hash table, and returns a pointer to the table if found.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the hash table to find</p>
<p><b>Returns</b></p>
<p>pointer to hash table structure or NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return.</dd>
</dl> <h3>void rte_fbk_hash_free (struct <b>rte_fbk_hash_table</b> * ht)</h3>
<p>Free all memory used by a hash table. Has no effect on hash tables allocated in memory zones</p>

<p><b>Parameters</b></p>
<p><i>ht</i> Hash table to deallocate.</p> <h3>struct <b>rte_fbk_hash_table</b> * rte_fbk_hash_create (const struct <b>rte_fbk_hash_params</b> * params)</h3>
<p>Create a new hash table for use with four byte keys.</p>

<p><b>Parameters</b></p>
<p><i>params</i> Parameters used in creation of hash table.</p>
<p><b>Returns</b></p>
<p>Pointer to hash table structure that is used in future hash table operations, or NULL on error with rte_errno set appropriately. Possible rte_errno error values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>E_RTE_SECONDARY - function was called from a secondary process instance</li> <li>EINVAL - invalid parameter value passed to function</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
