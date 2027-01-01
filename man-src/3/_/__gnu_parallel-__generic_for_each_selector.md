---
title: "__gnu_parallel::__generic_for_each_selector(3)"
name: "__gnu_parallel-__generic_for_each_selector"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__generic_for_each_selector/"
description: "__gnu_parallel::__generic_for_each_selector< _It > – Generic __selector for embarrassingly parallel functions."
---

<p>__gnu_parallel::__generic_for_each_selector&lt; _It &gt; – Generic __selector for embarrassingly parallel functions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;for_each_selectors.h&gt;</code></pre><p>Inherited by __gnu_parallel::__accumulate_selector&lt; _It &gt;, __gnu_parallel::__adjacent_difference_selector&lt; _It &gt;, __gnu_parallel::__count_if_selector&lt; _It, _Diff &gt;, __gnu_parallel::__count_selector&lt; _It, _Diff &gt;, __gnu_parallel::__fill_selector&lt; _It &gt;, __gnu_parallel::__for_each_selector&lt; _It &gt;, __gnu_parallel::__generate_selector&lt; _It &gt;, __gnu_parallel::__identity_selector&lt; _It &gt;, __gnu_parallel::__inner_product_selector&lt; _It, _It2, _Tp &gt;, __gnu_parallel::__replace_if_selector&lt; _It, _Op, _Tp &gt;, __gnu_parallel::__replace_selector&lt; _It, _Tp &gt;, __gnu_parallel::__transform1_selector&lt; _It &gt;, and __gnu_parallel::__transform2_selector&lt; _It &gt;.</p><h3>Public Attributes</h3><p>_It _M_finish_iterator _Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p><h2>Detailed Description</h2> <h3>template&lt;typename _It&gt;</h3>
<p>struct __gnu_parallel::__generic_for_each_selector&lt; _It &gt;&quot;Generic __selector for embarrassingly parallel functions.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _It&gt; _It <b>__gnu_parallel::__generic_for_each_selector</b>&lt; _It &gt;::_M_finish_iterator</h3>
<p>_Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
