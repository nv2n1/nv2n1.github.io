---
title: "rte_bitmap_get_memory_footprint(3)"
name: "rte_bitmap_get_memory_footprint"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bitmap_get_memory_footprint/"
description: "rte_bitmap.h"
---

<p>rte_bitmap.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_memory.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_prefetch.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_bitmap</p><h3>Functions</h3><pre><code>static uint32_t rte_bitmap_get_memory_footprint (uint32_t n_bits)
static struct rte_bitmap * rte_bitmap_init (uint32_t n_bits, uint8_t *mem, uint32_t mem_size)
static void __rte_bitmap_clear_slab_overhead_bits (uint64_t *slabs, uint32_t slab_size, uint32_t pos)
static struct rte_bitmap * rte_bitmap_init_with_all_set (uint32_t n_bits, uint8_t *mem, uint32_t mem_size)
static void rte_bitmap_free (struct rte_bitmap *bmp)
static void rte_bitmap_reset (struct rte_bitmap *bmp)
static void rte_bitmap_prefetch0 (struct rte_bitmap *bmp, uint32_t pos)
static uint64_t rte_bitmap_get (struct rte_bitmap *bmp, uint32_t pos)
static void rte_bitmap_set (struct rte_bitmap *bmp, uint32_t pos)
static void rte_bitmap_set_slab (struct rte_bitmap *bmp, uint32_t pos, uint64_t slab)
static void rte_bitmap_clear (struct rte_bitmap *bmp, uint32_t pos)
static int rte_bitmap_scan (struct rte_bitmap *bmp, uint32_t *pos, uint64_t *slab)</code></pre><h2>Detailed Description</h2>
<p>RTE Bitmap</p>

<p>The bitmap component provides a mechanism to manage large arrays of bits through bit get/set/clear and bit array scan operations.</p>

<p>The bitmap scan operation is optimized for 64-bit CPUs using 64/128 byte cache lines. The bitmap is hierarchically organized using two arrays (array1 and array2), with each bit in array1 being associated with a full cache line (512/1024 bits) of bitmap bits, which are stored in array2: the bit in array1 is set only when there is at least one bit set within its associated array2 bits, otherwise the bit in array1 is cleared. The read and write operations for array1 and array2 are always done in slabs of 64 bits.</p>

<p>This bitmap is not thread safe. For lock free operation on a specific bitmap instance, a single writer thread performing bit set/clear operations is allowed, only the writer thread can do bitmap scan operations, while there can be several reader threads performing bit get operations in parallel with the writer thread. When the use of locking primitives is acceptable, the serialization of the bit set/clear and bitmap scan operations needs to be enforced by the caller, while the bit get operation does not require locking the bitmap.</p>
<p>Definition in file <b>rte_bitmap.h</b>.</p> <h2>Function Documentation</h2> <h3>uint32_t rte_bitmap_get_memory_footprint (uint32_t n_bits) [inline], [static]</h3>
<p>Bitmap memory footprint calculation</p>

<p><b>Parameters</b></p>
<p><i>n_bits</i> Number of bits in the bitmap</p>
<p><b>Returns</b></p>
<p>Bitmap memory footprint measured in bytes on success, 0 on error</p>
<p>Definition at line <b>148</b> of file <b>rte_bitmap.h</b>.</p> <h3>struct <b>rte_bitmap</b> * rte_bitmap_init (uint32_t n_bits, uint8_t * mem, uint32_t mem_size) [inline], [static]</h3>
<p>Bitmap initialization</p>

<p><b>Parameters</b></p>
<p><i>n_bits</i> Number of pre-allocated bits in array2.
<br/>
<i>mem</i> Base address of array1 and array2.
<br/>
<i>mem_size</i> Minimum expected size of bitmap.</p>
<p><b>Returns</b></p>
<p>Handle to bitmap instance.</p>
<p>Definition at line <b>170</b> of file <b>rte_bitmap.h</b>.</p> <h3>void __rte_bitmap_clear_slab_overhead_bits (uint64_t * slabs, uint32_t slab_size, uint32_t pos) [inline], [static]</h3>
<p>Bitmap clear slab overhead bits.</p>

<p><b>Parameters</b></p>
<p><i>slabs</i> Slab array.
<br/>
<i>slab_size</i> Number of 64-bit slabs in the slabs array.
<br/>
<i>pos</i> The start bit position in the slabs to be cleared.</p>
<p>Definition at line <b>216</b> of file <b>rte_bitmap.h</b>.</p> <h3>struct <b>rte_bitmap</b> * rte_bitmap_init_with_all_set (uint32_t n_bits, uint8_t * mem, uint32_t mem_size) [inline], [static]</h3>
<p>Bitmap initialization with all bits set</p>

<p><b>Parameters</b></p>
<p><i>n_bits</i> Number of pre-allocated bits in array2.
<br/>
<i>mem</i> Base address of array1 and array2.
<br/>
<i>mem_size</i> Minimum expected size of bitmap.</p>
<p><b>Returns</b></p>
<p>Handle to bitmap instance.</p>
<p>Definition at line <b>246</b> of file <b>rte_bitmap.h</b>.</p> <h3>void rte_bitmap_free (struct <b>rte_bitmap</b> * bmp) [inline], [static]</h3>
<p>Bitmap free</p>

<p>This function does nothing in current implementation.</p>

<p><b>Parameters</b></p>
<p><i>bmp</i> Handle to bitmap instance</p>
<p>Definition at line <b>291</b> of file <b>rte_bitmap.h</b>.</p> <h3>void rte_bitmap_reset (struct <b>rte_bitmap</b> * bmp) [inline], [static]</h3>
<p>Bitmap reset</p>

<p><b>Parameters</b></p>
<p><i>bmp</i> Handle to bitmap instance</p>
<p>Definition at line <b>303</b> of file <b>rte_bitmap.h</b>.</p> <h3>void rte_bitmap_prefetch0 (struct <b>rte_bitmap</b> * bmp, uint32_t pos) [inline], [static]</h3>
<p>Bitmap location prefetch into CPU L1 cache</p>

<p><b>Parameters</b></p>
<p><i>bmp</i> Handle to bitmap instance
<br/>
<i>pos</i> Bit position</p>
<p>Definition at line <b>319</b> of file <b>rte_bitmap.h</b>.</p> <h3>uint64_t rte_bitmap_get (struct <b>rte_bitmap</b> * bmp, uint32_t pos) [inline], [static]</h3>
<p>Bitmap bit get</p>

<p><b>Parameters</b></p>
<p><i>bmp</i> Handle to bitmap instance
<br/>
<i>pos</i> Bit position</p>
<p><b>Returns</b></p>
<p>0 when bit is cleared, non-zero when bit is set</p>
<p>Definition at line <b>340</b> of file <b>rte_bitmap.h</b>.</p> <h3>void rte_bitmap_set (struct <b>rte_bitmap</b> * bmp, uint32_t pos) [inline], [static]</h3>
<p>Bitmap bit set</p>

<p><b>Parameters</b></p>
<p><i>bmp</i> Handle to bitmap instance
<br/>
<i>pos</i> Bit position</p>
<p>Definition at line <b>360</b> of file <b>rte_bitmap.h</b>.</p> <h3>void rte_bitmap_set_slab (struct <b>rte_bitmap</b> * bmp, uint32_t pos, uint64_t slab) [inline], [static]</h3>
<p>Bitmap slab set</p>

<p><b>Parameters</b></p>
<p><i>bmp</i> Handle to bitmap instance
<br/>
<i>pos</i> Bit position identifying the array2 slab
<br/>
<i>slab</i> Value to be assigned to the 64-bit slab in array2</p>
<p>Definition at line <b>388</b> of file <b>rte_bitmap.h</b>.</p> <h3>void rte_bitmap_clear (struct <b>rte_bitmap</b> * bmp, uint32_t pos) [inline], [static]</h3>
<p>Bitmap bit clear</p>

<p><b>Parameters</b></p>
<p><i>bmp</i> Handle to bitmap instance
<br/>
<i>pos</i> Bit position</p>
<p>Definition at line <b>453</b> of file <b>rte_bitmap.h</b>.</p> <h3>int rte_bitmap_scan (struct <b>rte_bitmap</b> * bmp, uint32_t * pos, uint64_t * slab) [inline], [static]</h3>
<p>Bitmap scan (with automatic wrap-around)</p>

<p><b>Parameters</b></p>
<p><i>bmp</i> Handle to bitmap instance
<br/>
<i>pos</i> When function call returns 1, pos contains the position of the next set bit, otherwise not modified
<br/>
<i>slab</i> When function call returns 1, slab contains the value of the entire 64-bit slab where the bit indicated by pos is located. Slabs are always 64-bit aligned, so the position of the first bit of the slab (this bit is not necessarily set) is pos / 64. Once a slab has been returned by the bitmap scan operation, the internal pointers of the bitmap are updated to point after this slab, so the same slab will not be returned again if it contains more than one bit which is set. When function call returns 0, slab is not modified.</p>
<p><b>Returns</b></p>
<p>0 if there is no bit set in the bitmap, 1 otherwise</p>
<p>Definition at line <b>562</b> of file <b>rte_bitmap.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
