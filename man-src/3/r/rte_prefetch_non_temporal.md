---
title: "rte_prefetch_non_temporal(3)"
name: "rte_prefetch_non_temporal"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_prefetch_non_temporal/"
description: "rte_prefetch.h"
---

<p>rte_prefetch.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;</code></pre><h3>Functions</h3><pre><code>static void rte_prefetch0 (const volatile void *p)
static void rte_prefetch1 (const volatile void *p)
static void rte_prefetch2 (const volatile void *p)
static void rte_prefetch_non_temporal (const volatile void *p)
static __rte_experimental void rte_prefetch0_write (const void *p)
static __rte_experimental void rte_prefetch1_write (const void *p)
static __rte_experimental void rte_prefetch2_write (const void *p)
static __rte_experimental void rte_cldemote (const volatile void *p)</code></pre><h2>Detailed Description</h2>
<p>Prefetch operations.</p>

<p>This file defines an API for prefetch macros / inline-functions, which are architecture-dependent. Prefetching occurs when a processor requests an instruction or data from memory to cache before it is actually needed, potentially speeding up the execution of the program.</p>
<p>Definition in file <b>rte_prefetch.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_prefetch0 (const volatile void * p) [inline], [static]</h3>
<p>Prefetch a cache line into all cache levels.</p>
<p><b>Parameters</b></p>
<p><i>p</i> Address to prefetch</p> <h3>void rte_prefetch1 (const volatile void * p) [inline], [static]</h3>
<p>Prefetch a cache line into all cache levels except the 0th cache level.</p>
<p><b>Parameters</b></p>
<p><i>p</i> Address to prefetch</p> <h3>void rte_prefetch2 (const volatile void * p) [inline], [static]</h3>
<p>Prefetch a cache line into all cache levels except the 0th and 1th cache levels.</p>
<p><b>Parameters</b></p>
<p><i>p</i> Address to prefetch</p> <h3>void rte_prefetch_non_temporal (const volatile void * p) [inline], [static]</h3>
<p>Prefetch a cache line into all cache levels (non-temporal/transient version)</p>

<p>The non-temporal prefetch is intended as a prefetch hint that processor will use the prefetched data only once or short period, unlike the <b>rte_prefetch0()</b> function which imply that prefetched data to use repeatedly.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Address to prefetch</p> <h3>__rte_experimental void rte_prefetch0_write (const void * p) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Prefetch a cache line into all cache levels, with intention to write. This prefetch variant hints to the CPU that the program is expecting to write to the cache line being prefetched.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Address to prefetch</p>
<p>Definition at line <b>72</b> of file <b>rte_prefetch.h</b>.</p> <h3>__rte_experimental void rte_prefetch1_write (const void * p) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Prefetch a cache line into all cache levels, except the 0th, with intention to write. This prefetch variant hints to the CPU that the program is expecting to write to the cache line being prefetched.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Address to prefetch</p>
<p>Definition at line <b>97</b> of file <b>rte_prefetch.h</b>.</p> <h3>__rte_experimental void rte_prefetch2_write (const void * p) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Prefetch a cache line into all cache levels, except the 0th and 1st, with intention to write. This prefetch variant hints to the CPU that the program is expecting to write to the cache line being prefetched.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Address to prefetch</p>
<p>Definition at line <b>122</b> of file <b>rte_prefetch.h</b>.</p> <h3>__rte_experimental void rte_cldemote (const volatile void * p) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Demote a cache line to a more distant level of cache from the processor. CLDEMOTE hints to hardware to move (demote) a cache line from the closest to the processor to a level more distant from the processor. It is a hint and not guaranteed. rte_cldemote is intended to move the cache line to the more remote cache, where it expects sharing to be efficient and to indicate that a line may be accessed by a different core in the future.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Address to demote</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
