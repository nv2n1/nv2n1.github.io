---
title: "rte_wait_until_equal_64(3)"
name: "rte_wait_until_equal_64"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_wait_until_equal_64/"
description: "rte_pause.h"
---

<p>rte_pause.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;assert.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_atomic.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Functions</h3><pre><code>static void rte_pause (void)
static __rte_always_inline void rte_wait_until_equal_16 (volatile uint16_t *addr, uint16_t expected, rte_memory_order memorder)
static __rte_always_inline void rte_wait_until_equal_32 (volatile uint32_t *addr, uint32_t expected, rte_memory_order memorder)
static __rte_always_inline void rte_wait_until_equal_64 (volatile uint64_t *addr, uint64_t expected, rte_memory_order memorder)</code></pre><h2>Detailed Description</h2>
<p>CPU pause operation.</p>
<p>Definition in file <b>rte_pause.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_pause (void ) [inline], [static]</h3>
<p>Pause CPU execution for a short while</p>

<p>This call is intended for tight loops which poll a shared resource or wait for an event. A short pause within the loop may reduce the power consumption.</p> <h3><b>__rte_always_inline</b> void rte_wait_until_equal_16 (volatile uint16_t * addr, uint16_t expected, rte_memory_order memorder) [static]</h3>
<p>Wait for *addr to be updated with a 16-bit expected value, with a relaxed memory ordering model meaning the loads around this API can be reordered.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the memory location.
<br/>
<i>expected</i> A 16-bit expected value to be in the memory location.
<br/>
<i>memorder</i> Two different memory orders that can be specified: rte_memory_order_acquire and rte_memory_order_relaxed.</p>
<p>Definition at line <b>84</b> of file <b>rte_pause.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_wait_until_equal_32 (volatile uint32_t * addr, uint32_t expected, rte_memory_order memorder) [static]</h3>
<p>Wait for *addr to be updated with a 32-bit expected value, with a relaxed memory ordering model meaning the loads around this API can be reordered.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the memory location.
<br/>
<i>expected</i> A 32-bit expected value to be in the memory location.
<br/>
<i>memorder</i> Two different memory orders that can be specified: rte_memory_order_acquire and rte_memory_order_relaxed.</p>
<p>Definition at line <b>95</b> of file <b>rte_pause.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_wait_until_equal_64 (volatile uint64_t * addr, uint64_t expected, rte_memory_order memorder) [static]</h3>
<p>Wait for *addr to be updated with a 64-bit expected value, with a relaxed memory ordering model meaning the loads around this API can be reordered.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to the memory location.
<br/>
<i>expected</i> A 64-bit expected value to be in the memory location.
<br/>
<i>memorder</i> Two different memory orders that can be specified: rte_memory_order_acquire and rte_memory_order_relaxed.</p>
<p>Definition at line <b>106</b> of file <b>rte_pause.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
