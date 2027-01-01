---
title: "__gnu_parallel::_LoserTreePointerUnguardedBase(3)"
name: "__gnu_parallel-_losertreepointerunguardedbase"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_losertreepointerunguardedbase/"
description: "__gnu_parallel::_LoserTreePointerUnguardedBase< _Tp, _Compare > – Unguarded loser tree, keeping only pointers to the elements in the tree structure."
---

<p>__gnu_parallel::_LoserTreePointerUnguardedBase&lt; _Tp, _Compare &gt; – Unguarded loser tree, keeping only pointers to the elements in the tree structure.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;losertree.h&gt;</code></pre><p>Inherited by __gnu_parallel::_LoserTreePointerUnguarded&lt; false, _Tp, _Compare &gt;, __gnu_parallel::_LoserTreePointerUnguarded&lt; __stable, _Tp, _Compare &gt;, and __gnu_parallel::_LoserTreePointerUnguarded&lt; false, _Tp, _Compare &gt;.</p><h3>Public Member Functions</h3><pre><code>_LoserTreePointerUnguardedBase (unsigned int __k, const _Tp &amp;__sentinel, _Compare __comp=std::less&lt; _Tp &gt;())
int __get_min_source ()
void __insert_start (const _Tp &amp;__key, int __source, bool)</code></pre><h3>Protected Attributes</h3><p>_Compare _M_comp unsigned int _M_ik unsigned int _M_k _Loser * _M_losers unsigned int _M_offset</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_LoserTreePointerUnguardedBase&lt; _Tp, _Compare &gt;&quot;Unguarded loser tree, keeping only pointers to the elements in the tree structure.</p>
<p>No guarding is done, therefore not a single input sequence must run empty. This is a very fast variant.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
