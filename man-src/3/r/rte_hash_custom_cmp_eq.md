---
title: "rte_hash_custom_cmp_eq(3)"
name: "rte_hash_custom_cmp_eq"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_hash_custom_cmp_eq/"
description: "rte_hash"
---

<p>rte_hash</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cuckoo_hash.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_HASH_NAMESIZE] uint32_t entries uint32_t num_buckets struct rte_ring * free_slots struct lcore_cache * local_free_slots struct rte_hash_rcu_config * hash_rcu_cfg struct rte_rcu_qsbr_dq * dq uint32_t key_len uint8_t hw_trans_mem_support uint8_t use_local_cache uint8_t readwrite_concur_support uint8_t ext_table_support uint8_t no_free_on_del uint8_t readwrite_concur_lf_support uint8_t writer_takes_lock rte_hash_function hash_func uint32_t hash_func_init_val rte_hash_cmp_eq_t rte_hash_custom_cmp_eq enum cmp_jump_table_case cmp_jump_table_idx unsigned int sig_cmp_fn uint32_t bucket_bitmask uint32_t key_entry_size void * key_store struct rte_hash_bucket * buckets rte_rwlock_t * readwrite_lock struct rte_hash_bucket * buckets_ext struct rte_ring * free_ext_bkts uint32_t * tbl_chng_cnt</p><h2>Detailed Description</h2>
<p>A hash table structure.</p>
<p>Definition at line <b>149</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_HASH_NAMESIZE</b>]</h3>
<p>Name of the hash.</p>
<p>Definition at line <b>150</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint32_t entries</h3>
<p>Total table entries.</p>
<p>Definition at line <b>151</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint32_t num_buckets</h3>
<p>Number of buckets in table.</p>
<p>Definition at line <b>152</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>struct <b>rte_ring</b>* free_slots</h3>
<p>Ring that stores all indexes of the free slots in the key table</p>
<p>Definition at line <b>154</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>struct lcore_cache* local_free_slots</h3>
<p>Local cache per lcore, storing some indexes of the free slots</p>
<p>Definition at line <b>157</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>struct <b>rte_hash_rcu_config</b>* hash_rcu_cfg</h3>
<p>HASH RCU QSBR configuration structure</p>
<p>Definition at line <b>161</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>struct rte_rcu_qsbr_dq* dq</h3>
<p>RCU QSBR defer queue.</p>
<p>Definition at line <b>163</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint32_t key_len</h3>
<p>Length of hash key.</p>
<p>Definition at line <b>167</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint8_t hw_trans_mem_support</h3>
<p>If hardware transactional memory is used.</p>
<p>Definition at line <b>169</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint8_t use_local_cache</h3>
<p>If multi-writer support is enabled, use local cache to allocate key-store slots.</p>
<p>Definition at line <b>171</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint8_t readwrite_concur_support</h3>
<p>If read-write concurrency support is enabled</p>
<p>Definition at line <b>175</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint8_t ext_table_support</h3>
<p>Enable extendable bucket table</p>
<p>Definition at line <b>177</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint8_t no_free_on_del</h3>
<p>If key index should be freed on calling rte_hash_del_xxx APIs. If this is set, rte_hash_free_key_with_position must be called to free the key index associated with the deleted entry. This flag is enabled by default.</p>
<p>Definition at line <b>178</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint8_t readwrite_concur_lf_support</h3>
<p>If read-write concurrency lock free support is enabled</p>
<p>Definition at line <b>184</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint8_t writer_takes_lock</h3>
<p>Indicates if the writer threads need to take lock</p>
<p>Definition at line <b>186</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3><b>rte_hash_function</b> hash_func</h3>
<p>Function used to calculate hash.</p>
<p>Definition at line <b>188</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint32_t hash_func_init_val</h3>
<p>Init value used by hash_func.</p>
<p>Definition at line <b>189</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3><b>rte_hash_cmp_eq_t</b> rte_hash_custom_cmp_eq</h3>
<p>Custom function used to compare keys.</p>
<p>Definition at line <b>190</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>enum cmp_jump_table_case cmp_jump_table_idx</h3>
<p>Indicates which compare function to use.</p>
<p>Definition at line <b>192</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>unsigned int sig_cmp_fn</h3>
<p>Indicates which signature compare function to use.</p>
<p>Definition at line <b>194</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint32_t bucket_bitmask</h3>
<p>Bitmask for getting bucket index from hash signature.</p>
<p>Definition at line <b>196</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint32_t key_entry_size</h3>
<p>Size of each key entry.</p>
<p>Definition at line <b>198</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>void* key_store</h3>
<p>Table storing all keys and data</p>
<p>Definition at line <b>200</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>struct <b>rte_hash_bucket</b>* buckets</h3>
<p>Table with buckets storing all the hash values and key indexes to the key table.</p>
<p>Definition at line <b>201</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>rte_rwlock_t* readwrite_lock</h3>
<p>Read-write lock thread-safety.</p>
<p>Definition at line <b>205</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>struct <b>rte_hash_bucket</b>* buckets_ext</h3>
<p>Extra buckets array</p>
<p>Definition at line <b>206</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>struct <b>rte_ring</b>* free_ext_bkts</h3>
<p>Ring of indexes of free buckets</p>
<p>Definition at line <b>207</b> of file <b>rte_cuckoo_hash.h</b>.</p> <h3>uint32_t* tbl_chng_cnt</h3>
<p>Indicates if the hash table changed from last read.</p>
<p>Definition at line <b>215</b> of file <b>rte_cuckoo_hash.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
