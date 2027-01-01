---
title: "RTE_JHASH_GOLDEN_RATIO(3)"
name: "rte_jhash_golden_ratio"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_jhash_golden_ratio/"
description: "rte_jhash.h"
---

<p>rte_jhash.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;string.h&gt;
#include &lt;limits.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_log.h&gt;
#include &lt;rte_byteorder.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_JHASH_GOLDEN_RATIO 0xdeadbeef</code></pre><h3>Functions</h3><pre><code>static void rte_jhash_2hashes (const void *key, uint32_t length, uint32_t *pc, uint32_t *pb)
static void rte_jhash_32b_2hashes (const uint32_t *k, uint32_t length, uint32_t *pc, uint32_t *pb)
static uint32_t rte_jhash (const void *key, uint32_t length, uint32_t initval)
static uint32_t rte_jhash_32b (const uint32_t *k, uint32_t length, uint32_t initval)
static uint32_t rte_jhash_3words (uint32_t a, uint32_t b, uint32_t c, uint32_t initval)
static uint32_t rte_jhash_2words (uint32_t a, uint32_t b, uint32_t initval)
static uint32_t rte_jhash_1word (uint32_t a, uint32_t initval)</code></pre><h2>Detailed Description</h2>
<p>jhash functions.</p>
<p>Definition in file <b>rte_jhash.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_JHASH_GOLDEN_RATIO 0xdeadbeef</h3>
<p>The golden ratio: an arbitrary value.</p>
<p>Definition at line <b>68</b> of file <b>rte_jhash.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_jhash_2hashes (const void * key, uint32_t length, uint32_t * pc, uint32_t * pb) [inline], [static]</h3>
<p>Same as rte_jhash, but takes two seeds and return two uint32_ts. pc and pb must be non-null, and *pc and *pb must both be initialized with seeds. If you pass in (*pb)=0, the output (*pc) will be the same as the return value from rte_jhash.</p>

<p><b>Parameters</b></p>
<p><i>key</i> Key to calculate hash of.
<br/>
<i>length</i> Length of key in bytes.
<br/>
<i>pc</i> IN: seed OUT: primary hash value.
<br/>
<i>pb</i> IN: second seed OUT: secondary hash value.</p>
<p>Definition at line <b>236</b> of file <b>rte_jhash.h</b>.</p> <h3>void rte_jhash_32b_2hashes (const uint32_t * k, uint32_t length, uint32_t * pc, uint32_t * pb) [inline], [static]</h3>
<p>Same as rte_jhash_32b, but takes two seeds and return two uint32_ts. pc and pb must be non-null, and *pc and *pb must both be initialized with seeds. If you pass in (*pb)=0, the output (*pc) will be the same as the return value from rte_jhash_32b.</p>

<p><b>Parameters</b></p>
<p><i>k</i> Key to calculate hash of.
<br/>
<i>length</i> Length of key in units of 4 bytes.
<br/>
<i>pc</i> IN: seed OUT: primary hash value.
<br/>
<i>pb</i> IN: second seed OUT: secondary hash value.</p>
<p>Definition at line <b>257</b> of file <b>rte_jhash.h</b>.</p> <h3>uint32_t rte_jhash (const void * key, uint32_t length, uint32_t initval) [inline], [static]</h3>
<p>The most generic version, hashes an arbitrary sequence of bytes. No alignment or length assumptions are made about the input key. For keys not aligned to four byte boundaries or a multiple of four bytes in length, the memory region just after may be read (but not used in the computation). This may cross a page boundary.</p>

<p><b>Parameters</b></p>
<p><i>key</i> Key to calculate hash of.
<br/>
<i>length</i> Length of key in bytes.
<br/>
<i>initval</i> Initialising value of hash.</p>
<p><b>Returns</b></p>
<p>Calculated hash value.</p>
<p>Definition at line <b>280</b> of file <b>rte_jhash.h</b>.</p> <h3>uint32_t rte_jhash_32b (const uint32_t * k, uint32_t length, uint32_t initval) [inline], [static]</h3>
<p>A special optimized version that handles 1 or more of uint32_ts. The length parameter here is the number of uint32_ts in the key.</p>

<p><b>Parameters</b></p>
<p><i>k</i> Key to calculate hash of.
<br/>
<i>length</i> Length of key in units of 4 bytes.
<br/>
<i>initval</i> Initialising value of hash.</p>
<p><b>Returns</b></p>
<p>Calculated hash value.</p>
<p>Definition at line <b>303</b> of file <b>rte_jhash.h</b>.</p> <h3>uint32_t rte_jhash_3words (uint32_t a, uint32_t b, uint32_t c, uint32_t initval) [inline], [static]</h3>
<p>A special ultra-optimized versions that knows it is hashing exactly 3 words.</p>

<p><b>Parameters</b></p>
<p><i>a</i> First word to calculate hash of.
<br/>
<i>b</i> Second word to calculate hash of.
<br/>
<i>c</i> Third word to calculate hash of.
<br/>
<i>initval</i> Initialising value of hash.</p>
<p><b>Returns</b></p>
<p>Calculated hash value.</p>
<p>Definition at line <b>340</b> of file <b>rte_jhash.h</b>.</p> <h3>uint32_t rte_jhash_2words (uint32_t a, uint32_t b, uint32_t initval) [inline], [static]</h3>
<p>A special ultra-optimized versions that knows it is hashing exactly 2 words.</p>

<p><b>Parameters</b></p>
<p><i>a</i> First word to calculate hash of.
<br/>
<i>b</i> Second word to calculate hash of.
<br/>
<i>initval</i> Initialising value of hash.</p>
<p><b>Returns</b></p>
<p>Calculated hash value.</p>
<p>Definition at line <b>359</b> of file <b>rte_jhash.h</b>.</p> <h3>uint32_t rte_jhash_1word (uint32_t a, uint32_t initval) [inline], [static]</h3>
<p>A special ultra-optimized versions that knows it is hashing exactly 1 word.</p>

<p><b>Parameters</b></p>
<p><i>a</i> Word to calculate hash of.
<br/>
<i>initval</i> Initialising value of hash.</p>
<p><b>Returns</b></p>
<p>Calculated hash value.</p>
<p>Definition at line <b>376</b> of file <b>rte_jhash.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
