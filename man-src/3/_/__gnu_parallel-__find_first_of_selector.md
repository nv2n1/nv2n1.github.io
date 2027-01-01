---
title: "__gnu_parallel::__find_first_of_selector(3)"
name: "__gnu_parallel-__find_first_of_selector"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__find_first_of_selector/"
description: "__gnu_parallel::__find_first_of_selector< _FIterator > – Test predicate on several elements."
---

<p>__gnu_parallel::__find_first_of_selector&lt; _FIterator &gt; – Test predicate on several elements.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;find_selectors.h&gt;</code></pre><p>Inherits __gnu_parallel::__generic_find_selector.</p><h3>Public Member Functions</h3><p>__find_first_of_selector (_FIterator __begin, _FIterator __end) template&lt;typename _RAIter1, typename _RAIter2, typename _Pred&gt; std::pair&lt; _RAIter1, _RAIter2 &gt; _M_sequential_algorithm (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred) Corresponding sequential algorithm on a sequence. template&lt;typename _RAIter1, typename _RAIter2, typename _Pred&gt; bool operator() (_RAIter1 __i1, _RAIter2 __i2, _Pred __pred) Test on one position.</p><h3>Public Attributes</h3><p>_FIterator _M_begin _FIterator _M_end</p><h2>Detailed Description</h2> <h3>template&lt;typename _FIterator&gt;</h3>
<p>struct __gnu_parallel::__find_first_of_selector&lt; _FIterator &gt;&quot;Test predicate on several elements.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _FIterator&gt; template&lt;typename _RAIter1, typename _RAIter2, typename _Pred&gt; <b>std::pair</b>&lt; _RAIter1, _RAIter2 &gt; <b>__gnu_parallel::__find_first_of_selector</b>&lt; _FIterator &gt;::_M_sequential_algorithm (_RAIter1 __begin1, _RAIter1 __end1, _RAIter2 __begin2, _Pred __pred) [inline]</h3>
<p>Corresponding sequential algorithm on a sequence.</p>
<p><b>Parameters</b></p>
<p><i>__begin1</i> Begin iterator of first sequence.
<br/>
<i>__end1</i> End iterator of first sequence.
<br/>
<i>__begin2</i> Begin iterator of second sequence.
<br/>
<i>__pred</i> Find predicate.</p>
<p>References <b>std::make_pair()</b>.</p> <h3>template&lt;typename _FIterator&gt; template&lt;typename _RAIter1, typename _RAIter2, typename _Pred&gt; bool <b>__gnu_parallel::__find_first_of_selector</b>&lt; _FIterator &gt;::operator() (_RAIter1 __i1, _RAIter2 __i2, _Pred __pred) [inline]</h3>
<p>Test on one position.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> _Iterator on first sequence.
<br/>
<i>__i2</i> _Iterator on second sequence (unused).
<br/>
<i>__pred</i> Find predicate.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
