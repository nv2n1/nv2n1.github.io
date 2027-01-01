---
title: "__gnu_parallel::_SamplingSorter(3)"
name: "__gnu_parallel-_samplingsorter"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_samplingsorter/"
description: "__gnu_parallel::_SamplingSorter< __stable, _RAIter, _StrictWeakOrdering > – Stable sorting functor."
---

<p>__gnu_parallel::_SamplingSorter&lt; __stable, _RAIter, _StrictWeakOrdering &gt; – Stable sorting functor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;multiway_merge.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>void operator() (_RAIter __first, _RAIter __last, _StrictWeakOrdering __comp)</code></pre><h2>Detailed Description</h2> <h3>template&lt;bool __stable, class _RAIter, class _StrictWeakOrdering&gt;</h3>
<p>struct __gnu_parallel::_SamplingSorter&lt; __stable, _RAIter, _StrictWeakOrdering &gt;&quot;Stable sorting functor.</p>
<p>Used to reduce code instanciation in multiway_merge_sampling_splitting.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
