---
title: "rte_bit_relaxed_test_and_clear32(3)"
name: "rte_bit_relaxed_test_and_clear32"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bit_relaxed_test_and_clear32/"
description: "rte_bitops.h"
---

<p>rte_bitops.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_BIT64(nr)
#define RTE_BIT32(nr)
#define RTE_SHIFT_VAL32(val, nr)
#define RTE_SHIFT_VAL64(val, nr)
#define RTE_GENMASK32(high, low)
#define RTE_GENMASK64(high, low)
#define RTE_FIELD_GET32(mask, reg)
#define RTE_FIELD_GET64(mask, reg)
#define rte_bit_test(addr, nr)
#define rte_bit_set(addr, nr)
#define rte_bit_clear(addr, nr)
#define rte_bit_assign(addr, nr, value)
#define rte_bit_flip(addr, nr)
#define rte_bit_atomic_test(addr, nr, memory_order)
#define rte_bit_atomic_set(addr, nr, memory_order)
#define rte_bit_atomic_clear(addr, nr, memory_order)
#define rte_bit_atomic_assign(addr, nr, value, memory_order)
#define rte_bit_atomic_flip(addr, nr, memory_order)
#define rte_bit_atomic_test_and_set(addr, nr, memory_order)
#define rte_bit_atomic_test_and_clear(addr, nr, memory_order)
#define rte_bit_atomic_test_and_assign(addr, nr, value, memory_order)
#define RTE_IS_POWER_OF_2(n)</code></pre><h3>Functions</h3><pre><code>static uint32_t rte_bit_relaxed_get32 (unsigned int nr, volatile uint32_t *addr)
static void rte_bit_relaxed_set32 (unsigned int nr, volatile uint32_t *addr)
static void rte_bit_relaxed_clear32 (unsigned int nr, volatile uint32_t *addr)
static uint32_t rte_bit_relaxed_test_and_set32 (unsigned int nr, volatile uint32_t *addr)
static uint32_t rte_bit_relaxed_test_and_clear32 (unsigned int nr, volatile uint32_t *addr)
static uint64_t rte_bit_relaxed_get64 (unsigned int nr, volatile uint64_t *addr)
static void rte_bit_relaxed_set64 (unsigned int nr, volatile uint64_t *addr)
static void rte_bit_relaxed_clear64 (unsigned int nr, volatile uint64_t *addr)
static uint64_t rte_bit_relaxed_test_and_set64 (unsigned int nr, volatile uint64_t *addr)
static uint64_t rte_bit_relaxed_test_and_clear64 (unsigned int nr, volatile uint64_t *addr)
static unsigned int rte_clz32 (uint32_t v)
static unsigned int rte_clz64 (uint64_t v)
static unsigned int rte_ctz32 (uint32_t v)
static unsigned int rte_ctz64 (uint64_t v)
static unsigned int rte_popcount32 (uint32_t v)
static unsigned int rte_popcount64 (uint64_t v)
static __rte_experimental unsigned int rte_ffs32 (uint32_t v)
static __rte_experimental unsigned int rte_ffs64 (uint64_t v)
static uint32_t rte_combine32ms1b (uint32_t x)
static uint64_t rte_combine64ms1b (uint64_t v)
static uint32_t rte_bsf32 (uint32_t v)
static int rte_bsf32_safe (uint32_t v, uint32_t *pos)
static uint32_t rte_bsf64 (uint64_t v)
static int rte_bsf64_safe (uint64_t v, uint32_t *pos)
static uint32_t rte_fls_u32 (uint32_t x)
static uint32_t rte_fls_u64 (uint64_t x)
static int rte_is_power_of_2 (uint32_t n)
static uint32_t rte_align32pow2 (uint32_t x)
static uint32_t rte_align32prevpow2 (uint32_t x)
static uint64_t rte_align64pow2 (uint64_t v)
static uint64_t rte_align64prevpow2 (uint64_t v)
static uint32_t rte_log2_u32 (uint32_t v)
static uint32_t rte_log2_u64 (uint64_t v)</code></pre><h2>Detailed Description</h2>
<p>Bit Operations</p>

<p>This file provides functionality for low-level, single-word arithmetic and bit-level operations, such as counting or setting individual bits.</p>
<p>Definition in file <b>rte_bitops.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_BIT64( nr)</h3>
<p><b>Value:</b></p>
<pre>(UINT64_C(1) &lt;&lt; (nr))</pre>

<p>Get the uint64_t value for a specified bit set.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The bit number in range of 0 to 63.</p>
<p>Definition at line <b>36</b> of file <b>rte_bitops.h</b>.</p> <h3>#define RTE_BIT32( nr)</h3>
<p><b>Value:</b></p>
<pre>(UINT32_C(1) &lt;&lt; (nr))</pre>

<p>Get the uint32_t value for a specified bit set.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The bit number in range of 0 to 31.</p>
<p>Definition at line <b>44</b> of file <b>rte_bitops.h</b>.</p> <h3>#define RTE_SHIFT_VAL32( val, nr)</h3>
<p><b>Value:</b></p>
<pre>((uint32_t)(val) &lt;&lt; (nr))</pre>

<p>Get the uint32_t shifted value.</p>

<p><b>Parameters</b></p>
<p><i>val</i> The value to be shifted.
<br/>
<i>nr</i> The shift number in range of 0 to (32 - width of val).</p>
<p>Definition at line <b>54</b> of file <b>rte_bitops.h</b>.</p> <h3>#define RTE_SHIFT_VAL64( val, nr)</h3>
<p><b>Value:</b></p>
<pre>((uint64_t)(val) &lt;&lt; (nr))</pre>

<p>Get the uint64_t shifted value.</p>

<p><b>Parameters</b></p>
<p><i>val</i> The value to be shifted.
<br/>
<i>nr</i> The shift number in range of 0 to (64 - width of val).</p>
<p>Definition at line <b>64</b> of file <b>rte_bitops.h</b>.</p> <h3>#define RTE_GENMASK32( high, low)</h3>
<p><b>Value:</b></p>
<pre>        (((~UINT32_C(0)) &lt;&lt; (low)) &amp; (~UINT32_C(0) &gt;&gt; (31u - (high))))</pre>

<p>Generate a contiguous 32-bit mask starting at bit position low and ending at position high.</p>

<p><b>Parameters</b></p>
<p><i>high</i> High bit position.
<br/>
<i>low</i> Low bit position.</p>
<p>Definition at line <b>75</b> of file <b>rte_bitops.h</b>.</p> <h3>#define RTE_GENMASK64( high, low)</h3>
<p><b>Value:</b></p>
<pre>        (((~UINT64_C(0)) &lt;&lt; (low)) &amp; (~UINT64_C(0) &gt;&gt; (63u - (high))))</pre>

<p>Generate a contiguous 64-bit mask starting at bit position low and ending at position high.</p>

<p><b>Parameters</b></p>
<p><i>high</i> High bit position.
<br/>
<i>low</i> Low bit position.</p>
<p>Definition at line <b>87</b> of file <b>rte_bitops.h</b>.</p> <h3>#define RTE_FIELD_GET32( mask, reg)</h3>
<p><b>Value:</b></p>
<pre>        ((typeof(mask))(((reg) &amp; (mask)) &gt;&gt; rte_ctz32(mask)))</pre>

<p>Extract a 32-bit field element.</p>

<p><b>Parameters</b></p>
<p><i>mask</i> Shifted mask.
<br/>
<i>reg</i> Value of entire bitfield.</p>
<p>Definition at line <b>98</b> of file <b>rte_bitops.h</b>.</p> <h3>#define RTE_FIELD_GET64( mask, reg)</h3>
<p><b>Value:</b></p>
<pre>        ((typeof(mask))(((reg) &amp; (mask)) &gt;&gt; rte_ctz64(mask)))</pre>

<p>Extract a 64-bit field element.</p>

<p><b>Parameters</b></p>
<p><i>mask</i> Shifted mask.
<br/>
<i>reg</i> Value of entire bitfield.</p>
<p>Definition at line <b>109</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_test( addr, nr)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_test32, \
        const uint32_t *: __rte_bit_test32, \
        volatile uint32_t *: __rte_bit_v_test32, \
        const volatile uint32_t *: __rte_bit_v_test32, \
        uint64_t *: __rte_bit_test64, \
        const uint64_t *: __rte_bit_test64, \
        volatile uint64_t *: __rte_bit_v_test64, \
        const volatile uint64_t *: __rte_bit_v_test64) \
            (addr, nr)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Test bit in word.</p>

<p>Generic selection macro to test the value of a bit in a 32-bit or 64-bit word. The type of operation depends on the type of the addr parameter.</p>

<p>This macro does not give any guarantees in regards to memory ordering or atomicity.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.</p>
<p>Definition at line <b>130</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_set( addr, nr)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_set32, \
        volatile uint32_t *: __rte_bit_v_set32, \
        uint64_t *: __rte_bit_set64, \
        volatile uint64_t *: __rte_bit_v_set64) \
            (addr, nr)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Set bit in word.</p>

<p>Generic selection macro to set a bit in a 32-bit or 64-bit word. The type of operation depends on the type of the addr parameter.</p>

<p>This macro does not give any guarantees in regards to memory ordering or atomicity.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.</p>
<p>Definition at line <b>160</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_clear( addr, nr)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_clear32, \
        volatile uint32_t *: __rte_bit_v_clear32, \
        uint64_t *: __rte_bit_clear64, \
        volatile uint64_t *: __rte_bit_v_clear64) \
            (addr, nr)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Clear bit in word.</p>

<p>Generic selection macro to clear a bit in a 32-bit or 64-bit word. The type of operation depends on the type of the addr parameter.</p>

<p>This macro does not give any guarantees in regards to memory ordering or atomicity.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.</p>
<p>Definition at line <b>186</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_assign( addr, nr, value)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_assign32, \
        volatile uint32_t *: __rte_bit_v_assign32, \
        uint64_t *: __rte_bit_assign64, \
        volatile uint64_t *: __rte_bit_v_assign64) \
            (addr, nr, value)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Assign a value to a bit in word.</p>

<p>Generic selection macro to assign a value to a bit in a 32-bit or 64-bit word. The type of operation depends on the type of the addr parameter.</p>

<p>This macro does not give any guarantees in regards to memory ordering or atomicity.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.
<br/>
<i>value</i> The new value of the bit - true for '1', or false for '0'.</p>
<p>Definition at line <b>213</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_flip( addr, nr)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_flip32, \
        volatile uint32_t *: __rte_bit_v_flip32, \
        uint64_t *: __rte_bit_flip64, \
        volatile uint64_t *: __rte_bit_v_flip64) \
            (addr, nr)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Flip a bit in word.</p>

<p>Generic selection macro to change the value of a bit to '0' if '1' or '1' if '0' in a 32-bit or 64-bit word. The type of operation depends on the type of the addr parameter.</p>

<p>This macro does not give any guarantees in regards to memory ordering or atomicity.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.</p>
<p>Definition at line <b>239</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_atomic_test( addr, nr, memory_order)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_atomic_test32, \
        const uint32_t *: __rte_bit_atomic_test32, \
        volatile uint32_t *: __rte_bit_atomic_v_test32, \
        const volatile uint32_t *: __rte_bit_atomic_v_test32, \
        uint64_t *: __rte_bit_atomic_test64, \
        const uint64_t *: __rte_bit_atomic_test64, \
        volatile uint64_t *: __rte_bit_atomic_v_test64, \
        const volatile uint64_t *: __rte_bit_atomic_v_test64) \
            (addr, nr, memory_order)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Test if a particular bit in a word is set with a particular memory order.</p>

<p>Test a bit with the resulting memory load ordered as per the specified memory order.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to query.
<br/>
<i>nr</i> The index of the bit.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p><b>Returns</b></p>
<p>Returns true if the bit is set, and false otherwise.</p>
<p>Definition at line <b>266</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_atomic_set( addr, nr, memory_order)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_atomic_set32, \
        volatile uint32_t *: __rte_bit_atomic_v_set32, \
        uint64_t *: __rte_bit_atomic_set64, \
        volatile uint64_t *: __rte_bit_atomic_v_set64) \
            (addr, nr, memory_order)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically set bit in word.</p>

<p>Generic selection macro to atomically set bit specified by nr in the word pointed to by addr to '1', with the memory ordering as specified by memory_order.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p>Definition at line <b>295</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_atomic_clear( addr, nr, memory_order)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_atomic_clear32, \
        volatile uint32_t *: __rte_bit_atomic_v_clear32, \
        uint64_t *: __rte_bit_atomic_clear64, \
        volatile uint64_t *: __rte_bit_atomic_v_clear64) \
            (addr, nr, memory_order)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically clear bit in word.</p>

<p>Generic selection macro to atomically set bit specified by nr in the word pointed to by addr to '0', with the memory ordering as specified by memory_order.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p>Definition at line <b>320</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_atomic_assign( addr, nr, value, memory_order)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_atomic_assign32, \
        volatile uint32_t *: __rte_bit_atomic_v_assign32, \
        uint64_t *: __rte_bit_atomic_assign64, \
        volatile uint64_t *: __rte_bit_atomic_v_assign64) \
            (addr, nr, value, memory_order)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically assign a value to bit in word.</p>

<p>Generic selection macro to atomically set bit specified by nr in the word pointed to by addr to the value indicated by value, with the memory ordering as specified with memory_order.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.
<br/>
<i>value</i> The new value of the bit - true for '1', or false for '0'.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p>Definition at line <b>347</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_atomic_flip( addr, nr, memory_order)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_atomic_flip32, \
        volatile uint32_t *: __rte_bit_atomic_v_flip32, \
        uint64_t *: __rte_bit_atomic_flip64, \
        volatile uint64_t *: __rte_bit_atomic_v_flip64) \
            (addr, nr, memory_order)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically flip bit in word.</p>

<p>Generic selection macro to atomically negate the value of the bit specified by nr in the word pointed to by addr to the value indicated by value, with the memory ordering as specified with memory_order.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p>Definition at line <b>373</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_atomic_test_and_set( addr, nr, memory_order)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_atomic_test_and_set32, \
        volatile uint32_t *: __rte_bit_atomic_v_test_and_set32, \
        uint64_t *: __rte_bit_atomic_test_and_set64, \
        volatile uint64_t *: __rte_bit_atomic_v_test_and_set64) \
            (addr, nr, memory_order)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically test and set a bit in word.</p>

<p>Generic selection macro to atomically test and set bit specified by nr in the word pointed to by addr to '1', with the memory ordering as specified with memory_order.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p><b>Returns</b></p>
<p>Returns true if the bit was set, and false otherwise.</p>
<p>Definition at line <b>400</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_atomic_test_and_clear( addr, nr, memory_order)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_atomic_test_and_clear32, \
        volatile uint32_t *: __rte_bit_atomic_v_test_and_clear32, \
        uint64_t *: __rte_bit_atomic_test_and_clear64, \
        volatile uint64_t *: __rte_bit_atomic_v_test_and_clear64) \
            (addr, nr, memory_order)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically test and clear a bit in word.</p>

<p>Generic selection macro to atomically test and clear bit specified by nr in the word pointed to by addr to '0', with the memory ordering as specified with memory_order.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p><b>Returns</b></p>
<p>Returns true if the bit was set, and false otherwise.</p>
<p>Definition at line <b>427</b> of file <b>rte_bitops.h</b>.</p> <h3>#define rte_bit_atomic_test_and_assign( addr, nr, value, memory_order)</h3>
<p><b>Value:</b></p>
<pre>    _Generic((addr), \
        uint32_t *: __rte_bit_atomic_test_and_assign32, \
        volatile uint32_t *: __rte_bit_atomic_v_test_and_assign32, \
        uint64_t *: __rte_bit_atomic_test_and_assign64, \
        volatile uint64_t *: __rte_bit_atomic_v_test_and_assign64) \
            (addr, nr, value, memory_order)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Atomically test and assign a bit in word.</p>

<p>Generic selection macro to atomically test and assign bit specified by nr in the word pointed to by addr the value specified by value, with the memory ordering as specified with memory_order.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the word to modify.
<br/>
<i>nr</i> The index of the bit.
<br/>
<i>value</i> The new value of the bit - true for '1', or false for '0'.
<br/>
<i>memory_order</i> The memory order to use.</p>
<p><b>Returns</b></p>
<p>Returns true if the bit was set, and false otherwise.</p>
<p>Definition at line <b>457</b> of file <b>rte_bitops.h</b>.</p> <h3>#define RTE_IS_POWER_OF_2( n)</h3>
<p><b>Value:</b></p>
<pre>((n) != 0 &amp;&amp; (((n) - 1) &amp; (n)) == 0)</pre>

<p>Macro to return 1 if n is a power of 2, 0 otherwise</p>
<p>Definition at line <b>1302</b> of file <b>rte_bitops.h</b>.</p> <h2>Function Documentation</h2> <h3>uint32_t rte_bit_relaxed_get32 (unsigned int nr, volatile uint32_t * addr) [inline], [static]</h3>
<p>Get the target bit from a 32-bit value without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to get.
<br/>
<i>addr</i> The address holding the bit.</p>
<p><b>Returns</b></p>
<p>The target bit.</p>
<p>Definition at line <b>674</b> of file <b>rte_bitops.h</b>.</p> <h3>void rte_bit_relaxed_set32 (unsigned int nr, volatile uint32_t * addr) [inline], [static]</h3>
<p>Set the target bit in a 32-bit value to 1 without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to set.
<br/>
<i>addr</i> The address holding the bit.</p>
<p>Definition at line <b>691</b> of file <b>rte_bitops.h</b>.</p> <h3>void rte_bit_relaxed_clear32 (unsigned int nr, volatile uint32_t * addr) [inline], [static]</h3>
<p>Clear the target bit in a 32-bit value to 0 without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to clear.
<br/>
<i>addr</i> The address holding the bit.</p>
<p>Definition at line <b>708</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_bit_relaxed_test_and_set32 (unsigned int nr, volatile uint32_t * addr) [inline], [static]</h3>
<p>Return the original bit from a 32-bit value, then set it to 1 without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to get and set.
<br/>
<i>addr</i> The address holding the bit.</p>
<p><b>Returns</b></p>
<p>The original bit.</p>
<p>Definition at line <b>728</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_bit_relaxed_test_and_clear32 (unsigned int nr, volatile uint32_t * addr) [inline], [static]</h3>
<p>Return the original bit from a 32-bit value, then clear it to 0 without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to get and clear.
<br/>
<i>addr</i> The address holding the bit.</p>
<p><b>Returns</b></p>
<p>The original bit.</p>
<p>Definition at line <b>750</b> of file <b>rte_bitops.h</b>.</p> <h3>uint64_t rte_bit_relaxed_get64 (unsigned int nr, volatile uint64_t * addr) [inline], [static]</h3>
<p>Get the target bit from a 64-bit value without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to get.
<br/>
<i>addr</i> The address holding the bit.</p>
<p><b>Returns</b></p>
<p>The target bit.</p>
<p>Definition at line <b>773</b> of file <b>rte_bitops.h</b>.</p> <h3>void rte_bit_relaxed_set64 (unsigned int nr, volatile uint64_t * addr) [inline], [static]</h3>
<p>Set the target bit in a 64-bit value to 1 without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to set.
<br/>
<i>addr</i> The address holding the bit.</p>
<p>Definition at line <b>790</b> of file <b>rte_bitops.h</b>.</p> <h3>void rte_bit_relaxed_clear64 (unsigned int nr, volatile uint64_t * addr) [inline], [static]</h3>
<p>Clear the target bit in a 64-bit value to 0 without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to clear.
<br/>
<i>addr</i> The address holding the bit.</p>
<p>Definition at line <b>807</b> of file <b>rte_bitops.h</b>.</p> <h3>uint64_t rte_bit_relaxed_test_and_set64 (unsigned int nr, volatile uint64_t * addr) [inline], [static]</h3>
<p>Return the original bit from a 64-bit value, then set it to 1 without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to get and set.
<br/>
<i>addr</i> The address holding the bit.</p>
<p><b>Returns</b></p>
<p>The original bit.</p>
<p>Definition at line <b>827</b> of file <b>rte_bitops.h</b>.</p> <h3>uint64_t rte_bit_relaxed_test_and_clear64 (unsigned int nr, volatile uint64_t * addr) [inline], [static]</h3>
<p>Return the original bit from a 64-bit value, then clear it to 0 without memory ordering.</p>

<p><b>Parameters</b></p>
<p><i>nr</i> The target bit to get and clear.
<br/>
<i>addr</i> The address holding the bit.</p>
<p><b>Returns</b></p>
<p>The original bit.</p>
<p>Definition at line <b>849</b> of file <b>rte_bitops.h</b>.</p> <h3>unsigned int rte_clz32 (uint32_t v) [inline], [static]</h3>
<p>Get the count of leading 0-bits in v.</p>

<p><b>Parameters</b></p>
<p><i>v</i> The value.</p>
<p><b>Returns</b></p>
<p>The count of leading zero bits.</p>
<p>Definition at line <b>1020</b> of file <b>rte_bitops.h</b>.</p> <h3>unsigned int rte_clz64 (uint64_t v) [inline], [static]</h3>
<p>Get the count of leading 0-bits in v.</p>

<p><b>Parameters</b></p>
<p><i>v</i> The value.</p>
<p><b>Returns</b></p>
<p>The count of leading zero bits.</p>
<p>Definition at line <b>1034</b> of file <b>rte_bitops.h</b>.</p> <h3>unsigned int rte_ctz32 (uint32_t v) [inline], [static]</h3>
<p>Get the count of trailing 0-bits in v.</p>

<p><b>Parameters</b></p>
<p><i>v</i> The value.</p>
<p><b>Returns</b></p>
<p>The count of trailing zero bits.</p>
<p>Definition at line <b>1048</b> of file <b>rte_bitops.h</b>.</p> <h3>unsigned int rte_ctz64 (uint64_t v) [inline], [static]</h3>
<p>Get the count of trailing 0-bits in v.</p>

<p><b>Parameters</b></p>
<p><i>v</i> The value.</p>
<p><b>Returns</b></p>
<p>The count of trailing zero bits.</p>
<p>Definition at line <b>1062</b> of file <b>rte_bitops.h</b>.</p> <h3>unsigned int rte_popcount32 (uint32_t v) [inline], [static]</h3>
<p>Get the count of 1-bits in v.</p>

<p><b>Parameters</b></p>
<p><i>v</i> The value.</p>
<p><b>Returns</b></p>
<p>The count of 1-bits.</p>
<p>Definition at line <b>1076</b> of file <b>rte_bitops.h</b>.</p> <h3>unsigned int rte_popcount64 (uint64_t v) [inline], [static]</h3>
<p>Get the count of 1-bits in v.</p>

<p><b>Parameters</b></p>
<p><i>v</i> The value.</p>
<p><b>Returns</b></p>
<p>The count of 1-bits.</p>
<p>Definition at line <b>1090</b> of file <b>rte_bitops.h</b>.</p> <h3>__rte_experimental unsigned int rte_ffs32 (uint32_t v) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Search v from least significant bit (LSB) to the most significant bit (MSB) for a set bit (1).</p>

<p><b>Parameters</b></p>
<p><i>v</i> The value.</p>
<p><b>Returns</b></p>
<p>Bit index + 1 if a set bit is found, zero otherwise.</p>
<p>Definition at line <b>1109</b> of file <b>rte_bitops.h</b>.</p> <h3>__rte_experimental unsigned int rte_ffs64 (uint64_t v) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Search v from least significant bit (LSB) to the most significant bit (MSB) for a set bit (1).</p>

<p><b>Parameters</b></p>
<p><i>v</i> The value.</p>
<p><b>Returns</b></p>
<p>Bit index + 1 if a set bit is found, zero otherwise.</p>
<p>Definition at line <b>1128</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_combine32ms1b (uint32_t x) [inline], [static]</h3>
<p>Combines 32b inputs most significant set bits into the least significant bits to construct a value with the same MSBs as x but all 1's under it.</p>

<p><b>Parameters</b></p>
<p><i>x</i> The integer whose MSBs need to be combined with its LSBs</p>
<p><b>Returns</b></p>
<p>The combined value.</p>
<p>Definition at line <b>1146</b> of file <b>rte_bitops.h</b>.</p> <h3>uint64_t rte_combine64ms1b (uint64_t v) [inline], [static]</h3>
<p>Combines 64b inputs most significant set bits into the least significant bits to construct a value with the same MSBs as x but all 1's under it.</p>

<p><b>Parameters</b></p>
<p><i>v</i> The integer whose MSBs need to be combined with its LSBs</p>
<p><b>Returns</b></p>
<p>The combined value.</p>
<p>Definition at line <b>1168</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_bsf32 (uint32_t v) [inline], [static]</h3>
<p>Searches the input parameter for the least significant set bit (starting from zero). If a least significant 1 bit is found, its bit index is returned. If the content of the input parameter is zero, then the content of the return value is undefined.</p>
<p><b>Parameters</b></p>
<p><i>v</i> input parameter, should not be zero.</p>
<p><b>Returns</b></p>
<p>least significant set bit in the input parameter.</p>
<p>Definition at line <b>1192</b> of file <b>rte_bitops.h</b>.</p> <h3>int rte_bsf32_safe (uint32_t v, uint32_t * pos) [inline], [static]</h3>
<p>Searches the input parameter for the least significant set bit (starting from zero). Safe version (checks for input parameter being zero).</p>

<p><b>Warning</b></p>
<p>pos must be a valid pointer. It is not checked!</p>
<p><b>Parameters</b></p>
<p><i>v</i> The input parameter.
<br/>
<i>pos</i> If v was not 0, this value will contain position of least significant bit within the input parameter.</p>
<p><b>Returns</b></p>
<p>Returns 0 if v was 0, otherwise returns 1.</p>
<p>Definition at line <b>1212</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_bsf64 (uint64_t v) [inline], [static]</h3>
<p>Searches the input parameter for the least significant set bit (starting from zero). If a least significant 1 bit is found, its bit index is returned. If the content of the input parameter is zero, then the content of the return value is undefined.</p>
<p><b>Parameters</b></p>
<p><i>v</i> input parameter, should not be zero.</p>
<p><b>Returns</b></p>
<p>least significant set bit in the input parameter.</p>
<p>Definition at line <b>1233</b> of file <b>rte_bitops.h</b>.</p> <h3>int rte_bsf64_safe (uint64_t v, uint32_t * pos) [inline], [static]</h3>
<p>Searches the input parameter for the least significant set bit (starting from zero). Safe version (checks for input parameter being zero).</p>

<p><b>Warning</b></p>
<p>pos must be a valid pointer. It is not checked!</p>
<p><b>Parameters</b></p>
<p><i>v</i> The input parameter.
<br/>
<i>pos</i> If v was not 0, this value will contain position of least significant bit within the input parameter.</p>
<p><b>Returns</b></p>
<p>Returns 0 if v was 0, otherwise returns 1.</p>
<p>Definition at line <b>1253</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_fls_u32 (uint32_t x) [inline], [static]</h3>
<p>Return the last (most-significant) bit set.</p>

<p><b>Note</b></p>
<p>The last (most significant) bit is at position 32.</p>
<p>rte_fls_u32(0) = 0, rte_fls_u32(1) = 1, rte_fls_u32(0x80000000) = 32</p> <p><b>Parameters</b></p>
<p><i>x</i> The input parameter.</p>
<p><b>Returns</b></p>
<p>The last (most-significant) bit set, or 0 if the input is 0.</p>
<p>Definition at line <b>1274</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_fls_u64 (uint64_t x) [inline], [static]</h3>
<p>Return the last (most-significant) bit set.</p>

<p><b>Note</b></p>
<p>The last (most significant) bit is at position 64.</p>
<p>rte_fls_u64(0) = 0, rte_fls_u64(1) = 1, rte_fls_u64(0x8000000000000000) = 64</p> <p><b>Parameters</b></p>
<p><i>x</i> The input parameter.</p>
<p><b>Returns</b></p>
<p>The last (most-significant) bit set, or 0 if the input is 0.</p>
<p>Definition at line <b>1292</b> of file <b>rte_bitops.h</b>.</p> <h3>int rte_is_power_of_2 (uint32_t n) [inline], [static]</h3>
<p>Returns true if n is a power of 2</p>
<p><b>Parameters</b></p>
<p><i>n</i> Number to check</p>
<p><b>Returns</b></p>
<p>1 if true, 0 otherwise</p>
<p>Definition at line <b>1311</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_align32pow2 (uint32_t x) [inline], [static]</h3>
<p>Aligns input parameter to the next power of 2</p>

<p><b>Parameters</b></p>
<p><i>x</i> The integer value to align</p>
<p><b>Returns</b></p>
<p>The smallest power of 2 which is greater than or equal to x.</p>
<p>Definition at line <b>1326</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_align32prevpow2 (uint32_t x) [inline], [static]</h3>
<p>Aligns input parameter to the previous power of 2</p>

<p><b>Parameters</b></p>
<p><i>x</i> The integer value to align</p>
<p><b>Returns</b></p>
<p>The greatest power of 2 which is smaller than or equal to x.</p>
<p>Definition at line <b>1344</b> of file <b>rte_bitops.h</b>.</p> <h3>uint64_t rte_align64pow2 (uint64_t v) [inline], [static]</h3>
<p>Aligns 64b input parameter to the next power of 2</p>

<p><b>Parameters</b></p>
<p><i>v</i> The 64b value to align</p>
<p><b>Returns</b></p>
<p>The smallest power of 2 which is greater than or equal to v.</p>
<p>Definition at line <b>1361</b> of file <b>rte_bitops.h</b>.</p> <h3>uint64_t rte_align64prevpow2 (uint64_t v) [inline], [static]</h3>
<p>Aligns 64b input parameter to the previous power of 2</p>

<p><b>Parameters</b></p>
<p><i>v</i> The 64b value to align</p>
<p><b>Returns</b></p>
<p>The greatest power of 2 which is smaller than or equal to v.</p>
<p>Definition at line <b>1379</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_log2_u32 (uint32_t v) [inline], [static]</h3>
<p>Return the rounded-up log2 of a integer.</p>

<p><b>Note</b></p>
<p>Contrary to the logarithm mathematical operation, rte_log2_u32(0) == 0 and not -inf.</p>
<p><b>Parameters</b></p>
<p><i>v</i> The input parameter.</p>
<p><b>Returns</b></p>
<p>The rounded-up log2 of the input, or 0 if the input is 0.</p>
<p>Definition at line <b>1398</b> of file <b>rte_bitops.h</b>.</p> <h3>uint32_t rte_log2_u64 (uint64_t v) [inline], [static]</h3>
<p>Return the rounded-up log2 of a 64-bit integer.</p>

<p><b>Note</b></p>
<p>Contrary to the logarithm mathematical operation, rte_log2_u64(0) == 0 and not -inf.</p>
<p><b>Parameters</b></p>
<p><i>v</i> The input parameter.</p>
<p><b>Returns</b></p>
<p>The rounded-up log2 of the input, or 0 if the input is 0.</p>
<p>Definition at line <b>1418</b> of file <b>rte_bitops.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
