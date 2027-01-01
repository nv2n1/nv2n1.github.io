---
title: "__gnu_pbds::basic_branch(3)"
name: "__gnu_pbds-basic_branch"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-basic_branch/"
description: "__gnu_pbds::basic_branch< Key, Mapped, Tag, Node_Update, Policy_Tl, _Alloc >"
---

<p>__gnu_pbds::basic_branch&lt; Key, Mapped, Tag, Node_Update, Policy_Tl, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assoc_container.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::type&lt; Key, Mapped, _Alloc, Tag, Policy_Tl &gt;.</p><p>Inherited by __gnu_pbds::tree&lt; Key, Mapped, Cmp_Fn, Tag, Node_Update, _Alloc &gt;, and __gnu_pbds::trie&lt; Key, Mapped, _ATraits, Tag, Node_Update, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef Node_Update node_update</code></pre><h3>Protected Member Functions</h3><pre><code>basic_branch (const basic_branch &amp;other)
template&lt;typename T0&gt; basic_branch (T0 t0)
template&lt;typename T0, typename T1&gt; basic_branch (T0 t0, T1 t1)
template&lt;typename T0, typename T1, typename T2&gt; basic_branch (T0 t0, T1 t1, T2 t2)
template&lt;typename T0, typename T1, typename T2, typename T3&gt; basic_branch (T0 t0, T1 t1, T2 t2, T3 t3)
template&lt;typename T0, typename T1, typename T2, typename T3, typename T4&gt; basic_branch (T0 t0, T1 t1, T2 t2, T3 t3, T4 t4)
template&lt;typename T0, typename T1, typename T2, typename T3, typename T4, typename T5&gt; basic_branch (T0 t0, T1 t1, T2 t2, T3 t3, T4 t4, T5 t5)
template&lt;typename T0, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6&gt; basic_branch (T0 t0, T1 t1, T2 t2, T3 t3, T4 t4, T5 t5, T6 t6)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename Tag, typename Node_Update, typename Policy_Tl, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::basic_branch&lt; Key, Mapped, Tag, Node_Update, Policy_Tl, _Alloc &gt;&quot;A branched, tree-like (tree, trie) container abstraction.</p>

<p><b>Template Parameters</b></p>
<p><i>Key</i> Key type.
<br/>
<i>Mapped</i> Map type.
<br/>
<i>Tag</i> Instantiating data structure type, see container_tag.
<br/>
<i>Node_Update</i> Updates nodes, restores invariants.
<br/>
<i>Policy_TL</i> Policy typelist.
<br/>
<i>_Alloc</i> Allocator type.</p>
<p>Base is dispatched at compile time via Tag, from the following choices: tree_tag, trie_tag, and their descendants.</p>

<p>Base choices are: detail::ov_tree_map, detail::rb_tree_map, detail::splay_tree_map, and detail::pat_trie_map.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
