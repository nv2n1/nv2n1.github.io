---
title: "rte_mempool_cache(3)"
name: "rte_mempool_cache"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool_cache/"
description: "rte_mempool_cache"
---

<p>rte_mempool_cache</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t size uint32_t flushthresh uint32_t len void * objs [RTE_MEMPOOL_CACHE_MAX_SIZE *2]</p><h2>Detailed Description</h2>
<p>A structure that stores a per-core object cache.</p>
<p>Definition at line <b>90</b> of file <b>rte_mempool.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t size</h3>
<p>Size of the cache</p>
<p>Definition at line <b>91</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t flushthresh</h3>
<p>Threshold before we flush excess elements</p>
<p>Definition at line <b>92</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t len</h3>
<p>Current cache count</p>
<p>Definition at line <b>93</b> of file <b>rte_mempool.h</b>.</p> <h3>void* objs[RTE_MEMPOOL_CACHE_MAX_SIZE *2]</h3>
<p>Cache objects</p>

<p>Cache is allocated to this size to allow it to overflow in certain cases to avoid needless emptying of cache.</p>
<p>Definition at line <b>113</b> of file <b>rte_mempool.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
