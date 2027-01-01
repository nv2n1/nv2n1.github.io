---
title: "__gnu_parallel::_LoserTreeBase(3)"
name: "__gnu_parallel-_losertreebase"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_losertreebase/"
description: "__gnu_parallel::_LoserTreeBase< _Tp, _Compare > – Guarded loser/tournament tree."
---

<p>__gnu_parallel::_LoserTreeBase&lt; _Tp, _Compare &gt; – Guarded loser/tournament tree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;losertree.h&gt;</code></pre><p>Inherited by __gnu_parallel::_LoserTree&lt; false, _Tp, _Compare &gt;, __gnu_parallel::_LoserTree&lt; __stable, _Tp, _Compare &gt;, and __gnu_parallel::_LoserTree&lt; false, _Tp, _Compare &gt;.</p><h3>Classes</h3><p>struct _Loser Internal representation of a _LoserTree element.</p><h3>Public Member Functions</h3><p>_LoserTreeBase (unsigned int __k, _Compare __comp) The constructor. ~_LoserTreeBase () The destructor. int __get_min_source () void __insert_start (const _Tp &amp;__key, int __source, bool __sup) Initializes the sequence _M_source"withtheelement__key.</p><h3>Protected Attributes</h3><p>_Compare _M_comp _Compare to use. bool _M_first_insert State flag that determines whether the _LoserTree is empty. unsigned int _M_ik unsigned int _M_k unsigned int _M_log_k _Loser * _M_losers _LoserTree __elements. unsigned int _M_offset</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_LoserTreeBase&lt; _Tp, _Compare &gt;&quot;Guarded loser/tournament tree.</p>
<p>The smallest element is at the top.</p>

<p>Guarding is done explicitly through one flag _M_sup per element, inf is not needed due to a better initialization routine. This is a well-performing variant.</p>

<p><b>Parameters</b></p>
<p><i>_Tp</i> the element type
<br/>
<i>_Compare</i> the comparator to use, defaults to std::less&lt;_Tp&gt;</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _Compare&gt; <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::_LoserTreeBase (unsigned int __k, _Compare __comp) [inline]</h3>
<p>The constructor.</p>
<p><b>Parameters</b></p>
<p><i>__k</i> The number of sequences to merge.
<br/>
<i>__comp</i> The comparator to use.</p>
<p>References <b>__gnu_parallel::__rd_log2()</b>, <b>_M_comp</b>, <b>_M_first_insert</b>, <b>_M_log_k</b>, and <b>_M_losers</b>.</p> <h3>template&lt;typename _Tp, typename _Compare&gt; <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::~<b>_LoserTreeBase</b> () [inline]</h3>
<p>The destructor.</p>
<p>References <b>_M_losers</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Compare&gt; int <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::__get_min_source () [inline]</h3>
<p><b>Returns</b></p>
<p>the index of the sequence with the smallest element.</p>
<p>References <b>_M_losers</b>.</p> <h3>template&lt;typename _Tp, typename _Compare&gt; void <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::__insert_start (const _Tp &amp; __key, int __source, bool __sup) [inline]</h3>
<p>Initializes the sequence &quot;_M_source&quot; with the element &quot;__key&quot;.</p>
<p><b>Parameters</b></p>
<p><i>__key</i> the element to insert
<br/>
<i>__source</i> __index of the __source __sequence
<br/>
<i>__sup</i> flag that determines whether the value to insert is an explicit __supremum.</p>
<p>References <b>_M_first_insert</b>, and <b>_M_losers</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _Tp, typename _Compare&gt; _Compare <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::_M_comp [protected]</h3>
<p>_Compare to use.</p>
<p>Referenced by <b>_LoserTreeBase()</b>.</p> <h3>template&lt;typename _Tp, typename _Compare&gt; bool <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::_M_first_insert [protected]</h3>
<p>State flag that determines whether the _LoserTree is empty. Only used for building the _LoserTree.</p>
<p>Referenced by <b>_LoserTreeBase()</b>, and <b>__insert_start()</b>.</p> <h3>template&lt;typename _Tp, typename _Compare&gt; unsigned int <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::_M_log_k [protected]</h3>
<p>log_2{_M_k}</p>
<p>Referenced by <b>_LoserTreeBase()</b>.</p> <h3>template&lt;typename _Tp, typename _Compare&gt; <b>_Loser</b>* <b>__gnu_parallel::_LoserTreeBase</b>&lt; _Tp, _Compare &gt;::_M_losers [protected]</h3>
<p>_LoserTree __elements.</p>
<p>Referenced by <b>_LoserTreeBase()</b>, <b>~_LoserTreeBase()</b>, <b>__get_min_source()</b>, and <b>__insert_start()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
