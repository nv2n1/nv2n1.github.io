---
title: "rte_table_hash_ext_ops(3)"
name: "rte_table_hash_ext_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_hash_ext_ops/"
description: "rte_table_hash.h"
---

<p>rte_table_hash.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include 'rte_table.h'</code></pre><h3>Data Structures</h3><p>struct rte_table_hash_params</p><h3>Typedefs</h3><pre><code>typedef uint64_t(* rte_table_hash_op_hash) (void *key, void *key_mask, uint32_t key_size, uint64_t seed)</code></pre><h3>Variables</h3><p>struct rte_table_ops rte_table_hash_ext_ops struct rte_table_ops rte_table_hash_lru_ops</p><h2>Detailed Description</h2>
<p>RTE Table Hash</p>

<p>These tables use the exact match criterion to uniquely associate data to lookup keys.</p>

<p>Hash table types:</p>
<dl> 
<dt>1.</dt> 
<dd>Entry add strategy on bucket full: a. Least Recently Used (LRU): One of the existing keys in the bucket is deleted and the new key is added in its place. The number of keys in each bucket never grows bigger than 4. The logic to pick the key to be dropped from the bucket is LRU. The hash table lookup operation maintains the order in which the keys in the same bucket are hit, so every time a key is hit, it becomes the new Most Recently Used (MRU) key, i.e. the most unlikely candidate for drop. When a key is added to the bucket, it also becomes the new MRU key. When a key needs to be picked and dropped, the most likely candidate for drop, i.e. the current LRU key, is always picked. The LRU logic requires maintaining specific data structures per each bucket. Use-cases: flow cache, etc. b. Extendable bucket (ext): The bucket is extended with space for 4 more keys. This is done by allocating additional memory at table init time, which is used to create a pool of free keys (the size of this pool is configurable and always a multiple of 4). On key add operation, the allocation of a group of 4 keys only happens successfully within the limit of free keys, otherwise the key add operation fails. On key delete operation, a group of 4 keys is freed back to the pool of free keys when the key to be deleted is the only key that was used within its group of 4 keys at that time. On key lookup operation, if the current bucket is in extended state and a match is not found in the first group of 4 keys, the search continues beyond the first group of 4 keys, potentially until all keys in this bucket are examined. The extendable bucket logic requires maintaining specific data structures per table and per each bucket. Use-cases: flow table, etc.</dd> 
<dt>2.</dt> 
<dd>Key size: a. Configurable key size b. Single key size (8-byte, 16-byte or 32-byte key size)</dd>
</dl>
<p>Definition in file <b>rte_table_hash.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint64_t(* rte_table_hash_op_hash) (void *key, void *key_mask, uint32_t key_size, uint64_t seed)</h3>
<p>Hash function</p>
<p>Definition at line <b>56</b> of file <b>rte_table_hash.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_table_ops</b> rte_table_hash_ext_ops [extern]</h3>
<p>Extendable bucket hash table operations</p> <h3>struct <b>rte_table_ops</b> rte_table_hash_lru_ops [extern]</h3>
<p>LRU hash table operations</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
