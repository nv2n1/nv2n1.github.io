---
title: "rte_write32_wc_relaxed(3)"
name: "rte_write32_wc_relaxed"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_write32_wc_relaxed/"
description: "rte_io.h"
---

<p>rte_io.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_atomic.h&gt;</code></pre><h3>Functions</h3><pre><code>static uint8_t rte_read8_relaxed (const volatile void *addr)
static uint16_t rte_read16_relaxed (const volatile void *addr)
static uint32_t rte_read32_relaxed (const volatile void *addr)
static uint64_t rte_read64_relaxed (const volatile void *addr)
static void rte_write8_relaxed (uint8_t value, volatile void *addr)
static void rte_write16_relaxed (uint16_t value, volatile void *addr)
static void rte_write32_relaxed (uint32_t value, volatile void *addr)
static void rte_write64_relaxed (uint64_t value, volatile void *addr)
static uint8_t rte_read8 (const volatile void *addr)
static uint16_t rte_read16 (const volatile void *addr)
static uint32_t rte_read32 (const volatile void *addr)
static uint64_t rte_read64 (const volatile void *addr)
static void rte_write8 (uint8_t value, volatile void *addr)
static void rte_write16 (uint16_t value, volatile void *addr)
static void rte_write32 (uint32_t value, volatile void *addr)
static void rte_write64 (uint64_t value, volatile void *addr)
static __rte_experimental void rte_write32_wc (uint32_t value, volatile void *addr)
static __rte_experimental void rte_write32_wc_relaxed (uint32_t value, volatile void *addr)</code></pre><h2>Detailed Description</h2>
<p>I/O device memory operations</p>

<p>This file defines the generic API for I/O device memory read/write operations</p>
<p>Definition in file <b>rte_io.h</b>.</p> <h2>Function Documentation</h2> <h3><b>__rte_always_inline</b> uint8_t rte_read8_relaxed (const volatile void * addr) [inline], [static]</h3>
<p>Read a 8-bit value from I/O device memory address <i>addr</i>.</p>

<p>The relaxed version does not have additional I/O memory barrier, useful in accessing the device registers of integrated controllers which implicitly strongly ordered with respect to memory access.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> I/O memory address to read the value from</p>
<p><b>Returns</b></p>
<p>read value</p>
<p>Definition at line <b>276</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> uint16_t rte_read16_relaxed (const volatile void * addr) [inline], [static]</h3>
<p>Read a 16-bit value from I/O device memory address <i>addr</i>.</p>

<p>The relaxed version does not have additional I/O memory barrier, useful in accessing the device registers of integrated controllers which implicitly strongly ordered with respect to memory access.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> I/O memory address to read the value from</p>
<p><b>Returns</b></p>
<p>read value</p>
<p>Definition at line <b>282</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> uint32_t rte_read32_relaxed (const volatile void * addr) [inline], [static]</h3>
<p>Read a 32-bit value from I/O device memory address <i>addr</i>.</p>

<p>The relaxed version does not have additional I/O memory barrier, useful in accessing the device registers of integrated controllers which implicitly strongly ordered with respect to memory access.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> I/O memory address to read the value from</p>
<p><b>Returns</b></p>
<p>read value</p>
<p>Definition at line <b>288</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> uint64_t rte_read64_relaxed (const volatile void * addr) [inline], [static]</h3>
<p>Read a 64-bit value from I/O device memory address <i>addr</i>.</p>

<p>The relaxed version does not have additional I/O memory barrier, useful in accessing the device registers of integrated controllers which implicitly strongly ordered with respect to memory access.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> I/O memory address to read the value from</p>
<p><b>Returns</b></p>
<p>read value</p>
<p>Definition at line <b>294</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write8_relaxed (uint8_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 8-bit value to I/O device memory address <i>addr</i>.</p>

<p>The relaxed version does not have additional I/O memory barrier, useful in accessing the device registers of integrated controllers which implicitly strongly ordered with respect to memory access.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>300</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write16_relaxed (uint16_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 16-bit value to I/O device memory address <i>addr</i>.</p>

<p>The relaxed version does not have additional I/O memory barrier, useful in accessing the device registers of integrated controllers which implicitly strongly ordered with respect to memory access.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>306</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write32_relaxed (uint32_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 32-bit value to I/O device memory address <i>addr</i>.</p>

<p>The relaxed version does not have additional I/O memory barrier, useful in accessing the device registers of integrated controllers which implicitly strongly ordered with respect to memory access.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>312</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write64_relaxed (uint64_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 64-bit value to I/O device memory address <i>addr</i>.</p>

<p>The relaxed version does not have additional I/O memory barrier, useful in accessing the device registers of integrated controllers which implicitly strongly ordered with respect to memory access.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>318</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> uint8_t rte_read8 (const volatile void * addr) [inline], [static]</h3>
<p>Read a 8-bit value from I/O device memory address <i>addr</i>.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> I/O memory address to read the value from</p>
<p><b>Returns</b></p>
<p>read value</p>
<p>Definition at line <b>324</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> uint16_t rte_read16 (const volatile void * addr) [inline], [static]</h3>
<p>Read a 16-bit value from I/O device memory address <i>addr</i>.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> I/O memory address to read the value from</p>
<p><b>Returns</b></p>
<p>read value</p>
<p>Definition at line <b>333</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> uint32_t rte_read32 (const volatile void * addr) [inline], [static]</h3>
<p>Read a 32-bit value from I/O device memory address <i>addr</i>.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> I/O memory address to read the value from</p>
<p><b>Returns</b></p>
<p>read value</p>
<p>Definition at line <b>342</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> uint64_t rte_read64 (const volatile void * addr) [inline], [static]</h3>
<p>Read a 64-bit value from I/O device memory address <i>addr</i>.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> I/O memory address to read the value from</p>
<p><b>Returns</b></p>
<p>read value</p>
<p>Definition at line <b>351</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write8 (uint8_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 8-bit value to I/O device memory address <i>addr</i>.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>360</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write16 (uint16_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 16-bit value to I/O device memory address <i>addr</i>.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>367</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write32 (uint32_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 32-bit value to I/O device memory address <i>addr</i>.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>374</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write64 (uint64_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 64-bit value to I/O device memory address <i>addr</i>.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>381</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write32_wc (uint32_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 32-bit value to I/O device memory address addr using write combining memory write protocol. Depending on the platform write combining may not be available and/or may be treated as a hint and the behavior may fallback to a regular store.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>389</b> of file <b>rte_io.h</b>.</p> <h3><b>__rte_always_inline</b> void rte_write32_wc_relaxed (uint32_t value, volatile void * addr) [inline], [static]</h3>
<p>Write a 32-bit value to I/O device memory address addr using write combining memory write protocol. Depending on the platform write combining may not be available and/or may be treated as a hint and the behavior may fallback to a regular store.</p>

<p>The relaxed version does not have additional I/O memory barrier, useful in accessing the device registers of integrated controllers which implicitly strongly ordered with respect to memory access.</p>

<p><b>Parameters</b></p>
<p><i>value</i> Value to write
<br/>
<i>addr</i> I/O memory address to write the value to</p>
<p>Definition at line <b>395</b> of file <b>rte_io.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
