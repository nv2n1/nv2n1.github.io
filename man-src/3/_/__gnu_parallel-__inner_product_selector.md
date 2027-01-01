---
title: "__gnu_parallel::__inner_product_selector(3)"
name: "__gnu_parallel-__inner_product_selector"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__inner_product_selector/"
description: "__gnu_parallel::__inner_product_selector< _It, _It2, _Tp > – std::inner_product() selector."
---

<p>__gnu_parallel::__inner_product_selector&lt; _It, _It2, _Tp &gt; – std::inner_product() selector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;for_each_selectors.h&gt;</code></pre><p>Inherits __gnu_parallel::__generic_for_each_selector&lt; _It &gt;.</p><h3>Public Member Functions</h3><p>__inner_product_selector (_It __b1, _It2 __b2) Constructor. template&lt;typename _Op&gt; _Tp operator() (_Op __mult, _It __current) Functor execution.</p><h3>Public Attributes</h3><p>_It __begin1_iterator Begin iterator of first sequence. _It2 __begin2_iterator Begin iterator of second sequence. _It _M_finish_iterator _Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p><h2>Detailed Description</h2> <h3>template&lt;typename _It, typename _It2, typename _Tp&gt;</h3>
<p>struct __gnu_parallel::__inner_product_selector&lt; _It, _It2, _Tp &gt;&quot;std::inner_product() selector.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _It, typename _It2, typename _Tp&gt; <b>__gnu_parallel::__inner_product_selector</b>&lt; _It, _It2, _Tp &gt;::__inner_product_selector (_It __b1, _It2 __b2) [inline], [explicit]</h3>
<p>Constructor.</p>
<p><b>Parameters</b></p>
<p><i>__b1</i> Begin iterator of first sequence.
<br/>
<i>__b2</i> Begin iterator of second sequence.</p>
<p>References <b>__begin1_iterator</b>, and <b>__begin2_iterator</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _It, typename _It2, typename _Tp&gt; template&lt;typename _Op&gt; _Tp <b>__gnu_parallel::__inner_product_selector</b>&lt; _It, _It2, _Tp &gt;::operator() (_Op __mult, _It __current) [inline]</h3>
<p>Functor execution.</p>
<p><b>Parameters</b></p>
<p><i>__mult</i> Multiplication functor.
<br/>
<i>__current</i> iterator referencing object.</p>
<p><b>Returns</b></p>
<p>Inner product elemental __result.</p>
<p>References <b>__begin1_iterator</b>, and <b>__begin2_iterator</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _It, typename _It2, typename _Tp&gt; _It <b>__gnu_parallel::__inner_product_selector</b>&lt; _It, _It2, _Tp &gt;::__begin1_iterator</h3>
<p>Begin iterator of first sequence.</p>
<p>Referenced by <b>__inner_product_selector()</b>, and <b>operator()()</b>.</p> <h3>template&lt;typename _It, typename _It2, typename _Tp&gt; _It2 <b>__gnu_parallel::__inner_product_selector</b>&lt; _It, _It2, _Tp &gt;::__begin2_iterator</h3>
<p>Begin iterator of second sequence.</p>
<p>Referenced by <b>__inner_product_selector()</b>, and <b>operator()()</b>.</p> <h3>template&lt;typename _It&gt; _It <b>__gnu_parallel::__generic_for_each_selector</b>&lt; _It &gt;::_M_finish_iterator [inherited]</h3>
<p>_Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
