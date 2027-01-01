---
title: "__gnu_pbds::detail::pat_trie_base(3)"
name: "__gnu_pbds-detail-pat_trie_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-pat_trie_base/"
description: "__gnu_pbds::detail::pat_trie_base – Base type for PATRICIA trees."
---

<p>__gnu_pbds::detail::pat_trie_base – Base type for PATRICIA trees.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pat_trie_base.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::detail::pat_trie_map&lt; Key, Mapped, at1t, _Alloc &gt;, and __gnu_pbds::detail::pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;.</p><h3>Classes</h3><p>class _CIter Const iterator. struct _Head Head node for PATRICIA tree. struct _Inode Internal node type, PATRICIA tree. class _Iter Iterator. struct _Leaf Leaf node for PATRICIA tree. struct _Metadata Metadata base primary template. struct _Metadata&lt; null_type, _Alloc &gt; Specialization for null metadata. struct _Node_base Node base. class _Node_citer Node const iterator. class _Node_iter Node iterator.</p><h3>Public Types</h3><p>enum node_type { i_node, leaf_node, head_node } Three types of nodes.</p><h2>Detailed Description</h2>
<p>Base type for PATRICIA trees.</p> <h2>Member Enumeration Documentation</h2> <h3>enum <b>__gnu_pbds::detail::pat_trie_base::node_type</b></h3>
<p>Three types of nodes. i_node is used by _Inode, leaf_node by _Leaf, and head_node by _Head.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
