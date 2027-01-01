---
title: "__gnu_parallel::__multiway_merge_k_variant_sentinel_switch(3)"
name: "__gnu_parallel-__multiway_merge_k_variant_sentinel_switch"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__multiway_merge_k_variant_sentinel_switch/"
description: "__gnu_parallel::__multiway_merge_k_variant_sentinel_switch< __sentinels, __stable, _RAIterIterator, _RAIter3, _DifferenceTp, _Compare > – Switch for k-way merging with __sentinels turned on."
---

<p>__gnu_parallel::__multiway_merge_k_variant_sentinel_switch&lt; __sentinels, __stable, _RAIterIterator, _RAIter3, _DifferenceTp, _Compare &gt; – Switch for k-way merging with __sentinels turned on.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;multiway_merge.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>_RAIter3 operator() (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, const typename std::iterator_traits&lt; typename std::iterator_traits&lt; _RAIterIterator &gt;::value_type::first_type &gt;::value_type &amp;__sentinel, _DifferenceTp __length, _Compare __comp)</code></pre><h2>Detailed Description</h2> <h3>template&lt;bool __sentinels, bool __stable, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt;</h3>
<p>struct __gnu_parallel::__multiway_merge_k_variant_sentinel_switch&lt; __sentinels, __stable, _RAIterIterator, _RAIter3, _DifferenceTp, _Compare &gt;&quot;Switch for k-way merging with __sentinels turned on.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
