---
title: "__gnu_parallel::_LoserTreePointer(3)"
name: "__gnu_parallel-_losertreepointer"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_losertreepointer/"
description: "__gnu_parallel::_LoserTreePointer< __stable, _Tp, _Compare > – Stable _LoserTree implementation."
---

<p>__gnu_parallel::_LoserTreePointer&lt; __stable, _Tp, _Compare &gt; – Stable _LoserTree implementation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;losertree.h&gt;</code></pre><p>Inherits __gnu_parallel::_LoserTreePointerBase&lt; _Tp, _Compare &gt;.</p><h3>Public Member Functions</h3><pre><code>_LoserTreePointer (unsigned int __k, _Compare __comp=std::less&lt; _Tp &gt;())
void __delete_min_insert (const _Tp &amp;__key, bool __sup)
int __get_min_source ()
void __init ()
unsigned int __init_winner (unsigned int __root)
void __insert_start (const _Tp &amp;__key, int __source, bool __sup)</code></pre><h3>Protected Attributes</h3><p>unsigned int _M_ik unsigned int _M_offset</p><h2>Detailed Description</h2> <h3>template&lt;bool __stable, typename _Tp, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_LoserTreePointer&lt; __stable, _Tp, _Compare &gt;&quot;Stable _LoserTree implementation.</p>
<p>The unstable variant is implemented using partial instantiation below.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
