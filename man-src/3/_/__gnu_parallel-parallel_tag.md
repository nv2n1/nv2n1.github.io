---
title: "__gnu_parallel::parallel_tag(3)"
name: "__gnu_parallel-parallel_tag"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-parallel_tag/"
description: "__gnu_parallel::parallel_tag – Recommends parallel execution at compile time, optionally using a user-specified number of threads."
---

<p>__gnu_parallel::parallel_tag – Recommends parallel execution at compile time, optionally using a user-specified number of threads.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tags.h&gt;</code></pre><p>Inherited by __gnu_parallel::balanced_quicksort_tag, __gnu_parallel::balanced_tag, __gnu_parallel::default_parallel_tag, __gnu_parallel::exact_tag, __gnu_parallel::multiway_mergesort_exact_tag, __gnu_parallel::multiway_mergesort_sampling_tag, __gnu_parallel::multiway_mergesort_tag, __gnu_parallel::omp_loop_static_tag, __gnu_parallel::omp_loop_tag, __gnu_parallel::quicksort_tag, __gnu_parallel::sampling_tag, and __gnu_parallel::unbalanced_tag.</p><h3>Public Member Functions</h3><p>parallel_tag () Default constructor. Use default number of threads. parallel_tag (_ThreadIndex __num_threads) Default constructor. Recommend number of threads to use. _ThreadIndex __get_num_threads () Find out desired number of threads. void set_num_threads (_ThreadIndex __num_threads) Set the desired number of threads.</p><h2>Detailed Description</h2>
<p>Recommends parallel execution at compile time, optionally using a user-specified number of threads.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_parallel::parallel_tag::parallel_tag () [inline]</h3>
<p>Default constructor. Use default number of threads.</p> <h3>__gnu_parallel::parallel_tag::parallel_tag (<b>_ThreadIndex</b> __num_threads) [inline]</h3>
<p>Default constructor. Recommend number of threads to use.</p>
<p><b>Parameters</b></p>
<p><i>__num_threads</i> Desired number of threads.</p> <h2>Member Function Documentation</h2> <h3><b>_ThreadIndex</b> __gnu_parallel::parallel_tag::__get_num_threads () [inline]</h3>
<p>Find out desired number of threads.</p>
<p><b>Returns</b></p>
<p>Desired number of threads.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, and <b>__gnu_parallel::__parallel_sort()</b>.</p> <h3>void __gnu_parallel::parallel_tag::set_num_threads (<b>_ThreadIndex</b> __num_threads) [inline]</h3>
<p>Set the desired number of threads.</p>
<p><b>Parameters</b></p>
<p><i>__num_threads</i> Desired number of threads.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
