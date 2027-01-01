---
title: "__gnu_parallel::_DRandomShufflingGlobalData(3)"
name: "__gnu_parallel-_drandomshufflingglobaldata"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_drandomshufflingglobaldata/"
description: "__gnu_parallel::_DRandomShufflingGlobalData< _RAIter > – Data known to every thread participating in __gnu_parallel::__parallel_random_shuffle()."
---

<p>__gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt; – Data known to every thread participating in __gnu_parallel::__parallel_random_shuffle().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random_shuffle.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _TraitsType::difference_type _DifferenceType
typedef std::iterator_traits&lt; _RAIter &gt; _TraitsType
typedef _TraitsType::value_type _ValueType</code></pre><h3>Public Member Functions</h3><p>_DRandomShufflingGlobalData (_RAIter &amp;__source) Constructor.</p><h3>Public Attributes</h3><p>_ThreadIndex * _M_bin_proc Number of the thread that will further process the corresponding bin. _DifferenceType ** _M_dist Two-dimensional array to hold the thread-bin distribution. int _M_num_bins Number of bins to distribute to. int _M_num_bits Number of bits needed to address the bins. _RAIter &amp; _M_source Begin iterator of the __source. _DifferenceType * _M_starts Start indexes of the threads' __chunks. _ValueType ** _M_temporaries Temporary arrays for each thread.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RAIter&gt;</h3>
<p>struct __gnu_parallel::_DRandomShufflingGlobalData&lt; _RAIter &gt;&quot;Data known to every thread participating in __gnu_parallel::__parallel_random_shuffle().</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _RAIter&gt; <b>__gnu_parallel::_DRandomShufflingGlobalData</b>&lt; _RAIter &gt;::_DRandomShufflingGlobalData (_RAIter &amp; __source) [inline]</h3>
<p>Constructor.</p>
<p>References <b>_M_source</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _RAIter&gt; <b>_ThreadIndex</b>* <b>__gnu_parallel::_DRandomShufflingGlobalData</b>&lt; _RAIter &gt;::_M_bin_proc</h3>
<p>Number of the thread that will further process the corresponding bin.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; _DifferenceType** <b>__gnu_parallel::_DRandomShufflingGlobalData</b>&lt; _RAIter &gt;::_M_dist</h3>
<p>Two-dimensional array to hold the thread-bin distribution. Dimensions (_M_num_threads + 1) __x (_M_num_bins + 1).</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; int <b>__gnu_parallel::_DRandomShufflingGlobalData</b>&lt; _RAIter &gt;::_M_num_bins</h3>
<p>Number of bins to distribute to.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; int <b>__gnu_parallel::_DRandomShufflingGlobalData</b>&lt; _RAIter &gt;::_M_num_bits</h3>
<p>Number of bits needed to address the bins.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; _RAIter&amp; <b>__gnu_parallel::_DRandomShufflingGlobalData</b>&lt; _RAIter &gt;::_M_source</h3>
<p>Begin iterator of the __source.</p>
<p>Referenced by <b>_DRandomShufflingGlobalData()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; _DifferenceType* <b>__gnu_parallel::_DRandomShufflingGlobalData</b>&lt; _RAIter &gt;::_M_starts</h3>
<p>Start indexes of the threads' __chunks.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; _ValueType** <b>__gnu_parallel::_DRandomShufflingGlobalData</b>&lt; _RAIter &gt;::_M_temporaries</h3>
<p>Temporary arrays for each thread.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_random_shuffle_drs()</b>, and <b>__gnu_parallel::__parallel_random_shuffle_drs_pu()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
