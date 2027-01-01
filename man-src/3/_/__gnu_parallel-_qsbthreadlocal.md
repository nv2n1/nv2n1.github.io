---
title: "__gnu_parallel::_QSBThreadLocal(3)"
name: "__gnu_parallel-_qsbthreadlocal"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_qsbthreadlocal/"
description: "__gnu_parallel::_QSBThreadLocal< _RAIter > – Information local to one thread in the parallel quicksort run."
---

<p>__gnu_parallel::_QSBThreadLocal&lt; _RAIter &gt; – Information local to one thread in the parallel quicksort run.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;balanced_quicksort.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _TraitsType::difference_type _DifferenceType
typedef std::pair&lt; _RAIter, _RAIter &gt; _Piece
Continuous part of the sequence, described by an iterator pair. typedef std::iterator_traits&lt; _RAIter &gt; _TraitsType</code></pre><h3>Public Member Functions</h3><p>_QSBThreadLocal (int __queue_size) Constructor.</p><h3>Public Attributes</h3><p>volatile _DifferenceType * _M_elements_leftover Pointer to a counter of elements left over to sort. _Piece _M_global The complete sequence to sort. _Piece _M_initial Initial piece to work on. _RestrictedBoundedConcurrentQueue&lt; _Piece &gt; _M_leftover_parts Work-stealing queue. _ThreadIndex _M_num_threads Number of threads involved in this algorithm.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RAIter&gt;</h3>
<p>struct __gnu_parallel::_QSBThreadLocal&lt; _RAIter &gt;&quot;Information local to one thread in the parallel quicksort run.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _RAIter&gt; typedef <b>std::pair</b>&lt;_RAIter, _RAIter&gt; <b>__gnu_parallel::_QSBThreadLocal</b>&lt; _RAIter &gt;::_Piece</h3>
<p>Continuous part of the sequence, described by an iterator pair.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _RAIter&gt; <b>__gnu_parallel::_QSBThreadLocal</b>&lt; _RAIter &gt;::_QSBThreadLocal (int __queue_size) [inline]</h3>
<p>Constructor.</p>
<p><b>Parameters</b></p>
<p><i>__queue_size</i> size of the work-stealing queue.</p>
<p>References <b>_M_leftover_parts</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _RAIter&gt; volatile _DifferenceType* <b>__gnu_parallel::_QSBThreadLocal</b>&lt; _RAIter &gt;::_M_elements_leftover</h3>
<p>Pointer to a counter of elements left over to sort.</p>
<p>Referenced by <b>__gnu_parallel::__qsb_conquer()</b>, and <b>__gnu_parallel::__qsb_local_sort_with_helping()</b>.</p> <h3>template&lt;typename _RAIter&gt; <b>_Piece</b> <b>__gnu_parallel::_QSBThreadLocal</b>&lt; _RAIter &gt;::_M_global</h3>
<p>The complete sequence to sort.</p> <h3>template&lt;typename _RAIter&gt; <b>_Piece</b> <b>__gnu_parallel::_QSBThreadLocal</b>&lt; _RAIter &gt;::_M_initial</h3>
<p>Initial piece to work on.</p>
<p>Referenced by <b>__gnu_parallel::__qsb_conquer()</b>, and <b>__gnu_parallel::__qsb_local_sort_with_helping()</b>.</p> <h3>template&lt;typename _RAIter&gt; <b>_RestrictedBoundedConcurrentQueue</b>&lt;<b>_Piece</b>&gt; <b>__gnu_parallel::_QSBThreadLocal</b>&lt; _RAIter &gt;::_M_leftover_parts</h3>
<p>Work-stealing queue.</p>
<p>Referenced by <b>_QSBThreadLocal()</b>, and <b>__gnu_parallel::__qsb_local_sort_with_helping()</b>.</p> <h3>template&lt;typename _RAIter&gt; <b>_ThreadIndex</b> <b>__gnu_parallel::_QSBThreadLocal</b>&lt; _RAIter &gt;::_M_num_threads</h3>
<p>Number of threads involved in this algorithm.</p>
<p>Referenced by <b>__gnu_parallel::__qsb_local_sort_with_helping()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
