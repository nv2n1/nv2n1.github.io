---
title: "__gnu_parallel::_LoserTreePointerBase(3)"
name: "__gnu_parallel-_losertreepointerbase"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_losertreepointerbase/"
description: "__gnu_parallel::_LoserTreePointerBase< _Tp, _Compare > – Base class of _Loser Tree implementation using pointers."
---

<p>__gnu_parallel::_LoserTreePointerBase&lt; _Tp, _Compare &gt; – Base class of _Loser Tree implementation using pointers.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;losertree.h&gt;</code></pre><p>Inherited by __gnu_parallel::_LoserTreePointer&lt; false, _Tp, _Compare &gt;, __gnu_parallel::_LoserTreePointer&lt; __stable, _Tp, _Compare &gt;, and __gnu_parallel::_LoserTreePointer&lt; false, _Tp, _Compare &gt;.</p><h3>Classes</h3><p>struct _Loser Internal representation of _LoserTree __elements.</p><h3>Public Member Functions</h3><pre><code>_LoserTreePointerBase (unsigned int __k, _Compare __comp=std::less&lt; _Tp &gt;())
int __get_min_source ()
void __insert_start (const _Tp &amp;__key, int __source, bool __sup)</code></pre><h3>Protected Attributes</h3><p>_Compare _M_comp unsigned int _M_ik unsigned int _M_k _Loser * _M_losers unsigned int _M_offset</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_LoserTreePointerBase&lt; _Tp, _Compare &gt;&quot;Base class of _Loser Tree implementation using pointers.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
