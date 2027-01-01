---
title: "__gnu_parallel::_DRSSorterPU(3)"
name: "__gnu_parallel-_drssorterpu"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_drssorterpu/"
description: "__gnu_parallel::_DRSSorterPU< _RAIter, _RandomNumberGenerator > – Local data for a thread participating in __gnu_parallel::__parallel_random_shuffle()."
---

<p>__gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt; – Local data for a thread participating in __gnu_parallel::__parallel_random_shuffle().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random_shuffle.h&gt;</code></pre><h3>Public Attributes</h3><p>_BinIndex __bins_end End index for bins taken care of by this thread. _BinIndex _M_bins_begin Begin index for bins taken care of by this thread. int _M_num_threads Number of threads participating in total. _DRandomShufflingGlobalData&lt; _RAIter &gt; * _M_sd Pointer to global data. uint32_t _M_seed Random _M_seed for this thread.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt;</h3>
<p>struct __gnu_parallel::_DRSSorterPU&lt; _RAIter, _RandomNumberGenerator &gt;&quot;Local data for a thread participating in __gnu_parallel::__parallel_random_shuffle().</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; <b>_BinIndex</b> <b>__gnu_parallel::_DRSSorterPU</b>&lt; _RAIter, _RandomNumberGenerator &gt;::__bins_end</h3>
<p>End index for bins taken care of by this thread.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>.</p> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; <b>_BinIndex</b> <b>__gnu_parallel::_DRSSorterPU</b>&lt; _RAIter, _RandomNumberGenerator &gt;::_M_bins_begin</h3>
<p>Begin index for bins taken care of by this thread.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; int <b>__gnu_parallel::_DRSSorterPU</b>&lt; _RAIter, _RandomNumberGenerator &gt;::_M_num_threads</h3>
<p>Number of threads participating in total.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; <b>_DRandomShufflingGlobalData</b>&lt;_RAIter&gt;* <b>__gnu_parallel::_DRSSorterPU</b>&lt; _RAIter, _RandomNumberGenerator &gt;::_M_sd</h3>
<p>Pointer to global data.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p> <h3>template&lt;typename _RAIter, typename _RandomNumberGenerator&gt; uint32_t <b>__gnu_parallel::_DRSSorterPU</b>&lt; _RAIter, _RandomNumberGenerator &gt;::_M_seed</h3>
<p>Random _M_seed for this thread.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
