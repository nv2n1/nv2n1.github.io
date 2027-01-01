---
title: "RTE_PTR_COMPRESS_BITS_NEEDED_FOR_POINTER_WITHIN_RANGE(3)"
name: "rte_ptr_compress_bits_needed_for_pointer_within_range"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ptr_compress_bits_needed_for_pointer_within_range/"
description: "rte_ptr_compress.h"
---

<p>rte_ptr_compress.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;inttypes.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_vect.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_PTR_COMPRESS_BITS_NEEDED_FOR_POINTER_WITHIN_RANGE(mem_length)
#define RTE_PTR_COMPRESS_BIT_SHIFT_FROM_ALIGNMENT(alignment)
#define RTE_PTR_COMPRESS_CAN_COMPRESS_16_SHIFT(mem_length, obj_alignment)
#define RTE_PTR_COMPRESS_CAN_COMPRESS_32_SHIFT(mem_length, obj_alignment)</code></pre><h3>Functions</h3><pre><code>static __rte_always_inline void rte_ptr_compress_32_shift (void *ptr_base, void *const *src_table, uint32_t *dest_table, size_t n, uint8_t bit_shift)
static __rte_always_inline void rte_ptr_decompress_32_shift (void *ptr_base, uint32_t const *src_table, void **dest_table, size_t n, uint8_t bit_shift)
static __rte_always_inline void rte_ptr_compress_16_shift (void *ptr_base, void *const *src_table, uint16_t *dest_table, size_t n, uint8_t bit_shift)
static __rte_always_inline void rte_ptr_decompress_16_shift (void *ptr_base, uint16_t const *src_table, void **dest_table, size_t n, uint8_t bit_shift)</code></pre><h2>Detailed Description</h2>
<p>Pointer compression and decompression functions.</p>

<p>When passing arrays full of pointers between threads, memory containing the pointers is copied multiple times which is especially costly between cores. These functions allow us to compress the pointers.</p>

<p>Compression takes advantage of the fact that pointers are usually located in a limited memory region. We compress them by converting them to offsets from a base memory address. Offsets can be stored in fewer bytes.</p>

<p>The compression functions come in two varieties: 32-bit and 16-bit.</p>

<p>To determine how many bits are needed to compress the pointer, calculate the biggest offset possible (highest value pointer - base pointer) and shift the value right according to alignment (shift by exponent of the power of 2 of alignment: aligned by 4 - shift by 2, aligned by 8 - shift by 3, etc.). The resulting value must fit in either 32 or 16 bits. You may use the macros provided in this file to do it programmatically.</p>

<p>For usage example and further explanation please see this library's documentation in the programming guide.</p>
<p>Definition in file <b>rte_ptr_compress.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PTR_COMPRESS_BITS_NEEDED_FOR_POINTER_WITHIN_RANGE( mem_length)</h3>
<p><b>Value:</b></p>
<pre>    (((uint64_t)mem_length) &lt; 2 ? 1 : \
        (sizeof(uint64_t) * CHAR_BIT - \
         rte_clz64((uint64_t)mem_length - 1)))</pre>

<p>Calculate how many bits are required to store pointers within a given memory region as offsets. This can help decide which pointer compression functions can be used.</p>

<p><b>Parameters</b></p>
<p><i>mem_length</i> Length of the memory region the pointers are constrained to.</p>
<p><b>Returns</b></p>
<p>Number of bits required to store a value.</p>
<p>Definition at line <b>56</b> of file <b>rte_ptr_compress.h</b>.</p> <h3>#define RTE_PTR_COMPRESS_BIT_SHIFT_FROM_ALIGNMENT( alignment)</h3>
<p><b>Value:</b></p>
<pre>    ((alignment) == 0 ? 0 : rte_ctz64((uint64_t)alignment))</pre>

<p>Calculate how many bits in the address can be dropped without losing any information thanks to the alignment of the address.</p>

<p><b>Parameters</b></p>
<p><i>alignment</i> Memory alignment.</p>
<p><b>Returns</b></p>
<p>Size of shift allowed without dropping any information from the pointer.</p>
<p>Definition at line <b>70</b> of file <b>rte_ptr_compress.h</b>.</p> <h3>#define RTE_PTR_COMPRESS_CAN_COMPRESS_16_SHIFT( mem_length, obj_alignment)</h3>
<p><b>Value:</b></p>
<pre>    ((RTE_PTR_COMPRESS_BITS_NEEDED_FOR_POINTER_WITHIN_RANGE(mem_length) - \
    RTE_PTR_COMPRESS_BIT_SHIFT_FROM_ALIGNMENT(obj_alignment)) &lt;= 16 ? 1 : 0)</pre>

<p>Determine if rte_ptr_compress_16_shift can be used to compress pointers that contain addresses of memory objects whose memory is aligned by a given amount and contained in a given memory region.</p>

<p><b>Parameters</b></p>
<p><i>mem_length</i> The length of the memory region that contains the objects pointed to.
<br/>
<i>obj_alignment</i> The alignment of objects pointed to.</p>
<p><b>Returns</b></p>
<p>1 if function can be used, 0 otherwise.</p>
<p>Definition at line <b>85</b> of file <b>rte_ptr_compress.h</b>.</p> <h3>#define RTE_PTR_COMPRESS_CAN_COMPRESS_32_SHIFT( mem_length, obj_alignment)</h3>
<p><b>Value:</b></p>
<pre>    ((RTE_PTR_COMPRESS_BITS_NEEDED_FOR_POINTER_WITHIN_RANGE(mem_length) - \
    RTE_PTR_COMPRESS_BIT_SHIFT_FROM_ALIGNMENT(obj_alignment)) &lt;= 32 ? 1 : 0)</pre>

<p>Determine if rte_ptr_compress_32_shift can be used to compress pointers that contain addresses of memory objects whose memory is aligned by a given amount and contained in a given memory region.</p>

<p><b>Parameters</b></p>
<p><i>mem_length</i> The length of the memory region that contains the objects pointed to.
<br/>
<i>obj_alignment</i> The alignment of objects pointed to.</p>
<p><b>Returns</b></p>
<p>1 if function can be used, 0 otherwise.</p>
<p>Definition at line <b>101</b> of file <b>rte_ptr_compress.h</b>.</p> <h2>Function Documentation</h2> <h3><b>__rte_always_inline</b> void rte_ptr_compress_32_shift (void * ptr_base, void *const * src_table, uint32_t * dest_table, size_t n, uint8_t bit_shift) [static]</h3>
<p>Compress pointers into 32-bit offsets from base pointer.</p>

<p><b>Note</b></p>
<p>It is programmer's responsibility to ensure the resulting offsets fit into 32 bits. Alignment of the structures pointed to by the pointers allows us to drop bits from the offsets. This is controlled by the bit_shift parameter. This means that if structures are aligned by 8 bytes they must be within 32GB of the base pointer. If there is no such alignment guarantee they must be within 4GB.</p>
<p><b>Parameters</b></p>
<p><i>ptr_base</i> A pointer used to calculate offsets of pointers in src_table.
<br/>
<i>src_table</i> A pointer to an array of pointers.
<br/>
<i>dest_table</i> A pointer to an array of compressed pointers returned by this function.
<br/>
<i>n</i> The number of objects to compress, must be strictly positive.
<br/>
<i>bit_shift</i> Byte alignment of memory pointed to by the pointers allows for bits to be dropped from the offset and hence widen the memory region that can be covered. This controls how many bits are right shifted.</p>
<p>Definition at line <b>129</b> of file <b>rte_ptr_compress.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ptr_decompress_32_shift (void * ptr_base, uint32_t const * src_table, void ** dest_table, size_t n, uint8_t bit_shift) [static]</h3>
<p>Decompress pointers from 32-bit offsets from base pointer.</p>

<p><b>Parameters</b></p>
<p><i>ptr_base</i> A pointer which was used to calculate offsets in src_table.
<br/>
<i>src_table</i> A pointer to an array to compressed pointers.
<br/>
<i>dest_table</i> A pointer to an array of decompressed pointers returned by this function.
<br/>
<i>n</i> The number of objects to decompress, must be strictly positive.
<br/>
<i>bit_shift</i> Byte alignment of memory pointed to by the pointers allows for bits to be dropped from the offset and hence widen the memory region that can be covered. This controls how many bits are left shifted when pointers are recovered from the offsets.</p>
<p>Definition at line <b>190</b> of file <b>rte_ptr_compress.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ptr_compress_16_shift (void * ptr_base, void *const * src_table, uint16_t * dest_table, size_t n, uint8_t bit_shift) [static]</h3>
<p>Compress pointers into 16-bit offsets from base pointer.</p>

<p><b>Note</b></p>
<p>It is programmer's responsibility to ensure the resulting offsets fit into 16 bits. Alignment of the structures pointed to by the pointers allows us to drop bits from the offsets. This is controlled by the bit_shift parameter. This means that if structures are aligned by 8 bytes they must be within 256KB of the base pointer. If there is no such alignment guarantee they must be within 64KB.</p>
<p><b>Parameters</b></p>
<p><i>ptr_base</i> A pointer used to calculate offsets of pointers in src_table.
<br/>
<i>src_table</i> A pointer to an array of pointers.
<br/>
<i>dest_table</i> A pointer to an array of compressed pointers returned by this function.
<br/>
<i>n</i> The number of objects to compress, must be strictly positive.
<br/>
<i>bit_shift</i> Byte alignment of memory pointed to by the pointers allows for bits to be dropped from the offset and hence widen the memory region that can be covered. This controls how many bits are right shifted.</p>
<p>Definition at line <b>254</b> of file <b>rte_ptr_compress.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_ptr_decompress_16_shift (void * ptr_base, uint16_t const * src_table, void ** dest_table, size_t n, uint8_t bit_shift) [static]</h3>
<p>Decompress pointers from 16-bit offsets from base pointer.</p>

<p><b>Parameters</b></p>
<p><i>ptr_base</i> A pointer which was used to calculate offsets in src_table.
<br/>
<i>src_table</i> A pointer to an array to compressed pointers.
<br/>
<i>dest_table</i> A pointer to an array of decompressed pointers returned by this function.
<br/>
<i>n</i> The number of objects to decompress, must be strictly positive.
<br/>
<i>bit_shift</i> Byte alignment of memory pointed to by the pointers allows for bits to be dropped from the offset and hence widen the memory region that can be covered. This controls how many bits are left shifted when pointers are recovered from the offsets.</p>
<p>Definition at line <b>298</b> of file <b>rte_ptr_compress.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
