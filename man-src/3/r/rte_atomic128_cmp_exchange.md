---
title: "rte_atomic128_cmp_exchange(3)"
name: "rte_atomic128_cmp_exchange"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_atomic128_cmp_exchange/"
description: "rte_atomic.h"
---

<p>rte_atomic.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_atomic16_t struct rte_atomic32_t struct rte_atomic64_t</p><h3>Macros</h3><pre><code>#define rte_compiler_barrier()
#define RTE_ATOMIC16_INIT(val)
#define RTE_ATOMIC32_INIT(val)
#define RTE_ATOMIC64_INIT(val)</code></pre><h3>Functions</h3><pre><code>static void rte_atomic_thread_fence (rte_memory_order memorder)
static int rte_atomic16_cmpset (volatile uint16_t *dst, uint16_t exp, uint16_t src)
static uint16_t rte_atomic16_exchange (volatile uint16_t *dst, uint16_t val)
static void rte_atomic16_init (rte_atomic16_t *v)
static int16_t rte_atomic16_read (const rte_atomic16_t *v)
static void rte_atomic16_set (rte_atomic16_t *v, int16_t new_value)
static void rte_atomic16_add (rte_atomic16_t *v, int16_t inc)
static void rte_atomic16_sub (rte_atomic16_t *v, int16_t dec)
static void rte_atomic16_inc (rte_atomic16_t *v)
static void rte_atomic16_dec (rte_atomic16_t *v)
static int16_t rte_atomic16_add_return (rte_atomic16_t *v, int16_t inc)
static int16_t rte_atomic16_sub_return (rte_atomic16_t *v, int16_t dec)
static int rte_atomic16_inc_and_test (rte_atomic16_t *v)
static int rte_atomic16_dec_and_test (rte_atomic16_t *v)
static int rte_atomic16_test_and_set (rte_atomic16_t *v)
static void rte_atomic16_clear (rte_atomic16_t *v)
static int rte_atomic32_cmpset (volatile uint32_t *dst, uint32_t exp, uint32_t src)
static uint32_t rte_atomic32_exchange (volatile uint32_t *dst, uint32_t val)
static void rte_atomic32_init (rte_atomic32_t *v)
static int32_t rte_atomic32_read (const rte_atomic32_t *v)
static void rte_atomic32_set (rte_atomic32_t *v, int32_t new_value)
static void rte_atomic32_add (rte_atomic32_t *v, int32_t inc)
static void rte_atomic32_sub (rte_atomic32_t *v, int32_t dec)
static void rte_atomic32_inc (rte_atomic32_t *v)
static void rte_atomic32_dec (rte_atomic32_t *v)
static int32_t rte_atomic32_add_return (rte_atomic32_t *v, int32_t inc)
static int32_t rte_atomic32_sub_return (rte_atomic32_t *v, int32_t dec)
static int rte_atomic32_inc_and_test (rte_atomic32_t *v)
static int rte_atomic32_dec_and_test (rte_atomic32_t *v)
static int rte_atomic32_test_and_set (rte_atomic32_t *v)
static void rte_atomic32_clear (rte_atomic32_t *v)
static int rte_atomic64_cmpset (volatile uint64_t *dst, uint64_t exp, uint64_t src)
static uint64_t rte_atomic64_exchange (volatile uint64_t *dst, uint64_t val)
static void rte_atomic64_init (rte_atomic64_t *v)
static int64_t rte_atomic64_read (rte_atomic64_t *v)
static void rte_atomic64_set (rte_atomic64_t *v, int64_t new_value)
static void rte_atomic64_add (rte_atomic64_t *v, int64_t inc)
static void rte_atomic64_sub (rte_atomic64_t *v, int64_t dec)
static void rte_atomic64_inc (rte_atomic64_t *v)
static void rte_atomic64_dec (rte_atomic64_t *v)
static int64_t rte_atomic64_add_return (rte_atomic64_t *v, int64_t inc)
static int64_t rte_atomic64_sub_return (rte_atomic64_t *v, int64_t dec)
static int rte_atomic64_inc_and_test (rte_atomic64_t *v)
static int rte_atomic64_dec_and_test (rte_atomic64_t *v)
static int rte_atomic64_test_and_set (rte_atomic64_t *v)
static void rte_atomic64_clear (rte_atomic64_t *v)
struct __rte_aligned (16)
static int rte_atomic128_cmp_exchange (rte_int128_t *dst, rte_int128_t *exp, const rte_int128_t *src, unsigned int weak, int success, int failure)</code></pre><p>Memory Barrier</p><pre><code>static void rte_mb (void)
static void rte_wmb (void)
static void rte_rmb (void)</code></pre><p>SMP Memory Barrier</p><pre><code>static void rte_smp_mb (void)
static void rte_smp_wmb (void)
static void rte_smp_rmb (void)</code></pre><p>I/O Memory Barrier</p><pre><code>static void rte_io_mb (void)
static void rte_io_wmb (void)
static void rte_io_rmb (void)</code></pre><h2>Detailed Description</h2>
<p>Atomic Operations</p>

<p>This file defines a generic API for atomic operations.</p>
<p>Definition in file <b>rte_atomic.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define rte_compiler_barrier()</h3>
<p><b>Value:</b></p>
<pre>    do {        \
    asm volatile (&quot;&quot; : : : &quot;memory&quot;);   \
} while(0)</pre>

<p>Compiler barrier.</p>

<p>Guarantees that operation reordering does not occur at compile time for operations directly before and after the barrier.</p>
<p>Definition at line <b>157</b> of file <b>rte_atomic.h</b>.</p> <h3>#define RTE_ATOMIC16_INIT( val)</h3>
<p><b>Value:</b></p>
<pre>{ (val) }</pre>

<p>Static initializer for an atomic counter.</p>
<p>Definition at line <b>234</b> of file <b>rte_atomic.h</b>.</p> <h3>#define RTE_ATOMIC32_INIT( val)</h3>
<p><b>Value:</b></p>
<pre>{ (val) }</pre>

<p>Static initializer for an atomic counter.</p>
<p>Definition at line <b>519</b> of file <b>rte_atomic.h</b>.</p> <h3>#define RTE_ATOMIC64_INIT( val)</h3>
<p><b>Value:</b></p>
<pre>{ (val) }</pre>

<p>Static initializer for an atomic counter.</p>
<p>Definition at line <b>803</b> of file <b>rte_atomic.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_mb (void ) [inline], [static]</h3>
<p>General memory barrier.</p>

<p>Guarantees that the LOAD and STORE operations generated before the barrier occur before the LOAD and STORE operations generated after.</p> <h3>void rte_wmb (void ) [inline], [static]</h3>
<p>Write memory barrier.</p>

<p>Guarantees that the STORE operations generated before the barrier occur before the STORE operations generated after.</p> <h3>void rte_rmb (void ) [inline], [static]</h3>
<p>Read memory barrier.</p>

<p>Guarantees that the LOAD operations generated before the barrier occur before the LOAD operations generated after.</p> <h3>void rte_smp_mb (void ) [inline], [static]</h3>
<p>General memory barrier between lcores</p>

<p>Guarantees that the LOAD and STORE operations that precede the <b>rte_smp_mb()</b> call are globally visible across the lcores before the LOAD and STORE operations that follows it.</p>

<p><b>Note</b></p>
<p>This function is deprecated. It provides similar synchronization primitive as atomic fence, but has different syntax and memory ordering semantic. Hence deprecated for the simplicity of memory ordering semantics in use.</p>
<p>rte_atomic_thread_fence(rte_memory_order_acq_rel) should be used instead.</p> <h3>void rte_smp_wmb (void ) [inline], [static]</h3>
<p>Write memory barrier between lcores</p>

<p>Guarantees that the STORE operations that precede the <b>rte_smp_wmb()</b> call are globally visible across the lcores before the STORE operations that follows it.</p>

<p><b>Note</b></p>
<p>This function is deprecated. It provides similar synchronization primitive as atomic fence, but has different syntax and memory ordering semantic. Hence deprecated for the simplicity of memory ordering semantics in use.</p>
<p>rte_atomic_thread_fence(rte_memory_order_release) should be used instead. The fence also guarantees LOAD operations that precede the call are globally visible across the lcores before the STORE operations that follows it.</p> <h3>void rte_smp_rmb (void ) [inline], [static]</h3>
<p>Read memory barrier between lcores</p>

<p>Guarantees that the LOAD operations that precede the <b>rte_smp_rmb()</b> call are globally visible across the lcores before the LOAD operations that follows it.</p>

<p><b>Note</b></p>
<p>This function is deprecated. It provides similar synchronization primitive as atomic fence, but has different syntax and memory ordering semantic. Hence deprecated for the simplicity of memory ordering semantics in use.</p>
<p>rte_atomic_thread_fence(rte_memory_order_acquire) should be used instead. The fence also guarantees LOAD operations that precede the call are globally visible across the lcores before the STORE operations that follows it.</p> <h3>void rte_io_mb (void ) [inline], [static]</h3>
<p>General memory barrier for I/O device</p>

<p>Guarantees that the LOAD and STORE operations that precede the <b>rte_io_mb()</b> call are visible to I/O device or CPU before the LOAD and STORE operations that follow it.</p> <h3>void rte_io_wmb (void ) [inline], [static]</h3>
<p>Write memory barrier for I/O device</p>

<p>Guarantees that the STORE operations that precede the <b>rte_io_wmb()</b> call are visible to I/O device before the STORE operations that follow it.</p> <h3>void rte_io_rmb (void ) [inline], [static]</h3>
<p>Read memory barrier for IO device</p>

<p>Guarantees that the LOAD operations on I/O device that precede the <b>rte_io_rmb()</b> call are visible to CPU before the LOAD operations that follow it.</p> <h3>void rte_atomic_thread_fence (rte_memory_order memorder) [inline], [static]</h3>
<p>Synchronization fence between threads based on the specified memory order.</p> <h3>int rte_atomic16_cmpset (volatile uint16_t * dst, uint16_t exp, uint16_t src) [inline], [static]</h3>
<p>Atomic compare and set.</p>

<p>(atomic) equivalent to: if (*dst == exp) *dst = src (all 16-bit words)</p>

<p><b>Parameters</b></p>
<p><i>dst</i> The destination location into which the value will be written.
<br/>
<i>exp</i> The expected value.
<br/>
<i>src</i> The new value.</p>
<p><b>Returns</b></p>
<p>Non-zero on success; 0 on failure.</p> <h3>uint16_t rte_atomic16_exchange (volatile uint16_t * dst, uint16_t val) [inline], [static]</h3>
<p>Atomic exchange.</p>

<p>(atomic) equivalent to: ret = *dst *dst = val; return ret;</p>

<p><b>Parameters</b></p>
<p><i>dst</i> The destination location into which the value will be written.
<br/>
<i>val</i> The new value.</p>
<p><b>Returns</b></p>
<p>The original value at that location</p> <h3>void rte_atomic16_init (<b>rte_atomic16_t</b> * v) [inline], [static]</h3>
<p>Initialize an atomic counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p>Definition at line <b>243</b> of file <b>rte_atomic.h</b>.</p> <h3>int16_t rte_atomic16_read (const <b>rte_atomic16_t</b> * v) [inline], [static]</h3>
<p>Atomically read a 16-bit value from a counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>The value of the counter.</p>
<p>Definition at line <b>257</b> of file <b>rte_atomic.h</b>.</p> <h3>void rte_atomic16_set (<b>rte_atomic16_t</b> * v, int16_t new_value) [inline], [static]</h3>
<p>Atomically set a counter to a 16-bit value.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>new_value</i> The new value for the counter.</p>
<p>Definition at line <b>271</b> of file <b>rte_atomic.h</b>.</p> <h3>void rte_atomic16_add (<b>rte_atomic16_t</b> * v, int16_t inc) [inline], [static]</h3>
<p>Atomically add a 16-bit value to an atomic counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>inc</i> The value to be added to the counter.</p>
<p>Definition at line <b>285</b> of file <b>rte_atomic.h</b>.</p> <h3>void rte_atomic16_sub (<b>rte_atomic16_t</b> * v, int16_t dec) [inline], [static]</h3>
<p>Atomically subtract a 16-bit value from an atomic counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>dec</i> The value to be subtracted from the counter.</p>
<p>Definition at line <b>300</b> of file <b>rte_atomic.h</b>.</p> <h3>void rte_atomic16_inc (<b>rte_atomic16_t</b> * v) [inline], [static]</h3>
<p>Atomically increment a counter by one.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p> <h3>void rte_atomic16_dec (<b>rte_atomic16_t</b> * v) [inline], [static]</h3>
<p>Atomically decrement a counter by one.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p> <h3>int16_t rte_atomic16_add_return (<b>rte_atomic16_t</b> * v, int16_t inc) [inline], [static]</h3>
<p>Atomically add a 16-bit value to a counter and return the result.</p>

<p>Atomically adds the 16-bits value (inc) to the atomic counter (v) and returns the value of v after addition.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>inc</i> The value to be added to the counter.</p>
<p><b>Returns</b></p>
<p>The value of v after the addition.</p>
<p>Definition at line <b>354</b> of file <b>rte_atomic.h</b>.</p> <h3>int16_t rte_atomic16_sub_return (<b>rte_atomic16_t</b> * v, int16_t dec) [inline], [static]</h3>
<p>Atomically subtract a 16-bit value from a counter and return the result.</p>

<p>Atomically subtracts the 16-bit value (inc) from the atomic counter (v) and returns the value of v after the subtraction.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>dec</i> The value to be subtracted from the counter.</p>
<p><b>Returns</b></p>
<p>The value of v after the subtraction.</p>
<p>Definition at line <b>375</b> of file <b>rte_atomic.h</b>.</p> <h3>int rte_atomic16_inc_and_test (<b>rte_atomic16_t</b> * v) [inline], [static]</h3>
<p>Atomically increment a 16-bit counter by one and test.</p>

<p>Atomically increments the atomic counter (v) by one and returns true if the result is 0, or false in all other cases.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>True if the result after the increment operation is 0; false otherwise.</p> <h3>int rte_atomic16_dec_and_test (<b>rte_atomic16_t</b> * v) [inline], [static]</h3>
<p>Atomically decrement a 16-bit counter by one and test.</p>

<p>Atomically decrements the atomic counter (v) by one and returns true if the result is 0, or false in all other cases.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>True if the result after the decrement operation is 0; false otherwise.</p> <h3>int rte_atomic16_test_and_set (<b>rte_atomic16_t</b> * v) [inline], [static]</h3>
<p>Atomically test and set a 16-bit atomic counter.</p>

<p>If the counter value is already set, return 0 (failed). Otherwise, set the counter value to 1 and return 1 (success).</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>0 if failed; else 1, success.</p> <h3>void rte_atomic16_clear (<b>rte_atomic16_t</b> * v) [inline], [static]</h3>
<p>Atomically set a 16-bit counter to 0.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p>Definition at line <b>449</b> of file <b>rte_atomic.h</b>.</p> <h3>int rte_atomic32_cmpset (volatile uint32_t * dst, uint32_t exp, uint32_t src) [inline], [static]</h3>
<p>Atomic compare and set.</p>

<p>(atomic) equivalent to: if (*dst == exp) *dst = src (all 32-bit words)</p>

<p><b>Parameters</b></p>
<p><i>dst</i> The destination location into which the value will be written.
<br/>
<i>exp</i> The expected value.
<br/>
<i>src</i> The new value.</p>
<p><b>Returns</b></p>
<p>Non-zero on success; 0 on failure.</p> <h3>uint32_t rte_atomic32_exchange (volatile uint32_t * dst, uint32_t val) [inline], [static]</h3>
<p>Atomic exchange.</p>

<p>(atomic) equivalent to: ret = *dst *dst = val; return ret;</p>

<p><b>Parameters</b></p>
<p><i>dst</i> The destination location into which the value will be written.
<br/>
<i>val</i> The new value.</p>
<p><b>Returns</b></p>
<p>The original value at that location</p> <h3>void rte_atomic32_init (<b>rte_atomic32_t</b> * v) [inline], [static]</h3>
<p>Initialize an atomic counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p>Definition at line <b>528</b> of file <b>rte_atomic.h</b>.</p> <h3>int32_t rte_atomic32_read (const <b>rte_atomic32_t</b> * v) [inline], [static]</h3>
<p>Atomically read a 32-bit value from a counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>The value of the counter.</p>
<p>Definition at line <b>542</b> of file <b>rte_atomic.h</b>.</p> <h3>void rte_atomic32_set (<b>rte_atomic32_t</b> * v, int32_t new_value) [inline], [static]</h3>
<p>Atomically set a counter to a 32-bit value.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>new_value</i> The new value for the counter.</p>
<p>Definition at line <b>556</b> of file <b>rte_atomic.h</b>.</p> <h3>void rte_atomic32_add (<b>rte_atomic32_t</b> * v, int32_t inc) [inline], [static]</h3>
<p>Atomically add a 32-bit value to an atomic counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>inc</i> The value to be added to the counter.</p>
<p>Definition at line <b>570</b> of file <b>rte_atomic.h</b>.</p> <h3>void rte_atomic32_sub (<b>rte_atomic32_t</b> * v, int32_t dec) [inline], [static]</h3>
<p>Atomically subtract a 32-bit value from an atomic counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>dec</i> The value to be subtracted from the counter.</p>
<p>Definition at line <b>585</b> of file <b>rte_atomic.h</b>.</p> <h3>void rte_atomic32_inc (<b>rte_atomic32_t</b> * v) [inline], [static]</h3>
<p>Atomically increment a counter by one.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p> <h3>void rte_atomic32_dec (<b>rte_atomic32_t</b> * v) [inline], [static]</h3>
<p>Atomically decrement a counter by one.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p> <h3>int32_t rte_atomic32_add_return (<b>rte_atomic32_t</b> * v, int32_t inc) [inline], [static]</h3>
<p>Atomically add a 32-bit value to a counter and return the result.</p>

<p>Atomically adds the 32-bits value (inc) to the atomic counter (v) and returns the value of v after addition.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>inc</i> The value to be added to the counter.</p>
<p><b>Returns</b></p>
<p>The value of v after the addition.</p>
<p>Definition at line <b>639</b> of file <b>rte_atomic.h</b>.</p> <h3>int32_t rte_atomic32_sub_return (<b>rte_atomic32_t</b> * v, int32_t dec) [inline], [static]</h3>
<p>Atomically subtract a 32-bit value from a counter and return the result.</p>

<p>Atomically subtracts the 32-bit value (inc) from the atomic counter (v) and returns the value of v after the subtraction.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>dec</i> The value to be subtracted from the counter.</p>
<p><b>Returns</b></p>
<p>The value of v after the subtraction.</p>
<p>Definition at line <b>660</b> of file <b>rte_atomic.h</b>.</p> <h3>int rte_atomic32_inc_and_test (<b>rte_atomic32_t</b> * v) [inline], [static]</h3>
<p>Atomically increment a 32-bit counter by one and test.</p>

<p>Atomically increments the atomic counter (v) by one and returns true if the result is 0, or false in all other cases.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>True if the result after the increment operation is 0; false otherwise.</p> <h3>int rte_atomic32_dec_and_test (<b>rte_atomic32_t</b> * v) [inline], [static]</h3>
<p>Atomically decrement a 32-bit counter by one and test.</p>

<p>Atomically decrements the atomic counter (v) by one and returns true if the result is 0, or false in all other cases.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>True if the result after the decrement operation is 0; false otherwise.</p> <h3>int rte_atomic32_test_and_set (<b>rte_atomic32_t</b> * v) [inline], [static]</h3>
<p>Atomically test and set a 32-bit atomic counter.</p>

<p>If the counter value is already set, return 0 (failed). Otherwise, set the counter value to 1 and return 1 (success).</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>0 if failed; else 1, success.</p> <h3>void rte_atomic32_clear (<b>rte_atomic32_t</b> * v) [inline], [static]</h3>
<p>Atomically set a 32-bit counter to 0.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p>Definition at line <b>734</b> of file <b>rte_atomic.h</b>.</p> <h3>int rte_atomic64_cmpset (volatile uint64_t * dst, uint64_t exp, uint64_t src) [inline], [static]</h3>
<p>An atomic compare and set function used by the mutex functions. (atomic) equivalent to: if (*dst == exp) *dst = src (all 64-bit words)</p>

<p><b>Parameters</b></p>
<p><i>dst</i> The destination into which the value will be written.
<br/>
<i>exp</i> The expected value.
<br/>
<i>src</i> The new value.</p>
<p><b>Returns</b></p>
<p>Non-zero on success; 0 on failure.</p> <h3>uint64_t rte_atomic64_exchange (volatile uint64_t * dst, uint64_t val) [inline], [static]</h3>
<p>Atomic exchange.</p>

<p>(atomic) equivalent to: ret = *dst *dst = val; return ret;</p>

<p><b>Parameters</b></p>
<p><i>dst</i> The destination location into which the value will be written.
<br/>
<i>val</i> The new value.</p>
<p><b>Returns</b></p>
<p>The original value at that location</p> <h3>void rte_atomic64_init (<b>rte_atomic64_t</b> * v) [inline], [static]</h3>
<p>Initialize the atomic counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p> <h3>int64_t rte_atomic64_read (<b>rte_atomic64_t</b> * v) [inline], [static]</h3>
<p>Atomically read a 64-bit counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>The value of the counter.</p> <h3>void rte_atomic64_set (<b>rte_atomic64_t</b> * v, int64_t new_value) [inline], [static]</h3>
<p>Atomically set a 64-bit counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>new_value</i> The new value of the counter.</p> <h3>void rte_atomic64_add (<b>rte_atomic64_t</b> * v, int64_t inc) [inline], [static]</h3>
<p>Atomically add a 64-bit value to a counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>inc</i> The value to be added to the counter.</p> <h3>void rte_atomic64_sub (<b>rte_atomic64_t</b> * v, int64_t dec) [inline], [static]</h3>
<p>Atomically subtract a 64-bit value from a counter.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>dec</i> The value to be subtracted from the counter.</p> <h3>void rte_atomic64_inc (<b>rte_atomic64_t</b> * v) [inline], [static]</h3>
<p>Atomically increment a 64-bit counter by one and test.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p> <h3>void rte_atomic64_dec (<b>rte_atomic64_t</b> * v) [inline], [static]</h3>
<p>Atomically decrement a 64-bit counter by one and test.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p> <h3>int64_t rte_atomic64_add_return (<b>rte_atomic64_t</b> * v, int64_t inc) [inline], [static]</h3>
<p>Add a 64-bit value to an atomic counter and return the result.</p>

<p>Atomically adds the 64-bit value (inc) to the atomic counter (v) and returns the value of v after the addition.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>inc</i> The value to be added to the counter.</p>
<p><b>Returns</b></p>
<p>The value of v after the addition.</p> <h3>int64_t rte_atomic64_sub_return (<b>rte_atomic64_t</b> * v, int64_t dec) [inline], [static]</h3>
<p>Subtract a 64-bit value from an atomic counter and return the result.</p>

<p>Atomically subtracts the 64-bit value (dec) from the atomic counter (v) and returns the value of v after the subtraction.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.
<br/>
<i>dec</i> The value to be subtracted from the counter.</p>
<p><b>Returns</b></p>
<p>The value of v after the subtraction.</p> <h3>int rte_atomic64_inc_and_test (<b>rte_atomic64_t</b> * v) [inline], [static]</h3>
<p>Atomically increment a 64-bit counter by one and test.</p>

<p>Atomically increments the atomic counter (v) by one and returns true if the result is 0, or false in all other cases.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>True if the result after the addition is 0; false otherwise.</p> <h3>int rte_atomic64_dec_and_test (<b>rte_atomic64_t</b> * v) [inline], [static]</h3>
<p>Atomically decrement a 64-bit counter by one and test.</p>

<p>Atomically decrements the atomic counter (v) by one and returns true if the result is 0, or false in all other cases.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>True if the result after subtraction is 0; false otherwise.</p> <h3>int rte_atomic64_test_and_set (<b>rte_atomic64_t</b> * v) [inline], [static]</h3>
<p>Atomically test and set a 64-bit atomic counter.</p>

<p>If the counter value is already set, return 0 (failed). Otherwise, set the counter value to 1 and return 1 (success).</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p>
<p><b>Returns</b></p>
<p>0 if failed; else 1, success.</p> <h3>void rte_atomic64_clear (<b>rte_atomic64_t</b> * v) [inline], [static]</h3>
<p>Atomically set a 64-bit counter to 0.</p>

<p><b>Parameters</b></p>
<p><i>v</i> A pointer to the atomic counter.</p> <h3>struct __rte_aligned (16 )</h3>
<p>128-bit integer structure.</p>
<p>Definition at line <b>1085</b> of file <b>rte_atomic.h</b>.</p> <h3>int rte_atomic128_cmp_exchange (rte_int128_t * dst, rte_int128_t * exp, const rte_int128_t * src, unsigned int weak, int success, int failure) [inline], [static]</h3>
<p>An atomic compare and set function used by the mutex functions. (Atomically) Equivalent to:</p>

<pre>if (*dst == *exp)
  *dst = *src
else
  *exp = *dst
</pre>
<p><b>Note</b></p>
<p>This function is currently available for the x86-64 and aarch64 platforms.</p>
<p>The success and failure arguments must be one of the __ATOMIC_* values defined in the C++11 standard. For details on their behavior, refer to the standard.</p> <p><b>Parameters</b></p>
<p><i>dst</i> The destination into which the value will be written.
<br/>
<i>exp</i> Pointer to the expected value. If the operation fails, this memory is updated with the actual value.
<br/>
<i>src</i> Pointer to the new value.
<br/>
<i>weak</i> A value of true allows the comparison to spuriously fail and allows the 'exp' update to occur non-atomically (i.e. a torn read may occur). Implementations may ignore this argument and only implement the strong variant.
<br/>
<i>success</i> If successful, the operation's memory behavior conforms to this (or a stronger) model.
<br/>
<i>failure</i> If unsuccessful, the operation's memory behavior conforms to this (or a stronger) model. This argument cannot be rte_memory_order_release, rte_memory_order_acq_rel, or a stronger model than success.</p>
<p><b>Returns</b></p>
<p>Non-zero on success; 0 on failure.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
