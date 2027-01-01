---
title: "__gnu_parallel::_LoserTreePointerUnguarded(3)"
name: "__gnu_parallel-_losertreepointerunguarded"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_losertreepointerunguarded/"
description: "__gnu_parallel::_LoserTreePointerUnguarded< __stable, _Tp, _Compare > – Stable unguarded _LoserTree variant storing pointers."
---

<p>__gnu_parallel::_LoserTreePointerUnguarded&lt; __stable, _Tp, _Compare &gt; – Stable unguarded _LoserTree variant storing pointers.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;losertree.h&gt;</code></pre><p>Inherits __gnu_parallel::_LoserTreePointerUnguardedBase&lt; _Tp, _Compare &gt;.</p><h3>Public Member Functions</h3><pre><code>_LoserTreePointerUnguarded (unsigned int __k, const _Tp &amp;__sentinel, _Compare __comp=std::less&lt; _Tp &gt;())
void __delete_min_insert (const _Tp &amp;__key, bool __sup)
int __get_min_source ()
void __init ()
unsigned int __init_winner (unsigned int __root)
void __insert_start (const _Tp &amp;__key, int __source, bool)</code></pre><h3>Protected Attributes</h3><p>unsigned int _M_ik unsigned int _M_offset</p><h2>Detailed Description</h2> <h3>template&lt;bool __stable, typename _Tp, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_LoserTreePointerUnguarded&lt; __stable, _Tp, _Compare &gt;&quot;Stable unguarded _LoserTree variant storing pointers.</p>
<p>Unstable variant is implemented below using partial specialization.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
