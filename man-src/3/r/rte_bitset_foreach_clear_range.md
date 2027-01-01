---
title: "RTE_BITSET_FOREACH_CLEAR_RANGE(3)"
name: "rte_bitset_foreach_clear_range"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bitset_foreach_clear_range/"
description: "rte_bitset.h"
---

<p>rte_bitset.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;limits.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;stddef.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_memcpy.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_BITSET_WORD_SIZE (sizeof(uint64_t))
#define RTE_BITSET_WORD_BITS (RTE_BITSET_WORD_SIZE * CHAR_BIT)
#define RTE_BITSET_NUM_WORDS(size)
#define RTE_BITSET_SIZE(size)
#define RTE_BITSET_DECLARE(name, size)
#define RTE_BITSET_FOREACH_SET(var, bitset, size)
#define RTE_BITSET_FOREACH_CLEAR(var, bitset, size)
#define RTE_BITSET_FOREACH_SET_RANGE(var, bitset, size, start_bit, len)
#define RTE_BITSET_FOREACH_CLEAR_RANGE(var, bitset, size, start_bit, len)</code></pre><h3>Functions</h3><pre><code>static __rte_experimental void rte_bitset_init (uint64_t *bitset, size_t size)
static __rte_experimental bool rte_bitset_test (const uint64_t *bitset, size_t bit_num)
static __rte_experimental void rte_bitset_set (uint64_t *bitset, size_t bit_num)
static __rte_experimental void rte_bitset_clear (uint64_t *bitset, size_t bit_num)
static __rte_experimental void rte_bitset_assign (uint64_t *bitset, size_t bit_num, bool bit_value)
static __rte_experimental void rte_bitset_flip (uint64_t *bitset, size_t bit_num)
static __rte_experimental bool rte_bitset_atomic_test (const uint64_t *bitset, size_t bit_num, int memory_order)
static __rte_experimental void rte_bitset_atomic_set (uint64_t *bitset, size_t bit_num, int memory_order)
static __rte_experimental void rte_bitset_atomic_clear (uint64_t *bitset, size_t bit_num, int memory_order)
static __rte_experimental void rte_bitset_atomic_assign (uint64_t *bitset, size_t bit_num, bool bit_value, int memory_order)
static __rte_experimental void rte_bitset_atomic_flip (uint64_t *bitset, size_t bit_num, int memory_order)
static __rte_experimental void rte_bitset_set_all (uint64_t *bitset, size_t size)
static __rte_experimental void rte_bitset_clear_all (uint64_t *bitset, size_t size)
static __rte_experimental size_t rte_bitset_count_set (const uint64_t *bitset, size_t size)
static __rte_experimental size_t rte_bitset_count_clear (const uint64_t *bitset, size_t size)
static __rte_experimental ssize_t rte_bitset_find_first_set (const uint64_t *bitset, size_t size)
static __rte_experimental ssize_t rte_bitset_find_set (const uint64_t *bitset, size_t size, size_t start_bit, size_t len)
static __rte_experimental ssize_t rte_bitset_find_set_wrap (const uint64_t *bitset, size_t size, size_t start_bit, size_t len)
static __rte_experimental ssize_t rte_bitset_find_first_clear (const uint64_t *bitset, size_t size)
static __rte_experimental ssize_t rte_bitset_find_clear (const uint64_t *bitset, size_t size, size_t start_bit, size_t len)
static __rte_experimental ssize_t rte_bitset_find_clear_wrap (const uint64_t *bitset, size_t size, size_t start_bit, size_t len)
static __rte_experimental void rte_bitset_copy (uint64_t *__rte_restrict dst_bitset, const uint64_t *__rte_restrict src_bitset, size_t size)
static __rte_experimental void rte_bitset_or (uint64_t *dst_bitset, const uint64_t *src_bitset0, const uint64_t *src_bitset1, size_t size)
static __rte_experimental void rte_bitset_and (uint64_t *dst_bitset, const uint64_t *src_bitset0, const uint64_t *src_bitset1, size_t size)
static __rte_experimental void rte_bitset_xor (uint64_t *dst_bitset, const uint64_t *src_bitset0, const uint64_t *src_bitset1, size_t size)
static __rte_experimental void rte_bitset_complement (uint64_t *dst_bitset, const uint64_t *src_bitset, size_t size)
static __rte_experimental void rte_bitset_shift_left (uint64_t *dst_bitset, const uint64_t *src_bitset, size_t size, size_t shift_bits)
static __rte_experimental void rte_bitset_shift_right (uint64_t *dst_bitset, const uint64_t *src_bitset, size_t size, size_t shift_bits)
static __rte_experimental bool rte_bitset_equal (const uint64_t *bitset_a, const uint64_t *bitset_b, size_t size)
__rte_experimental ssize_t rte_bitset_to_str (const uint64_t *bitset, size_t size, char *buf, size_t capacity)</code></pre><h2>Detailed Description</h2>
<p>RTE Bitset</p>

<p>This file provides functions and macros for querying and manipulating sets of bits kept in arrays of uint64_t-sized elements.</p>

<p>The bits in a bitset are numbered from 0 to size - 1, with the lowest index being the least significant bit.</p>

<p>The bitset array must be properly aligned.</p>

<p>For optimal performance, the size parameter, required by many of the API's functions, should be a compile-time constant.</p>

<p>For large bitsets, the <b>rte_bitmap.h</b> API may be more appropriate.</p>

<p><b>Warning</b></p>
<p>All functions modifying a bitset may overwrite any unused bits of the last word. Such unused bits are ignored by all functions reading bits.</p>
<p>Definition in file <b>rte_bitset.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_BITSET_WORD_SIZE (sizeof(uint64_t))</h3>
<p>The size (in bytes) of each element in the array used to represent a bitset.</p>
<p>Definition at line <b>53</b> of file <b>rte_bitset.h</b>.</p> <h3>#define RTE_BITSET_WORD_BITS (<b>RTE_BITSET_WORD_SIZE</b> * CHAR_BIT)</h3>
<p>The size (in bits) of each element in the array used to represent a bitset.</p>
<p>Definition at line <b>59</b> of file <b>rte_bitset.h</b>.</p> <h3>#define RTE_BITSET_NUM_WORDS( size)</h3>
<p><b>Value:</b></p>
<pre>    ((size + RTE_BITSET_WORD_BITS - 1) / RTE_BITSET_WORD_BITS)</pre>

<p>Computes the number of words required to store size bits.</p>
<p>Definition at line <b>64</b> of file <b>rte_bitset.h</b>.</p> <h3>#define RTE_BITSET_SIZE( size)</h3>
<p><b>Value:</b></p>
<pre>    ((size_t)(RTE_BITSET_NUM_WORDS(size) * RTE_BITSET_WORD_SIZE))</pre>

<p>Computes the amount of memory (in bytes) required to fit a bitset holding size bits.</p>
<p>Definition at line <b>71</b> of file <b>rte_bitset.h</b>.</p> <h3>#define RTE_BITSET_DECLARE( name, size)</h3>
<p><b>Value:</b></p>
<pre>    uint64_t name[RTE_BITSET_NUM_WORDS(size)]</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Declare a bitset.</p>

<p>Declare (e.g., as a struct field) or define (e.g., as a stack variable) a bitset of the specified size.</p>

<p><b>Parameters</b></p>
<p><i>size</i> The number of bits the bitset must be able to represent. Must be a compile-time constant.
<br/>
<i>name</i> The field or variable name of the resulting definition.</p>
<p>Definition at line <b>104</b> of file <b>rte_bitset.h</b>.</p> <h3>#define RTE_BITSET_FOREACH_SET( var, bitset, size)</h3>
<p><b>Value:</b></p>
<pre>    __RTE_BITSET_FOREACH(var, bitset, size, 0, size, 0)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Iterate over all bits set.</p>

<p>This macro iterates over all bits set (i.e., all ones) in the bitset, in the forward direction (i.e., starting with the least significant '1').</p>

<p><b>Parameters</b></p>
<p><i>var</i> An iterator variable of type ssize_t. For each successive iteration, this variable will hold the bit index of a set bit.
<br/>
<i>bitset</i> A const uint64_t * pointer to the bitset array.
<br/>
<i>size</i> The size of the bitset (in bits).</p>
<p>Definition at line <b>135</b> of file <b>rte_bitset.h</b>.</p> <h3>#define RTE_BITSET_FOREACH_CLEAR( var, bitset, size)</h3>
<p><b>Value:</b></p>
<pre>    __RTE_BITSET_FOREACH(var, bitset, size, 0, size, __RTE_BITSET_FIND_FLAG_FIND_CLEAR)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Iterate over all bits cleared.</p>

<p>This macro iterates over all bits cleared in the bitset, in the forward direction (i.e., starting with the lowest-indexed set bit).</p>

<p><b>Parameters</b></p>
<p><i>var</i> An iterator variable of type ssize_t. For each successive iteration, this variable will hold the bit index of a cleared bit.
<br/>
<i>bitset</i> A const uint64_t * pointer to the bitset array.
<br/>
<i>size</i> The size of the bitset (in bits).</p>
<p>Definition at line <b>155</b> of file <b>rte_bitset.h</b>.</p> <h3>#define RTE_BITSET_FOREACH_SET_RANGE( var, bitset, size, start_bit, len)</h3>
<p><b>Value:</b></p>
<pre>    __RTE_BITSET_FOREACH(var, bitset, size, start_bit, len, 0)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Iterate over all bits set within a range.</p>

<p>This macro iterates over all bits set (i.e., all ones) in the specified range, in the forward direction (i.e., starting with the least significant '1').</p>

<p><b>Parameters</b></p>
<p><i>var</i> An iterator variable of type ssize_t. For each successive iteration, this variable will hold the bit index of a set bit.
<br/>
<i>bitset</i> A const uint64_t * pointer to the bitset array.
<br/>
<i>size</i> The size of the bitset (in bits).
<br/>
<i>start_bit</i> The index of the first bit to check. Must be less than size.
<br/>
<i>len</i> The length (in bits) of the range. start_bit + len must be less than or equal to size.</p>
<p>Definition at line <b>181</b> of file <b>rte_bitset.h</b>.</p> <h3>#define RTE_BITSET_FOREACH_CLEAR_RANGE( var, bitset, size, start_bit, len)</h3>
<p><b>Value:</b></p>
<pre>    __RTE_BITSET_FOREACH(var, bitset, size, start_bit, len, __RTE_BITSET_FIND_FLAG_FIND_CLEAR)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Iterate over all cleared bits within a range.</p>

<p>This macro iterates over all bits cleared (i.e., all zeroes) in the specified range, in the forward direction (i.e., starting with the least significant '0').</p>

<p><b>Parameters</b></p>
<p><i>var</i> An iterator variable of type ssize_t. For each successive iteration, this variable will hold the bit index of a set bit.
<br/>
<i>bitset</i> A const uint64_t * pointer to the bitset array.
<br/>
<i>size</i> The size of the bitset (in bits).
<br/>
<i>start_bit</i> The index of the first bit to check. Must be less than size.
<br/>
<i>len</i> The length (in bits) of the range. start_bit + len must be less than or equal to size.</p>
<p>Definition at line <b>207</b> of file <b>rte_bitset.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental void rte_bitset_init (uint64_t * bitset, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Initializes a bitset.</p>

<p>All bits are cleared.</p>

<p>In case all words in the bitset array are already set to zero by other means (e.g., at the time of memory allocation), this function need not be called.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of bitset 64-bit words.
<br/>
<i>size</i> The size of the bitset (in bits).</p>
<p>Definition at line <b>236</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental bool rte_bitset_test (const uint64_t * bitset, size_t bit_num) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Test if a bit is set.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> Index of the bit to test. Index 0 is the least significant bit.</p>
<p><b>Returns</b></p>
<p>Returns true if the bit is '1', and false if the bit is '0'.</p>
<p>Definition at line <b>256</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_set (uint64_t * bitset, size_t bit_num) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Set a bit in the bitset.</p>

<p>Bits are numbered from 0 to (size - 1) (inclusive).</p>

<p>The operation is not guaranteed to be atomic.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> The index of the bit to be set.</p>
<p>Definition at line <b>284</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_clear (uint64_t * bitset, size_t bit_num) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Clear a bit in the bitset.</p>

<p>Bits are numbered 0 to (size - 1) (inclusive).</p>

<p>The operation is not guaranteed to be atomic.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> The index of the bit to be cleared.</p>
<p>Definition at line <b>312</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_assign (uint64_t * bitset, size_t bit_num, bool bit_value) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Set or clear a bit in the bitset.</p>

<p>Bits are numbered 0 to (size - 1) (inclusive).</p>

<p>The operation is not guaranteed to be atomic.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> The index of the bit to be set or cleared.
<br/>
<i>bit_value</i> Control if the bit should be set or cleared.</p>
<p>Definition at line <b>342</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_flip (uint64_t * bitset, size_t bit_num) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Change the value of a bit in the bitset.</p>

<p>Bits are numbered 0 to (size - 1) (inclusive).</p>

<p>The operation is not guaranteed to be atomic.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> The index of the bit to be flipped.</p>
<p>Definition at line <b>371</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental bool rte_bitset_atomic_test (const uint64_t * bitset, size_t bit_num, int memory_order) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically test if a bit is set.</p>

<p>Atomically test if a bit in a bitset is set with the specified memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> Index of the bit to test. Index 0 is the least significant bit.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p><b>Returns</b></p>
<p>Returns true if the bit is '1', and false if the bit is '0'.</p>
<p>Definition at line <b>402</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_atomic_set (uint64_t * bitset, size_t bit_num, int memory_order) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically set a bit in the bitset.</p>

<p>Set a bit in a bitset as an atomic operation, with the specified memory ordering.</p>

<p><b>rte_bitset_atomic_set()</b> is multi-thread safe, provided all threads acting in parallel on the same bitset does so through rte_bitset_atomic_*() functions.</p>

<p>Bits are numbered from 0 to (size - 1) (inclusive).</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> The index of the bit to be set.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p>Definition at line <b>438</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_atomic_clear (uint64_t * bitset, size_t bit_num, int memory_order) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically clear a bit in the bitset.</p>

<p>Clear a bit in a bitset as an atomic operation, with the specified memory ordering.</p>

<p><b>rte_bitset_atomic_clear()</b> is multi-thread safe, provided all threads acting in parallel on the same bitset does so through rte_bitset_atomic_*() functions.</p>

<p>Bits are numbered from 0 to (size - 1) (inclusive).</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> The index of the bit to be cleared.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p>Definition at line <b>474</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_atomic_assign (uint64_t * bitset, size_t bit_num, bool bit_value, int memory_order) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically set or clear a bit in the bitset.</p>

<p>Assign a value to a bit in a bitset as an atomic operation, with the specified memory ordering.</p>

<p><b>rte_bitset_atomic_assign()</b> is multi-thread safe, provided all threads acting in parallel on the same bitset does so through rte_bitset_atomic_*() functions.</p>

<p>Bits are numbered from 0 to (size - 1) (inclusive).</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> The index of the bit to be set or cleared.
<br/>
<i>bit_value</i> Control if the bit should be set or cleared.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p>Definition at line <b>512</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_atomic_flip (uint64_t * bitset, size_t bit_num, int memory_order) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically change the value of a bit in the bitset.</p>

<p>Flip a bit in a bitset as an atomic operation, with the specified memory ordering.</p>

<p><b>rte_bitset_atomic_flip()</b> is multi-thread safe, provided all threads acting in parallel on the same bitset does so through rte_bitset_atomic_*() functions.</p>

<p>Bits are numbered from 0 to (size - 1) (inclusive).</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>bit_num</i> The index of the bit to be flipped.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p>Definition at line <b>549</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_set_all (uint64_t * bitset, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Set all bits in the bitset.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).</p>
<p>Definition at line <b>574</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_clear_all (uint64_t * bitset, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Clear all bits in the bitset.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).</p>
<p>Definition at line <b>592</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental size_t rte_bitset_count_set (const uint64_t * bitset, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Count all set bits (also known as the <i>weight</i>).</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).</p>
<p><b>Returns</b></p>
<p>Returns the number of '1' bits in the bitset.</p>
<p>Definition at line <b>618</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental size_t rte_bitset_count_clear (const uint64_t * bitset, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Count all cleared bits.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).</p>
<p><b>Returns</b></p>
<p>Returns the number of '0' bits in the bitset.</p>
<p>Definition at line <b>650</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental ssize_t rte_bitset_find_first_set (const uint64_t * bitset, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Find first bit set.</p>

<p>Scans the bitset in the forward direction (i.e., starting at the least significant bit), and returns the index of the first '1'.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).</p>
<p><b>Returns</b></p>
<p>Returns the index of the least significant '1', or -1 if all bits are '0'.</p>
<p>Definition at line <b>767</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental ssize_t rte_bitset_find_set (const uint64_t * bitset, size_t size, size_t start_bit, size_t len) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Find first bit set at offset.</p>

<p>Scans the bitset in the forward direction (i.e., starting at the least significant bit), starting at an offset start_bit into the bitset, and returns the index of the first '1' encountered.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).
<br/>
<i>start_bit</i> The index of the first bit to check. Must be less than size.
<br/>
<i>len</i> The number of bits to scan. start_bit + len must be less than or equal to size.</p>
<p><b>Returns</b></p>
<p>Returns the index of the least significant '1', or -1 if all bits are '0'.</p>
<p>Definition at line <b>803</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental ssize_t rte_bitset_find_set_wrap (const uint64_t * bitset, size_t size, size_t start_bit, size_t len) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Find first bit set at offset, with wrap-around.</p>

<p>Scans the bitset in the forward direction (i.e., starting at the least significant bit), starting at an offset start_bit into the bitset. If no '1' is encountered before the end of the bitset, the search will continue at index 0.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).
<br/>
<i>start_bit</i> The index of the first bit to check. Must be less than size.
<br/>
<i>len</i> The number of bits to scan. start_bit + len must be less than or equal to size.</p>
<p><b>Returns</b></p>
<p>Returns the index of the least significant '1', or -1 if all bits are '0'.</p>
<p>Definition at line <b>842</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental ssize_t rte_bitset_find_first_clear (const uint64_t * bitset, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Find first cleared bit.</p>

<p>Scans the bitset in the forward direction (i.e., starting at the least significant bit), and returns the index of the first '0'.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).</p>
<p><b>Returns</b></p>
<p>Returns the index of the least significant '0', or -1 if all bits are '1'.</p>
<p>Definition at line <b>874</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental ssize_t rte_bitset_find_clear (const uint64_t * bitset, size_t size, size_t start_bit, size_t len) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Find first cleared bit at offset.</p>

<p>Scans the bitset in the forward direction (i.e., starting at the least significant bit), starting at an offset start_bit into the bitset, and returns the index of the first '0' encountered.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).
<br/>
<i>start_bit</i> The index of the first bit to check. Must be less than size.
<br/>
<i>len</i> The number of bits to scan. start_bit + len must be less than or equal to size.</p>
<p><b>Returns</b></p>
<p>Returns the index of the least significant '0', or -1 if all bits are '1'.</p>
<p>Definition at line <b>910</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental ssize_t rte_bitset_find_clear_wrap (const uint64_t * bitset, size_t size, size_t start_bit, size_t len) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Find first cleared bit at offset, with wrap-around.</p>

<p>Scans the bitset in the forward direction (i.e., starting at the least significant bit), starting at an offset start_bit into the bitset. If no '0' is encountered before the end of the bitset, the search will continue at index 0.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitset (in bits).
<br/>
<i>start_bit</i> The index of the first bit to check. Must be less than size.
<br/>
<i>len</i> The number of bits to scan. start_bit + len must be less than or equal to size.</p>
<p><b>Returns</b></p>
<p>Returns the index of the least significant '0', or -1 if all bits are '1'.</p>
<p>Definition at line <b>949</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_copy (uint64_t *<b>__rte_restrict</b> dst_bitset, const uint64_t *<b>__rte_restrict</b> src_bitset, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Copy bitset.</p>

<p>Copy the bits of the src_bitset to the dst_bitset.</p>

<p>The bitsets may not overlap and must be of equal size.</p>

<p><b>Parameters</b></p>
<p><i>dst_bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>src_bitset</i> A pointer to the array of words making up the bitset.
<br/>
<i>size</i> The size of the bitsets (in bits).</p>
<p>Definition at line <b>982</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_or (uint64_t * dst_bitset, const uint64_t * src_bitset0, const uint64_t * src_bitset1, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Bitwise or two bitsets.</p>

<p>Perform a bitwise OR operation on all bits in the two equal-size bitsets src_bitset0 and src_bitset1, and store the results in dst_bitset.</p>

<p><b>Parameters</b></p>
<p><i>dst_bitset</i> A pointer to the destination bitset.
<br/>
<i>src_bitset0</i> A pointer to the first source bitset.
<br/>
<i>src_bitset1</i> A pointer to the second source bitset.
<br/>
<i>size</i> The size of the bitsets (in bits).</p>
<p>Definition at line <b>1009</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_and (uint64_t * dst_bitset, const uint64_t * src_bitset0, const uint64_t * src_bitset1, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Bitwise and two bitsets.</p>

<p>Perform a bitwise AND operation on all bits in the two equal-size bitsets src_bitset0 and src_bitset1, and store the result in dst_bitset.</p>

<p><b>Parameters</b></p>
<p><i>dst_bitset</i> A pointer to the destination bitset.
<br/>
<i>src_bitset0</i> A pointer to the first source bitset.
<br/>
<i>src_bitset1</i> A pointer to the second source bitset.
<br/>
<i>size</i> The size of the bitsets (in bits).</p>
<p>Definition at line <b>1039</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_xor (uint64_t * dst_bitset, const uint64_t * src_bitset0, const uint64_t * src_bitset1, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Bitwise xor two bitsets.</p>

<p>Perform a bitwise XOR operation on all bits in the two equal-size bitsets src_bitset0 and src_bitset1, and store the result in dst_bitset.</p>

<p><b>Parameters</b></p>
<p><i>dst_bitset</i> A pointer to the destination bitset.
<br/>
<i>src_bitset0</i> A pointer to the first source bitset.
<br/>
<i>src_bitset1</i> A pointer to the second source bitset.
<br/>
<i>size</i> The size of the bitsets (in bits).</p>
<p>Definition at line <b>1069</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_complement (uint64_t * dst_bitset, const uint64_t * src_bitset, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Compute the bitwise complement of a bitset.</p>

<p>Flip every bit in the src_bitset, and store the result in dst_bitset.</p>

<p><b>Parameters</b></p>
<p><i>dst_bitset</i> A pointer to the destination bitset.
<br/>
<i>src_bitset</i> A pointer to the source bitset.
<br/>
<i>size</i> The size of the bitsets (in bits).</p>
<p>Definition at line <b>1096</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_shift_left (uint64_t * dst_bitset, const uint64_t * src_bitset, size_t size, size_t shift_bits) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Shift bitset left.</p>

<p>Perform a logical shift left of (multiply) src_bitset, and store the result in dst_bitset.</p>

<p><b>Parameters</b></p>
<p><i>dst_bitset</i> A pointer to the destination bitset.
<br/>
<i>src_bitset</i> A pointer to the source bitset.
<br/>
<i>size</i> The size of the bitsets (in bits).
<br/>
<i>shift_bits</i> The number of bits to shift the bitset.</p>
<p>Definition at line <b>1124</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental void rte_bitset_shift_right (uint64_t * dst_bitset, const uint64_t * src_bitset, size_t size, size_t shift_bits) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Shift bitset right.</p>

<p>Perform a logical shift right of (divide) src_bitset, and store the result in dst_bitset.</p>

<p><b>Parameters</b></p>
<p><i>dst_bitset</i> A pointer to the destination bitset.
<br/>
<i>src_bitset</i> A pointer to the source bitset.
<br/>
<i>size</i> The size of the bitsets (in bits).
<br/>
<i>shift_bits</i> The number of bits to shift the bitset.</p>
<p>Definition at line <b>1169</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental bool rte_bitset_equal (const uint64_t * bitset_a, const uint64_t * bitset_b, size_t size) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Compare two bitsets.</p>

<p>Compare two bitsets for equality.</p>

<p><b>Parameters</b></p>
<p><i>bitset_a</i> A pointer to the destination bitset.
<br/>
<i>bitset_b</i> A pointer to the source bitset.
<br/>
<i>size</i> The size of the bitsets (in bits).</p>
<p>Definition at line <b>1222</b> of file <b>rte_bitset.h</b>.</p> <h3>__rte_experimental ssize_t rte_bitset_to_str (const uint64_t * bitset, size_t size, char * buf, size_t capacity)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Converts a bitset to a string.</p>

<p>This function prints a string representation of the bitstring to the supplied buffer.</p>

<p>Each bit is represented either by '0' or '1' in the output, with the first (left-most) character in the output being the most significant bit. The resulting string is NUL terminated.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the array of bitset 64-bit words.
<br/>
<i>size</i> The number of bits the bitset represent.
<br/>
<i>buf</i> A buffer to hold the output.
<br/>
<i>capacity</i> The size of the buffer. Must be size + 1 or larger.</p>
<p><b>Returns</b></p>
<p>Returns the number of bytes written (i.e., size + 1), or -EINVAL in case the buffer capacity was too small.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
