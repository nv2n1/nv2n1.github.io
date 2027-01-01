---
title: "__gnu_pbds::detail::pat_trie_base__Node_base(3)"
name: "__gnu_pbds-detail-pat_trie_base__node_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-pat_trie_base__node_base/"
description: "__gnu_pbds::detail::pat_trie_base::_Node_base< _ATraits, Metadata > – Node base."
---

<p>__gnu_pbds::detail::pat_trie_base::_Node_base&lt; _ATraits, Metadata &gt; – Node base.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pat_trie_base.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::detail::pat_trie_base::_Head&lt; _ATraits, Metadata &gt;, __gnu_pbds::detail::pat_trie_base::_Inode&lt; _ATraits, Metadata &gt;, and __gnu_pbds::detail::pat_trie_base::_Leaf&lt; _ATraits, Metadata &gt;.</p><h3>Public Types</h3><pre><code>typedef _ATraits::const_iterator a_const_iterator
typedef detail::rebind_traits&lt; _Alloc, _ATraits &gt;::const_pointer a_const_pointer
typedef _ATraits access_traits
typedef _Alloc allocator_type
typedef detail::rebind_traits&lt; _Alloc, _Node_base &gt;::pointer node_pointer
typedef _ATraits::type_traits type_traits</code></pre><h3>Public Member Functions</h3><pre><code>_Node_base (node_type type)</code></pre><h3>Public Attributes</h3><p>node_pointer m_p_parent const node_type m_type</p><h2>Detailed Description</h2> <h3>template&lt;typename _ATraits, typename Metadata&gt;</h3>
<p>struct __gnu_pbds::detail::pat_trie_base::_Node_base&lt; _ATraits, Metadata &gt;&quot;Node base.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
