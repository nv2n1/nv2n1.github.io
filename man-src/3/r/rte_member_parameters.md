---
title: "rte_member_parameters(3)"
name: "rte_member_parameters"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_member_parameters/"
description: "rte_member_parameters"
---

<p>rte_member_parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_member.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name enum rte_member_setsum_type type uint8_t is_cache uint32_t num_keys uint32_t key_len uint32_t num_set float false_positive_rate uint32_t prim_hash_seed uint32_t sec_hash_seed float error_rate float sample_rate uint32_t top_k uint32_t extra_flag int socket_id</p><h2>Detailed Description</h2>
<p>Parameters used when create the set summary table. Currently user can specify two types of setsummary: HT based and vBF. For HT based, user can specify cache or non-cache mode. Here is a table to describe some differences</p>
<p>Definition at line <b>186</b> of file <b>rte_member.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Name of the hash.</p>
<p>Definition at line <b>187</b> of file <b>rte_member.h</b>.</p> <h3>enum <b>rte_member_setsum_type</b> type</h3>
<p>User to specify the type of the setsummary from one of <b>rte_member_setsum_type</b>.</p>

<p>HT based setsummary is implemented like a hash table. User should use this type when there are many sets.</p>

<p>vBF setsummary is a vector of bloom filters. It is used when number of sets is not big (less than 32 for current implementation).</p>
<p>Definition at line <b>199</b> of file <b>rte_member.h</b>.</p> <h3>uint8_t is_cache</h3>
<p>is_cache is only used for HT based setsummary.</p>

<p>If it is HT based setsummary, user to specify the subtype or mode of the setsummary. It could be cache, or non-cache mode. Set is_cache to be 1 if to use as cache mode.</p>

<p>For cache mode, keys can be evicted out of the HT setsummary. Keys with the same signature and map to the same bucket will overwrite each other in the setsummary table. This mode is useful for the case that the set-summary only needs to keep record of the recently inserted keys. Both false-negative and false-positive could happen.</p>

<p>For non-cache mode, keys cannot be evicted out of the cache. So for this mode the setsummary will become full eventually. Keys with the same signature but map to the same bucket will still occupy multiple entries. This mode does not give false-negative result.</p>
<p>Definition at line <b>220</b> of file <b>rte_member.h</b>.</p> <h3>uint32_t num_keys</h3>
<p>For HT setsummary, num_keys equals to the number of entries of the table. When the number of keys inserted in the HT setsummary approaches this number, eviction could happen. For cache mode, keys could be evicted out of the table. For non-cache mode, keys will be evicted to other buckets like cuckoo hash. The table will also likely to become full before the number of inserted keys equal to the total number of entries.</p>

<p>For vBF, num_keys equal to the expected number of keys that will be inserted into the vBF. The implementation assumes the keys are evenly distributed to each BF in vBF. This is used to calculate the number of bits we need for each BF. User does not specify the size of each BF directly because the optimal size depends on the num_keys and false positive rate.</p>
<p>Definition at line <b>238</b> of file <b>rte_member.h</b>.</p> <h3>uint32_t key_len</h3>
<p>The length of key is used for hash calculation. Since key is not stored in set-summary, large key does not require more memory space.</p>
<p>Definition at line <b>244</b> of file <b>rte_member.h</b>.</p> <h3>uint32_t num_set</h3>
<p>num_set is only used for vBF, but not used for HT setsummary.</p>

<p>num_set is equal to the number of BFs in vBF. For current implementation, it only supports 1,2,4,8,16,32 BFs in one vBF set summary. If other number of sets are needed, for example 5, the user should allocate the minimum available value that larger than 5, which is 8.</p>
<p>Definition at line <b>255</b> of file <b>rte_member.h</b>.</p> <h3>float false_positive_rate</h3>
<p>false_positive_rate is only used for vBF, but not used for HT setsummary.</p>

<p>For vBF, false_positive_rate is the user-defined false positive rate given expected number of inserted keys (num_keys). It is used to calculate the total number of bits for each BF, and the number of hash values used during lookup and insertion. For details please refer to vBF implementation and membership library documentation.</p>

<p>For HT, This parameter is not directly set by users. HT setsummary's false positive rate is in the order of: false_pos = (1/bucket_count)*(1/2^16), since we use 16-bit signature. This is because two keys needs to map to same bucket and same signature to have a collision (false positive). bucket_count is equal to number of entries (num_keys) divided by entry count per bucket (RTE_MEMBER_BUCKET_ENTRIES). Thus, the false_positive_rate is not directly set by users for HT mode.</p>
<p>Definition at line <b>276</b> of file <b>rte_member.h</b>.</p> <h3>uint32_t prim_hash_seed</h3>
<p>We use two seeds to calculate two independent hashes for each key.</p>

<p>For HT type, one hash is used as signature, and the other is used for bucket location. For vBF type, these two hashes and their combinations are used as hash locations to index the bit array. For Sketch type, these seeds are not used.</p>
<p>Definition at line <b>287</b> of file <b>rte_member.h</b>.</p> <h3>uint32_t sec_hash_seed</h3>
<p>The secondary seed should be a different value from the primary seed.</p>
<p>Definition at line <b>292</b> of file <b>rte_member.h</b>.</p> <h3>float error_rate</h3>
<p>For count(min) sketch data structure, error rate defines the accuracy required by the user. Higher accuracy leads to more memory usage, but the flow size is estimated more accurately.</p>
<p>Definition at line <b>299</b> of file <b>rte_member.h</b>.</p> <h3>float sample_rate</h3>
<p>Sampling rate means the internal sample rate of the rows of the count min sketches. Lower sampling rate can reduce CPU overhead, but the data structure will require more time to converge statistically.</p>
<p>Definition at line <b>306</b> of file <b>rte_member.h</b>.</p> <h3>uint32_t top_k</h3>
<p>How many top heavy hitter to be reported. The library will internally keep the keys of heavy hitters for final report.</p>
<p>Definition at line <b>312</b> of file <b>rte_member.h</b>.</p> <h3>uint32_t extra_flag</h3>
<p>Extra flags that may passed in by user</p>
<p>Definition at line <b>317</b> of file <b>rte_member.h</b>.</p> <h3>int socket_id</h3>
<p>NUMA Socket ID for memory.</p>
<p>Definition at line <b>319</b> of file <b>rte_member.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
