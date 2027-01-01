---
title: "RTE_MEMBER_SKETCH_ALWAYS_BOUNDED(3)"
name: "rte_member_sketch_always_bounded"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_member_sketch_always_bounded/"
description: "rte_member.h"
---

<p>rte_member.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;inttypes.h&gt;
#include &lt;rte_common.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_member_parameters</p><h3>Macros</h3><pre><code>#define RTE_MEMBER_NO_MATCH 0
#define RTE_MEMBER_ENTRIES_MAX (1 &lt;&lt; 30)
#define RTE_MEMBER_LOOKUP_BULK_MAX 64
#define RTE_MEMBER_BUCKET_ENTRIES 16
#define RTE_MEMBER_NAMESIZE 32
#define RTE_RAND_MAX ~0LLU
#define RTE_MEMBER_SKETCH_ALWAYS_BOUNDED 0x01
#define RTE_MEMBER_SKETCH_COUNT_BYTE 0x02</code></pre><h3>Typedefs</h3><pre><code>typedef uint16_t member_set_t</code></pre><h3>Enumerations</h3><p>enum rte_member_setsum_type { RTE_MEMBER_TYPE_HT = 0, RTE_MEMBER_TYPE_VBF, RTE_MEMBER_TYPE_SKETCH, RTE_MEMBER_NUM_TYPE }</p><h3>Functions</h3><pre><code>struct rte_member_setsum * rte_member_find_existing (const char *name)
void rte_member_free (struct rte_member_setsum *setsum)
struct rte_member_setsum * rte_member_create (const struct rte_member_parameters *params) __rte_malloc __rte_dealloc(rte_member_free
struct rte_member_setsum int rte_member_lookup (const struct rte_member_setsum *setsum, const void *key, member_set_t *set_id)
int rte_member_lookup_bulk (const struct rte_member_setsum *setsum, const void **keys, uint32_t num_keys, member_set_t *set_ids)
int rte_member_lookup_multi (const struct rte_member_setsum *setsum, const void *key, uint32_t max_match_per_key, member_set_t *set_id)
int rte_member_lookup_multi_bulk (const struct rte_member_setsum *setsum, const void **keys, uint32_t num_keys, uint32_t max_match_per_key, uint32_t *match_count, member_set_t *set_ids)
int rte_member_add (const struct rte_member_setsum *setsum, const void *key, member_set_t set_id)
int rte_member_add_byte_count (const struct rte_member_setsum *setsum, const void *key, uint32_t byte_count)
int rte_member_query_count (const struct rte_member_setsum *setsum, const void *key, uint64_t *count)
int rte_member_report_heavyhitter (const struct rte_member_setsum *setsum, void **keys, uint64_t *counts)
void rte_member_reset (const struct rte_member_setsum *setsum)
int rte_member_delete (const struct rte_member_setsum *setsum, const void *key, member_set_t set_id)</code></pre><h2>Detailed Description</h2>
<p>RTE Membership Library</p>

<p>The Membership Library is an extension and generalization of a traditional filter (for example Bloom Filter and cuckoo filter) structure that has multiple usages in a variety of workloads and applications. The library is used to test if a key belongs to certain sets. Two types of such &quot;set-summary&quot; structures are implemented: hash-table based (HT) and vector bloom filter (vBF). For HT setsummary, two subtypes or modes are available, cache and non-cache modes. The table below summarize some properties of the different implementations.</p>
<p>Definition in file <b>rte_member.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MEMBER_NO_MATCH 0</h3>
<p>Invalid set ID used to mean no match found.</p>
<p>Definition at line <b>66</b> of file <b>rte_member.h</b>.</p> <h3>#define RTE_MEMBER_ENTRIES_MAX (1 &lt;&lt; 30)</h3>
<p>Maximum size of hash table that can be created.</p>
<p>Definition at line <b>68</b> of file <b>rte_member.h</b>.</p> <h3>#define RTE_MEMBER_LOOKUP_BULK_MAX 64</h3>
<p>Maximum number of keys that can be searched as a bulk</p>
<p>Definition at line <b>70</b> of file <b>rte_member.h</b>.</p> <h3>#define RTE_MEMBER_BUCKET_ENTRIES 16</h3>
<p>Entry count per bucket in hash table based mode.</p>
<p>Definition at line <b>72</b> of file <b>rte_member.h</b>.</p> <h3>#define RTE_MEMBER_NAMESIZE 32</h3>
<p>Maximum number of characters in setsum name.</p>
<p>Definition at line <b>74</b> of file <b>rte_member.h</b>.</p> <h3>#define RTE_RAND_MAX ~0LLU</h3>
<p>Max value of the random number</p>
<p>Definition at line <b>76</b> of file <b>rte_member.h</b>.</p> <h3>#define RTE_MEMBER_SKETCH_ALWAYS_BOUNDED 0x01</h3>
<p>As packets skipped in the sampling-based algorithm, the accounting results accuracy is not guaranteed in the start stage. There should be a &quot;convergence time&quot; to achieve the accuracy after receiving enough packets. For sketch, use the flag if prefer always bounded mode, which only starts sampling after receiving enough packets to keep the results accuracy always bounded.</p>
<p>Definition at line <b>86</b> of file <b>rte_member.h</b>.</p> <h3>#define RTE_MEMBER_SKETCH_COUNT_BYTE 0x02</h3>
<p>For sketch, use the flag if to count packet size instead of packet count</p>
<p>Definition at line <b>88</b> of file <b>rte_member.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint16_t <b>member_set_t</b></h3>
<p>The set ID type that stored internally in hash table based set summary.</p>
<p>Definition at line <b>64</b> of file <b>rte_member.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_member_setsum_type</b></h3>
<p>Define different set summary types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MEMBER_TYPE_HT </i></b></dt> 
<dd>Hash table based set summary.</dd> 
<dt><b><i>RTE_MEMBER_TYPE_VBF </i></b></dt> 
<dd>Vector of bloom filters.</dd>
</dl>
<p>Definition at line <b>105</b> of file <b>rte_member.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_member_setsum * rte_member_find_existing (const char * name)</h3>
<p>Find an existing set-summary and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the set-summary.</p>
<p><b>Returns</b></p>
<p>Pointer to the set-summary or NULL if object not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - value not available for return</dd>
</dl> <h3>void rte_member_free (struct rte_member_setsum * setsum)</h3>
<p>De-allocate memory used by set-summary.</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer to the set summary. If setsum is NULL, no operation is performed.</p> <h3>struct rte_member_setsum * rte_member_create (const struct <b>rte_member_parameters</b> * params)</h3>
<p>Create set-summary (SS).</p>

<p><b>Parameters</b></p>
<p><i>params</i> Parameters to initialize the setsummary.</p>
<p><b>Returns</b></p>
<p>Return the pointer to the setsummary. Return value is NULL if the creation failed.</p> <h3>struct rte_member_setsum int rte_member_lookup (const struct rte_member_setsum * setsum, const void * key, <b>member_set_t</b> * set_id)</h3>
<p>Lookup key in set-summary (SS). Single key lookup and return as soon as the first match found</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer of a setsummary.
<br/>
<i>key</i> Pointer of the key to be looked up.
<br/>
<i>set_id</i> Output the set id matches the key.</p>
<p><b>Returns</b></p>
<p>Return 1 for found a match and 0 for not found a match.</p> <h3>int rte_member_lookup_bulk (const struct rte_member_setsum * setsum, const void ** keys, uint32_t num_keys, <b>member_set_t</b> * set_ids)</h3>
<p>Lookup bulk of keys in set-summary (SS). Each key lookup returns as soon as the first match found</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer of a setsummary.
<br/>
<i>keys</i> Pointer of the bulk of keys to be looked up.
<br/>
<i>num_keys</i> Number of keys that will be lookup.
<br/>
<i>set_ids</i> Output set ids for all the keys to this array. User should preallocate array that can contain all results, which size is the num_keys.</p>
<p><b>Returns</b></p>
<p>The number of keys that found a match.</p> <h3>int rte_member_lookup_multi (const struct rte_member_setsum * setsum, const void * key, uint32_t max_match_per_key, <b>member_set_t</b> * set_id)</h3>
<p>Lookup a key in set-summary (SS) for multiple matches. The key lookup will find all matched entries (multiple match). Note that for cache mode of HT, each key can have at most one match. This is because keys with same signature that maps to same bucket will overwrite each other. So multi-match lookup should be used for vBF and non-cache HT.</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer of a set-summary.
<br/>
<i>key</i> Pointer of the key that to be looked up.
<br/>
<i>max_match_per_key</i> User specified maximum number of matches for each key. The function returns as soon as this number of matches found for the key.
<br/>
<i>set_id</i> Output set ids for all the matches of the key. User needs to preallocate the array that can contain max_match_per_key number of results.</p>
<p><b>Returns</b></p>
<p>The number of matches that found for the key. For cache mode HT set-summary, the number should be at most 1.</p> <h3>int rte_member_lookup_multi_bulk (const struct rte_member_setsum * setsum, const void ** keys, uint32_t num_keys, uint32_t max_match_per_key, uint32_t * match_count, <b>member_set_t</b> * set_ids)</h3>
<p>Lookup a bulk of keys in set-summary (SS) for multiple matches each key. Each key lookup will find all matched entries (multiple match). Note that for cache mode HT, each key can have at most one match. So multi-match function is mainly used for vBF and non-cache mode HT.</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer of a setsummary.
<br/>
<i>keys</i> Pointer of the keys to be looked up.
<br/>
<i>num_keys</i> The number of keys that will be lookup.
<br/>
<i>max_match_per_key</i> The possible maximum number of matches for each key.
<br/>
<i>match_count</i> Output the number of matches for each key in an array.
<br/>
<i>set_ids</i> Return set ids for all the matches of all keys. Users pass in a preallocated 2D array with first dimension as key index and second dimension as match index. For example set_ids[bulk_size][max_match_per_key]</p>
<p><b>Returns</b></p>
<p>The number of keys that found one or more matches in the set-summary.</p> <h3>int rte_member_add (const struct rte_member_setsum * setsum, const void * key, <b>member_set_t</b> set_id)</h3>
<p>Insert key into set-summary (SS).</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer of a set-summary.
<br/>
<i>key</i> Pointer of the key to be added.
<br/>
<i>set_id</i> The set id associated with the key that needs to be added. Different mode supports different set_id ranges. 0 cannot be used as set_id since RTE_MEMBER_NO_MATCH by default is set as 0. For HT mode, the set_id has range as [1, 0x7FFF], MSB is reserved. For vBF mode the set id is limited by the num_set parameter when create the set-summary. For sketch mode, this id is ignored.</p>
<p><b>Returns</b></p>
<p>HT (cache mode) and vBF should never fail unless the set_id is not in the valid range. In such case -EINVAL is returned. For HT (non-cache mode) it could fail with -ENOSPC error code when table is full. For success it returns different values for different modes to provide extra information for users. Return 0 for HT (cache mode) if the add does not cause eviction, return 1 otherwise. Return 0 for non-cache mode if success, -ENOSPC for full, and 1 if cuckoo eviction happens. Always returns 0 for vBF mode and sketch.</p> <h3>int rte_member_add_byte_count (const struct rte_member_setsum * setsum, const void * key, uint32_t byte_count)</h3>
<p>Add the packet byte size into the sketch.</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer of a set-summary.
<br/>
<i>key</i> Pointer of the key to be added.
<br/>
<i>byte_count</i> Add the byte count of the packet into the sketch.</p>
<p><b>Returns</b></p>
<p>Return -EINVAL for invalid parameters, otherwise return 0.</p> <h3>int rte_member_query_count (const struct rte_member_setsum * setsum, const void * key, uint64_t * count)</h3>
<p>Query packet count for a certain flow-key.</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer of a set-summary.
<br/>
<i>key</i> Pointer of the key to be added.
<br/>
<i>count</i> The output packet count or byte count.</p>
<p><b>Returns</b></p>
<p>Return -EINVAL for invalid parameters.</p> <h3>int rte_member_report_heavyhitter (const struct rte_member_setsum * setsum, void ** keys, uint64_t * counts)</h3>
<p>Report heavyhitter flow-keys into set-summary (SS).</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer of a set-summary.
<br/>
<i>keys</i> Pointer of the output top-k key array.
<br/>
<i>counts</i> Pointer of the output packet count or byte count array of the top-k keys.</p>
<p><b>Returns</b></p>
<p>Return -EINVAL for invalid parameters. Return a positive integer indicate how many heavy hitters are reported.</p> <h3>void rte_member_reset (const struct rte_member_setsum * setsum)</h3>
<p>Reset the set-summary tables. E.g. reset bits to be 0 in BF, reset set_id in each entry to be RTE_MEMBER_NO_MATCH in HT based SS.</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer to the set-summary.</p> <h3>int rte_member_delete (const struct rte_member_setsum * setsum, const void * key, <b>member_set_t</b> set_id)</h3>
<p>Delete items from the set-summary. Note that vBF does not support deletion in current implementation. For vBF, error code of -EINVAL will be returned.</p>

<p><b>Parameters</b></p>
<p><i>setsum</i> Pointer to the set-summary.
<br/>
<i>key</i> Pointer of the key to be deleted.
<br/>
<i>set_id</i> For HT mode, we need both key and its corresponding set_id to properly delete the key. Without set_id, we may delete other keys with the same signature.</p>
<p><b>Returns</b></p>
<p>If no entry found to delete, an error code of -ENOENT could be returned.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
