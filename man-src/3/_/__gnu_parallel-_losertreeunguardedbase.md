---
title: "__gnu_parallel::_LoserTreeUnguardedBase(3)"
name: "__gnu_parallel-_losertreeunguardedbase"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_losertreeunguardedbase/"
description: "__gnu_parallel::_LoserTreeUnguardedBase< _Tp, _Compare > – Base class for unguarded _LoserTree implementation."
---

<p>__gnu_parallel::_LoserTreeUnguardedBase&lt; _Tp, _Compare &gt; – Base class for unguarded _LoserTree implementation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;losertree.h&gt;</code></pre><p>Inherited by __gnu_parallel::_LoserTreeUnguarded&lt; false, _Tp, _Compare &gt;, __gnu_parallel::_LoserTreeUnguarded&lt; __stable, _Tp, _Compare &gt;, and __gnu_parallel::_LoserTreeUnguarded&lt; false, _Tp, _Compare &gt;.</p><h3>Public Member Functions</h3><pre><code>_LoserTreeUnguardedBase (unsigned int __k, const _Tp &amp;__sentinel, _Compare __comp=std::less&lt; _Tp &gt;())
int __get_min_source ()
void __insert_start (const _Tp &amp;__key, int __source, bool)</code></pre><h3>Protected Attributes</h3><p>_Compare _M_comp unsigned int _M_ik unsigned int _M_k _Loser * _M_losers unsigned int _M_offset</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_LoserTreeUnguardedBase&lt; _Tp, _Compare &gt;&quot;Base class for unguarded _LoserTree implementation.</p>
<p>The whole element is copied into the tree structure.</p>

<p>No guarding is done, therefore not a single input sequence must run empty. Unused __sequence heads are marked with a sentinel which is &gt; all elements that are to be merged.</p>

<p>This is a very fast variant.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
