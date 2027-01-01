---
title: "__gnu_parallel::_LoserTreeUnguarded(3)"
name: "__gnu_parallel-_losertreeunguarded"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_losertreeunguarded/"
description: "__gnu_parallel::_LoserTreeUnguarded< __stable, _Tp, _Compare > – Stable implementation of unguarded _LoserTree."
---

<p>__gnu_parallel::_LoserTreeUnguarded&lt; __stable, _Tp, _Compare &gt; – Stable implementation of unguarded _LoserTree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;losertree.h&gt;</code></pre><p>Inherits __gnu_parallel::_LoserTreeUnguardedBase&lt; _Tp, _Compare &gt;.</p><h3>Public Member Functions</h3><pre><code>_LoserTreeUnguarded (unsigned int __k, const _Tp &amp;__sentinel, _Compare __comp=std::less&lt; _Tp &gt;())
void __delete_min_insert (_Tp __key, bool)
int __get_min_source ()
void __init ()
unsigned int __init_winner (unsigned int __root)
void __insert_start (const _Tp &amp;__key, int __source, bool)</code></pre><h3>Protected Attributes</h3><p>unsigned int _M_ik unsigned int _M_offset</p><h2>Detailed Description</h2> <h3>template&lt;bool __stable, typename _Tp, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_LoserTreeUnguarded&lt; __stable, _Tp, _Compare &gt;&quot;Stable implementation of unguarded _LoserTree.</p>
<p>Unstable variant is selected below with partial specialization.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
