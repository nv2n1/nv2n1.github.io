---
title: "__gnu_parallel::__accumulate_selector(3)"
name: "__gnu_parallel-__accumulate_selector"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__accumulate_selector/"
description: "__gnu_parallel::__accumulate_selector< _It > – std::accumulate() selector."
---

<p>__gnu_parallel::__accumulate_selector&lt; _It &gt; – std::accumulate() selector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;for_each_selectors.h&gt;</code></pre><p>Inherits __gnu_parallel::__generic_for_each_selector&lt; _It &gt;.</p><h3>Public Member Functions</h3><p>template&lt;typename _Op&gt; std::iterator_traits&lt; _It &gt;::value_type operator() (_Op __o, _It __i) Functor execution.</p><h3>Public Attributes</h3><p>_It _M_finish_iterator _Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p><h2>Detailed Description</h2> <h3>template&lt;typename _It&gt;</h3>
<p>struct __gnu_parallel::__accumulate_selector&lt; _It &gt;&quot;std::accumulate() selector.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _It&gt; template&lt;typename _Op&gt; <b>std::iterator_traits</b>&lt; _It &gt;::value_type <b>__gnu_parallel::__accumulate_selector</b>&lt; _It &gt;::operator() (_Op __o, _It __i) [inline]</h3>
<p>Functor execution.</p>
<p><b>Parameters</b></p>
<p><i>__o</i> Operator (unused).
<br/>
<i>__i</i> iterator referencing object.</p>
<p><b>Returns</b></p>
<p>The current value.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _It&gt; _It <b>__gnu_parallel::__generic_for_each_selector</b>&lt; _It &gt;::_M_finish_iterator [inherited]</h3>
<p>_Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
