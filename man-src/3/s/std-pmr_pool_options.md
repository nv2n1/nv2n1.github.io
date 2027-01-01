---
title: "std::pmr_pool_options(3)"
name: "std-pmr_pool_options"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-pmr_pool_options/"
description: "std::pmr::pool_options – Parameters for tuning a pool resource's behaviour."
---

<p>std::pmr::pool_options – Parameters for tuning a pool resource's behaviour.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;memory_resource&gt;</code></pre><h3>Public Attributes</h3><p>size_t largest_required_pool_block size_t max_blocks_per_chunk Upper limit on number of blocks in a chunk.</p><h2>Detailed Description</h2>
<p>Parameters for tuning a pool resource's behaviour.</p> <h2>Member Data Documentation</h2> <h3>size_t std::pmr::pool_options::max_blocks_per_chunk</h3>
<p>Upper limit on number of blocks in a chunk. A lower value prevents allocating huge chunks that could remain mostly unused, but means pools will need to replenished more frequently.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
