---
title: "__gnu_parallel::__multiway_merge_3_variant_sentinel_switch(3)"
name: "__gnu_parallel-__multiway_merge_3_variant_sentinel_switch"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__multiway_merge_3_variant_sentinel_switch/"
description: "__gnu_parallel::__multiway_merge_3_variant_sentinel_switch< __sentinels, _RAIterIterator, _RAIter3, _DifferenceTp, _Compare > – Switch for 3-way merging with __sentinels turned off."
---

<p>__gnu_parallel::__multiway_merge_3_variant_sentinel_switch&lt; __sentinels, _RAIterIterator, _RAIter3, _DifferenceTp, _Compare &gt; – Switch for 3-way merging with __sentinels turned off.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;multiway_merge.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>_RAIter3 operator() (_RAIterIterator __seqs_begin, _RAIterIterator __seqs_end, _RAIter3 __target, _DifferenceTp __length, _Compare __comp)</code></pre><h2>Detailed Description</h2> <h3>template&lt;bool __sentinels, typename _RAIterIterator, typename _RAIter3, typename _DifferenceTp, typename _Compare&gt;</h3>
<p>struct __gnu_parallel::__multiway_merge_3_variant_sentinel_switch&lt; __sentinels, _RAIterIterator, _RAIter3, _DifferenceTp, _Compare &gt;&quot;Switch for 3-way merging with __sentinels turned off.</p>
<p>Note that 3-way merging is always stable!</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
