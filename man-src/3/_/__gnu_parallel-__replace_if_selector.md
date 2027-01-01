---
title: "__gnu_parallel::__replace_if_selector(3)"
name: "__gnu_parallel-__replace_if_selector"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__replace_if_selector/"
description: "__gnu_parallel::__replace_if_selector< _It, _Op, _Tp > – std::replace() selector."
---

<p>__gnu_parallel::__replace_if_selector&lt; _It, _Op, _Tp &gt; – std::replace() selector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;for_each_selectors.h&gt;</code></pre><p>Inherits __gnu_parallel::__generic_for_each_selector&lt; _It &gt;.</p><h3>Public Member Functions</h3><p>__replace_if_selector (const _Tp &amp;__new_val) Constructor. bool operator() (_Op &amp;__o, _It __i) Functor execution.</p><h3>Public Attributes</h3><p>const _Tp &amp; __new_val Value to replace with. _It _M_finish_iterator _Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p><h2>Detailed Description</h2> <h3>template&lt;typename _It, typename _Op, typename _Tp&gt;</h3>
<p>struct __gnu_parallel::__replace_if_selector&lt; _It, _Op, _Tp &gt;&quot;std::replace() selector.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _It, typename _Op, typename _Tp&gt; <b>__gnu_parallel::__replace_if_selector</b>&lt; _It, _Op, _Tp &gt;::__replace_if_selector (const _Tp &amp; __new_val) [inline], [explicit]</h3>
<p>Constructor.</p>
<p><b>Parameters</b></p>
<p><i>__new_val</i> Value to replace with.</p>
<p>References <b>__new_val</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _It, typename _Op, typename _Tp&gt; bool <b>__gnu_parallel::__replace_if_selector</b>&lt; _It, _Op, _Tp &gt;::operator() (_Op &amp; __o, _It __i) [inline]</h3>
<p>Functor execution.</p>
<p><b>Parameters</b></p>
<p><i>__o</i> Operator.
<br/>
<i>__i</i> iterator referencing object.</p>
<p>References <b>__new_val</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _It, typename _Op, typename _Tp&gt; const _Tp&amp; <b>__gnu_parallel::__replace_if_selector</b>&lt; _It, _Op, _Tp &gt;::__new_val</h3>
<p>Value to replace with.</p>
<p>Referenced by <b>__replace_if_selector()</b>, and <b>operator()()</b>.</p> <h3>template&lt;typename _It&gt; _It <b>__gnu_parallel::__generic_for_each_selector</b>&lt; _It &gt;::_M_finish_iterator [inherited]</h3>
<p>_Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
