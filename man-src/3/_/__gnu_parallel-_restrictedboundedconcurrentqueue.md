---
title: "__gnu_parallel::_RestrictedBoundedConcurrentQueue(3)"
name: "__gnu_parallel-_restrictedboundedconcurrentqueue"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_restrictedboundedconcurrentqueue/"
description: "__gnu_parallel::_RestrictedBoundedConcurrentQueue< _Tp > – Double-ended queue of bounded size, allowing lock-free atomic access. push_front() and pop_front() must not be called concurrently to each other, while..."
---

<p>__gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt; – Double-ended queue of bounded size, allowing lock-free atomic access. push_front() and pop_front() must not be called concurrently to each other, while pop_back() can be called concurrently at all times. empty(), size(), and top() are intentionally not provided. Calling them would not make sense in a concurrent setting.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;queue.h&gt;</code></pre><h3>Public Member Functions</h3><p>_RestrictedBoundedConcurrentQueue (_SequenceIndex __max_size) Constructor. Not to be called concurrent, of course. ~_RestrictedBoundedConcurrentQueue () Destructor. Not to be called concurrent, of course. bool pop_back (_Tp &amp;__t) Pops one element from the queue at the front end. Must not be called concurrently with pop_front(). bool pop_front (_Tp &amp;__t) Pops one element from the queue at the front end. Must not be called concurrently with pop_front(). void push_front (const _Tp &amp;__t) Pushes one element into the queue at the front end. Must not be called concurrently with pop_front().</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_parallel::_RestrictedBoundedConcurrentQueue&lt; _Tp &gt;&quot;Double-ended queue of bounded size, allowing lock-free atomic access. push_front() and pop_front() must not be called concurrently to each other, while pop_back() can be called concurrently at all times. empty(), size(), and top() are intentionally not provided. Calling them would not make sense in a concurrent setting.</p>

<p><b>Parameters</b></p>
<p><i>_Tp</i> Contained element type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp&gt; <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue</b>&lt; _Tp &gt;::_RestrictedBoundedConcurrentQueue (<b>_SequenceIndex</b> __max_size) [inline]</h3>
<p>Constructor. Not to be called concurrent, of course.</p>
<p><b>Parameters</b></p>
<p><i>__max_size</i> Maximal number of elements to be contained.</p>
<p>References <b>__gnu_parallel::__encode2()</b>.</p> <h3>template&lt;typename _Tp&gt; <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue</b>&lt; _Tp &gt;::~<b>_RestrictedBoundedConcurrentQueue</b> () [inline]</h3>
<p>Destructor. Not to be called concurrent, of course.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp&gt; bool <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue</b>&lt; _Tp &gt;::pop_back (_Tp &amp; __t) [inline]</h3>
<p>Pops one element from the queue at the front end. Must not be called concurrently with pop_front().</p>
<p>References <b>__gnu_parallel::__compare_and_swap()</b>, <b>__gnu_parallel::__decode2()</b>, and <b>__gnu_parallel::__encode2()</b>.</p> <h3>template&lt;typename _Tp&gt; bool <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue</b>&lt; _Tp &gt;::pop_front (_Tp &amp; __t) [inline]</h3>
<p>Pops one element from the queue at the front end. Must not be called concurrently with pop_front().</p>
<p>References <b>__gnu_parallel::__compare_and_swap()</b>, <b>__gnu_parallel::__decode2()</b>, and <b>__gnu_parallel::__encode2()</b>.</p> <h3>template&lt;typename _Tp&gt; void <b>__gnu_parallel::_RestrictedBoundedConcurrentQueue</b>&lt; _Tp &gt;::push_front (const _Tp &amp; __t) [inline]</h3>
<p>Pushes one element into the queue at the front end. Must not be called concurrently with pop_front().</p>
<p>References <b>__gnu_parallel::__decode2()</b>, <b>__gnu_parallel::__encode2()</b>, and <b>__gnu_parallel::__fetch_and_add()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
