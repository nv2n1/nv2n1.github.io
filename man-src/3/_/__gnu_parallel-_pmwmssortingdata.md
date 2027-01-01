---
title: "__gnu_parallel::_PMWMSSortingData(3)"
name: "__gnu_parallel-_pmwmssortingdata"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_pmwmssortingdata/"
description: "__gnu_parallel::_PMWMSSortingData< _RAIter > – Data accessed by all threads."
---

<p>__gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt; – Data accessed by all threads.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;multiway_mergesort.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _TraitsType::difference_type _DifferenceType
typedef std::iterator_traits&lt; _RAIter &gt; _TraitsType
typedef _TraitsType::value_type _ValueType</code></pre><h3>Public Attributes</h3><p>_ThreadIndex _M_num_threads Number of threads involved. _DifferenceType * _M_offsets Offsets to add to the found positions. std::vector&lt; _Piece&lt; _DifferenceType &gt; &gt; * _M_pieces Pieces of data to merge [thread][__sequence]. _ValueType * _M_samples Samples. _RAIter _M_source Input __begin. _DifferenceType * _M_starts Start indices, per thread. _ValueType ** _M_temporary Storage in which to sort.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RAIter&gt;</h3>
<p>struct __gnu_parallel::_PMWMSSortingData&lt; _RAIter &gt;&quot;Data accessed by all threads.</p>
<p>PMWMS = parallel multiway mergesort</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _RAIter&gt; <b>_ThreadIndex</b> <b>__gnu_parallel::_PMWMSSortingData</b>&lt; _RAIter &gt;::_M_num_threads</h3>
<p>Number of threads involved.</p>
<p>Referenced by <b>__gnu_parallel::parallel_sort_mwms()</b>, and <b>__gnu_parallel::parallel_sort_mwms_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; _DifferenceType* <b>__gnu_parallel::_PMWMSSortingData</b>&lt; _RAIter &gt;::_M_offsets</h3>
<p>Offsets to add to the found positions.</p>
<p>Referenced by <b>__gnu_parallel::parallel_sort_mwms()</b>.</p> <h3>template&lt;typename _RAIter&gt; <b>std::vector</b>&lt;<b>_Piece</b>&lt;_DifferenceType&gt; &gt;* <b>__gnu_parallel::_PMWMSSortingData</b>&lt; _RAIter &gt;::_M_pieces</h3>
<p>Pieces of data to merge [thread][__sequence].</p>
<p>Referenced by <b>__gnu_parallel::parallel_sort_mwms()</b>, and <b>__gnu_parallel::parallel_sort_mwms_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; _ValueType* <b>__gnu_parallel::_PMWMSSortingData</b>&lt; _RAIter &gt;::_M_samples</h3>
<p>Samples.</p>
<p>Referenced by <b>__gnu_parallel::__determine_samples()</b>, and <b>__gnu_parallel::parallel_sort_mwms()</b>.</p> <h3>template&lt;typename _RAIter&gt; _RAIter <b>__gnu_parallel::_PMWMSSortingData</b>&lt; _RAIter &gt;::_M_source</h3>
<p>Input __begin.</p>
<p>Referenced by <b>__gnu_parallel::__determine_samples()</b>, <b>__gnu_parallel::parallel_sort_mwms()</b>, and <b>__gnu_parallel::parallel_sort_mwms_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; _DifferenceType* <b>__gnu_parallel::_PMWMSSortingData</b>&lt; _RAIter &gt;::_M_starts</h3>
<p>Start indices, per thread.</p>
<p>Referenced by <b>__gnu_parallel::__determine_samples()</b>, <b>__gnu_parallel::parallel_sort_mwms()</b>, and <b>__gnu_parallel::parallel_sort_mwms_pu()</b>.</p> <h3>template&lt;typename _RAIter&gt; _ValueType** <b>__gnu_parallel::_PMWMSSortingData</b>&lt; _RAIter &gt;::_M_temporary</h3>
<p>Storage in which to sort.</p>
<p>Referenced by <b>__gnu_parallel::parallel_sort_mwms()</b>, and <b>__gnu_parallel::parallel_sort_mwms_pu()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
