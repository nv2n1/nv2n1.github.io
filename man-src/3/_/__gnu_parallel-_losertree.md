---
title: "__gnu_parallel::_LoserTree(3)"
name: "__gnu_parallel-_losertree"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_losertree/"
description: "__gnu_parallel::_LoserTree< __stable, _Tp, _Compare > – Stable _LoserTree variant."
---

<p>__gnu_parallel::_LoserTree&lt; __stable, _Tp, _Compare &gt; – Stable _LoserTree variant.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;losertree.h&gt;</code></pre><p>Inherits __gnu_parallel::_LoserTreeBase&lt; _Tp, _Compare &gt;.</p><h3>Public Member Functions</h3><p>_LoserTree (unsigned int __k, _Compare __comp) void __delete_min_insert (_Tp __key, bool __sup) Delete the smallest element and insert a new element from the previously smallest element's sequence. int __get_min_source () void __init () unsigned int __init_winner (unsigned int __root) void __insert_start (const _Tp &amp;__key, int __source, bool __sup) Initializes the sequence _M_source"withtheelement__key.</p><h3>Protected Attributes</h3><p>unsigned int _M_ik unsigned int _M_log_k unsigned int _M_offset</p><h2>Detailed Description</h2> <h3>template&lt;bool __stable, typename _Tp, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_LoserTree&lt; __stable, _Tp, _Compare &gt;&quot;Stable _LoserTree variant.</p>
<p>Provides the stable implementations of insert_start, __init_winner, __init and __delete_min_insert.</p>

<p>Unstable variant is done using partial specialisation below.</p> <h2>Member Function Documentation</h2> <h3>template&lt;bool __stable, typename _Tp, typename _Compare&gt; void <b>__gnu_parallel::_LoserTree</b>&lt; __stable, _Tp, _Compare &gt;::__delete_min_insert (_Tp __key, bool __sup) [inline]</h3>
<p>Delete the smallest element and insert a new element from the previously smallest element's sequence. This implementation is stable.</p>
<p>References <b>std::swap()</b>.</p> <h3>template&lt;typename _Tp, typename _Compare&gt; int <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::__get_min_source () [inline], [inherited]</h3>
<p><b>Returns</b></p>
<p>the index of the sequence with the smallest element.</p>
<p>References <b>_M_losers</b>.</p> <h3>template&lt;typename _Tp, typename _Compare&gt; void <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::__insert_start (const _Tp &amp; __key, int __source, bool __sup) [inline], [inherited]</h3>
<p>Initializes the sequence &quot;_M_source&quot; with the element &quot;__key&quot;.</p>
<p><b>Parameters</b></p>
<p><i>__key</i> the element to insert
<br/>
<i>__source</i> __index of the __source __sequence
<br/>
<i>__sup</i> flag that determines whether the value to insert is an explicit __supremum.</p>
<p>References <b>_M_first_insert</b>, and <b>_M_losers</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _Tp, typename _Compare&gt; unsigned int <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::_M_log_k [protected], [inherited]</h3>
<p>log_2{_M_k}</p>
<p>Referenced by <b>_LoserTreeBase()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
