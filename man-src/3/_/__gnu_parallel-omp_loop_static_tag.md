---
title: "__gnu_parallel::omp_loop_static_tag(3)"
name: "__gnu_parallel-omp_loop_static_tag"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-omp_loop_static_tag/"
description: "__gnu_parallel::omp_loop_static_tag – Recommends parallel execution using OpenMP static load-balancing at compile time."
---

<p>__gnu_parallel::omp_loop_static_tag – Recommends parallel execution using OpenMP static load-balancing at compile time.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tags.h&gt;</code></pre><p>Inherits __gnu_parallel::parallel_tag.</p><h3>Public Member Functions</h3><p>_ThreadIndex __get_num_threads () Find out desired number of threads. void set_num_threads (_ThreadIndex __num_threads) Set the desired number of threads.</p><h2>Detailed Description</h2>
<p>Recommends parallel execution using OpenMP static load-balancing at compile time.</p> <h2>Member Function Documentation</h2> <h3><b>_ThreadIndex</b> __gnu_parallel::parallel_tag::__get_num_threads () [inline], [inherited]</h3>
<p>Find out desired number of threads.</p>
<p><b>Returns</b></p>
<p>Desired number of threads.</p>
<p>Referenced by <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, <b>__gnu_parallel::__parallel_sort()</b>, and <b>__gnu_parallel::__parallel_sort()</b>.</p> <h3>void __gnu_parallel::parallel_tag::set_num_threads (<b>_ThreadIndex</b> __num_threads) [inline], [inherited]</h3>
<p>Set the desired number of threads.</p>
<p><b>Parameters</b></p>
<p><i>__num_threads</i> Desired number of threads.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
