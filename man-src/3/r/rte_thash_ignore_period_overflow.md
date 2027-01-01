---
title: "RTE_THASH_IGNORE_PERIOD_OVERFLOW(3)"
name: "rte_thash_ignore_period_overflow"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_thash_ignore_period_overflow/"
description: "rte_thash.h"
---

<p>rte_thash.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_byteorder.h&gt;
#include &lt;rte_ip.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_thash_gfni.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ipv4_tuple struct rte_ipv6_tuple</p><h3>Macros</h3><pre><code>#define RTE_THASH_V4_L3_LEN
#define RTE_THASH_V4_L4_LEN ((sizeof(struct rte_ipv4_tuple)) / 4)
#define RTE_THASH_V6_L3_LEN
#define RTE_THASH_V6_L4_LEN ((sizeof(struct rte_ipv6_tuple)) / 4)
#define RTE_THASH_KEY_LEN_MAX 52
#define RTE_THASH_IGNORE_PERIOD_OVERFLOW 0x1
#define RTE_THASH_MINIMAL_SEQ 0x2</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_thash_check_tuple_t) (void *userdata, uint8_t *tuple)</code></pre><h3>Functions</h3><pre><code>static void rte_convert_rss_key (const uint32_t *orig, uint32_t *targ, int len)
static void rte_thash_load_v6_addrs (const struct rte_ipv6_hdr *orig, union rte_thash_tuple *targ)
static uint32_t rte_softrss (uint32_t *input_tuple, uint32_t input_len, const uint8_t *rss_key)
static uint32_t rte_softrss_be (uint32_t *input_tuple, uint32_t input_len, const uint8_t *rss_key)
int rte_thash_gfni_supported (void)
void rte_thash_complete_matrix (uint64_t *matrixes, const uint8_t *rss_key, int size)
struct rte_thash_ctx * rte_thash_init_ctx (const char *name, uint32_t key_len, uint32_t reta_sz, uint8_t *key, uint32_t flags)
struct rte_thash_ctx * rte_thash_find_existing (const char *name)
void rte_thash_free_ctx (struct rte_thash_ctx *ctx)
int rte_thash_add_helper (struct rte_thash_ctx *ctx, const char *name, uint32_t len, uint32_t offset)
struct rte_thash_subtuple_helper * rte_thash_get_helper (struct rte_thash_ctx *ctx, const char *name)
uint32_t rte_thash_get_complement (struct rte_thash_subtuple_helper *h, uint32_t hash, uint32_t desired_hash)
const uint8_t * rte_thash_get_key (struct rte_thash_ctx *ctx)
const uint64_t * rte_thash_get_gfni_matrices (struct rte_thash_ctx *ctx)
int rte_thash_adjust_tuple (struct rte_thash_ctx *ctx, struct rte_thash_subtuple_helper *h, uint8_t *tuple, unsigned int tuple_len, uint32_t desired_value, unsigned int attempts, rte_thash_check_tuple_t fn, void *userdata)
__rte_experimental int rte_thash_gen_key (uint8_t *key, size_t key_len, size_t reta_sz_log, uint32_t entropy_start, size_t entropy_sz)</code></pre><h2>Detailed Description</h2>
<p>Software implementation of the Toeplitz hash function used by RSS. Can be used either for packet distribution on single queue NIC or for simulating of RSS computation on specific NIC (for example after GRE header decapsulating)</p>
<p>Definition in file <b>rte_thash.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_THASH_V4_L3_LEN</h3>
<p><b>Value:</b></p>
<pre>            ((sizeof(struct rte_ipv4_tuple) -   \
            sizeof(((struct rte_ipv4_tuple *)0)-&gt;sctp_tag)) / 4)</pre>

<p>length in dwords of input tuple to calculate hash of ipv4 header only</p>
<p>Definition at line <b>37</b> of file <b>rte_thash.h</b>.</p> <h3>#define RTE_THASH_V4_L4_LEN ((sizeof(struct <b>rte_ipv4_tuple</b>)) / 4)</h3>
<p>length in dwords of input tuple to calculate hash of ipv4 header + transport header</p>
<p>Definition at line <b>45</b> of file <b>rte_thash.h</b>.</p> <h3>#define RTE_THASH_V6_L3_LEN</h3>
<p><b>Value:</b></p>
<pre>            ((sizeof(struct rte_ipv6_tuple) -       \
            sizeof(((struct rte_ipv6_tuple *)0)-&gt;sctp_tag)) / 4)</pre>

<p>length in dwords of input tuple to calculate hash of ipv6 header only</p>
<p>Definition at line <b>51</b> of file <b>rte_thash.h</b>.</p> <h3>#define RTE_THASH_V6_L4_LEN ((sizeof(struct <b>rte_ipv6_tuple</b>)) / 4)</h3>
<p>length in dwords of input tuple to calculate hash of ipv6 header + transport header</p>
<p>Definition at line <b>59</b> of file <b>rte_thash.h</b>.</p> <h3>#define RTE_THASH_KEY_LEN_MAX 52</h3>
<p>Longest RSS hash key currently supported</p>
<p>Definition at line <b>119</b> of file <b>rte_thash.h</b>.</p> <h3>#define RTE_THASH_IGNORE_PERIOD_OVERFLOW 0x1</h3>
<p>LFSR will ignore if generated m-sequence has more than 2^n -1 bits, where n is the logarithm of the RSS ReTa size.</p>
<p>Definition at line <b>273</b> of file <b>rte_thash.h</b>.</p> <h3>#define RTE_THASH_MINIMAL_SEQ 0x2</h3>
<p>Generate minimal required bit (equal to ReTa LSB) sequence into the hash_key</p>
<p>Definition at line <b>278</b> of file <b>rte_thash.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_thash_check_tuple_t) (void *userdata, uint8_t *tuple)</h3>
<p>Function prototype for the rte_thash_adjust_tuple to check if adjusted tuple could be used. Generally it is some kind of lookup function to check if adjusted tuple is already in use.</p>

<p><b>Parameters</b></p>
<p><i>userdata</i> Pointer to the userdata. It could be a pointer to the table with used tuples to search.
<br/>
<i>tuple</i> Pointer to the tuple to check</p>
<p><b>Returns</b></p>
<p>1 on success 0 otherwise</p>
<p>Definition at line <b>432</b> of file <b>rte_thash.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_convert_rss_key (const uint32_t * orig, uint32_t * targ, int len) [inline], [static]</h3>
<p>Prepare special converted key to use with <b>rte_softrss_be()</b></p>
<p><b>Parameters</b></p>
<p><i>orig</i> pointer to original RSS key
<br/>
<i>targ</i> pointer to target RSS key
<br/>
<i>len</i> RSS key length</p>
<p>Definition at line <b>133</b> of file <b>rte_thash.h</b>.</p> <h3>void rte_thash_load_v6_addrs (const struct rte_ipv6_hdr * orig, union rte_thash_tuple * targ) [inline], [static]</h3>
<p>Prepare and load IPv6 addresses (src and dst) into target tuple</p>
<p><b>Parameters</b></p>
<p><i>orig</i> Pointer to ipv6 header of the original packet
<br/>
<i>targ</i> Pointer to <b>rte_ipv6_tuple</b> structure</p>
<p>Definition at line <b>150</b> of file <b>rte_thash.h</b>.</p> <h3>uint32_t rte_softrss (uint32_t * input_tuple, uint32_t input_len, const uint8_t * rss_key) [inline], [static]</h3>
<p>Generic implementation. Can be used with original rss_key</p>
<p><b>Parameters</b></p>
<p><i>input_tuple</i> Pointer to input tuple
<br/>
<i>input_len</i> Length of input_tuple in 4-bytes chunks
<br/>
<i>rss_key</i> Pointer to RSS hash key.</p>
<p><b>Returns</b></p>
<p>Calculated hash value.</p>
<p>Definition at line <b>193</b> of file <b>rte_thash.h</b>.</p> <h3>uint32_t rte_softrss_be (uint32_t * input_tuple, uint32_t input_len, const uint8_t * rss_key) [inline], [static]</h3>
<p>Optimized implementation. If you want the calculated hash value matches NIC RSS value you have to use special converted key with <b>rte_convert_rss_key()</b> fn.</p>
<p><b>Parameters</b></p>
<p><i>input_tuple</i> Pointer to input tuple
<br/>
<i>input_len</i> Length of input_tuple in 4-bytes chunks
<br/>
<i>*rss_key</i> Pointer to RSS hash key.</p>
<p><b>Returns</b></p>
<p>Calculated hash value.</p>
<p>Definition at line <b>223</b> of file <b>rte_thash.h</b>.</p> <h3>int rte_thash_gfni_supported (void )</h3>
<p>Indicates if GFNI implementations of the Toeplitz hash are supported.</p>

<p><b>Returns</b></p>
<p>1 if GFNI is supported 0 otherwise</p> <h3>void rte_thash_complete_matrix (uint64_t * matrixes, const uint8_t * rss_key, int size)</h3>
<p>Converts Toeplitz hash key (RSS key) into matrixes required for GFNI implementation</p>

<p><b>Parameters</b></p>
<p><i>matrixes</i> pointer to the memory where matrices will be written. Note: the size of this memory must be equal to size * 8
<br/>
<i>rss_key</i> pointer to the Toeplitz hash key
<br/>
<i>size</i> Size of the rss_key in bytes.</p> <h3>struct rte_thash_ctx * rte_thash_init_ctx (const char * name, uint32_t key_len, uint32_t reta_sz, uint8_t * key, uint32_t flags)</h3>
<p>Create a new thash context.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Context name
<br/>
<i>key_len</i> Length of the toeplitz hash key
<br/>
<i>reta_sz</i> Logarithm of the NIC's Redirection Table (ReTa) size, i.e. number of the LSBs if the hash used to determine the reta entry.
<br/>
<i>key</i> Pointer to the key used to init an internal key state. Could be NULL, in this case internal key will be inited with random.
<br/>
<i>flags</i> Supported flags are: RTE_THASH_IGNORE_PERIOD_OVERFLOW RTE_THASH_MINIMAL_SEQ</p>
<p><b>Returns</b></p>
<p>A pointer to the created context on success NULL otherwise</p> <h3>struct rte_thash_ctx * rte_thash_find_existing (const char * name)</h3>
<p>Find an existing thash context and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the thash context</p>
<p><b>Returns</b></p>
<p>Pointer to the thash context or NULL if it was not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return.</dd>
</dl> <h3>void rte_thash_free_ctx (struct rte_thash_ctx * ctx)</h3>
<p>Free a thash context object</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> Thash context</p> <h3>int rte_thash_add_helper (struct rte_thash_ctx * ctx, const char * name, uint32_t len, uint32_t offset)</h3>
<p>Add a special properties to the toeplitz hash key inside a thash context. Creates an internal helper struct which has a complementary table to calculate toeplitz hash collisions. This function is not multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> Thash context
<br/>
<i>name</i> Name of the helper
<br/>
<i>len</i> Length in bits of the target subtuple Must be no shorter than reta_sz passed on <b>rte_thash_init_ctx()</b>.
<br/>
<i>offset</i> Offset in bits of the subtuple</p>
<p><b>Returns</b></p>
<p>0 on success negative on error</p> <h3>struct rte_thash_subtuple_helper * rte_thash_get_helper (struct rte_thash_ctx * ctx, const char * name)</h3>
<p>Find a helper in the context by the given name</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> Thash context
<br/>
<i>name</i> Name of the helper</p>
<p><b>Returns</b></p>
<p>Pointer to the thash helper or NULL if it was not found.</p> <h3>uint32_t rte_thash_get_complement (struct rte_thash_subtuple_helper * h, uint32_t hash, uint32_t desired_hash)</h3>
<p>Get a complementary value for the subtuple to produce a partial toeplitz hash collision. It must be XOR'ed with the subtuple to produce the hash value with the desired hash LSB's This function is multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Pointer to the helper struct
<br/>
<i>hash</i> Toeplitz hash value calculated for the given tuple
<br/>
<i>desired_hash</i> Desired hash value to find a collision for</p>
<p><b>Returns</b></p>
<p>A complementary value which must be xored with the corresponding subtuple</p> <h3>const uint8_t * rte_thash_get_key (struct rte_thash_ctx * ctx)</h3>
<p>Get a pointer to the toeplitz hash contained in the context. It changes after each addition of a helper. It should be installed to the NIC.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> Thash context</p>
<p><b>Returns</b></p>
<p>A pointer to the toeplitz hash key</p> <h3>const uint64_t * rte_thash_get_gfni_matrices (struct rte_thash_ctx * ctx)</h3>
<p>Get a pointer to the toeplitz hash matrices contained in the context. These matrices could be used with fast toeplitz hash implementation if CPU supports GFNI. Matrices changes after each addition of a helper.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> Thash context</p>
<p><b>Returns</b></p>
<p>A pointer to the toeplitz hash key matrices on success NULL if GFNI is not supported.</p> <h3>int rte_thash_adjust_tuple (struct rte_thash_ctx * ctx, struct rte_thash_subtuple_helper * h, uint8_t * tuple, unsigned int tuple_len, uint32_t desired_value, unsigned int attempts, <b>rte_thash_check_tuple_t</b> fn, void * userdata)</h3>
<p>Adjusts tuple in the way to make Toeplitz hash has desired least significant bits. This function is multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> Thash context
<br/>
<i>h</i> Pointer to the helper struct
<br/>
<i>tuple</i> Pointer to the tuple to be adjusted
<br/>
<i>tuple_len</i> Length of the tuple. Must be multiple of 4.
<br/>
<i>desired_value</i> Desired value of least significant bits of the hash
<br/>
<i>attempts</i> Number of attempts to adjust tuple with fn() calling
<br/>
<i>fn</i> Callback function to check adjusted tuple. Could be NULL
<br/>
<i>userdata</i> Pointer to the userdata to be passed to fn(). Could be NULL</p>
<p><b>Returns</b></p>
<p>0 on success negative otherwise</p> <h3>__rte_experimental int rte_thash_gen_key (uint8_t * key, size_t key_len, size_t reta_sz_log, uint32_t entropy_start, size_t entropy_sz)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Modify RSS hash key such that subtuple bits corresponding to entropy_sz bits starting from entropy_start will have the most even distribution with this key with a given ReTa size.</p>

<p><b>Parameters</b></p>
<p><i>key</i> Pointer to the RSS hash key.
<br/>
<i>key_len</i> Length of the key.
<br/>
<i>reta_sz_log</i> Log2 of the size of RSS redirection table, i.e. number of bits of the RSS hash value used to identify RSS ReTa entry.
<br/>
<i>entropy_start</i> Bit offset from the beginning of the tuple where user expects best distribution of the subtuple values.
<br/>
<i>entropy_sz</i> Size in bits of the part of subtuple.</p>
<p><b>Returns</b></p>
<p>0 on success negative otherwise</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
