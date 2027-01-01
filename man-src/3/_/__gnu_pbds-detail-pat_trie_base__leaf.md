---
title: "__gnu_pbds::detail::pat_trie_base__Leaf(3)"
name: "__gnu_pbds-detail-pat_trie_base__leaf"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-pat_trie_base__leaf/"
description: "__gnu_pbds::detail::pat_trie_base::_Leaf< _ATraits, Metadata > – Leaf node for PATRICIA tree."
---

<p>__gnu_pbds::detail::pat_trie_base::_Leaf&lt; _ATraits, Metadata &gt; – Leaf node for PATRICIA tree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pat_trie_base.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::pat_trie_base::_Node_base&lt; _ATraits, Metadata &gt;.</p><h3>Public Types</h3><pre><code>typedef _ATraits::const_iterator a_const_iterator
typedef detail::rebind_traits&lt; _Alloc, _ATraits &gt;::const_pointer a_const_pointer
typedef _ATraits access_traits
typedef _Alloc allocator_type
typedef _Node_base&lt; _ATraits, Metadata &gt; base_type
typedef type_traits::const_reference const_reference
typedef detail::rebind_traits&lt; _Alloc, _Node_base &gt;::pointer node_pointer
typedef type_traits::reference reference
typedef base_type::type_traits type_traits
typedef type_traits::value_type value_type</code></pre><h3>Public Member Functions</h3><p>_Leaf (const_reference other) reference value () const_reference value () const</p><h3>Public Attributes</h3><p>node_pointer m_p_parent const node_type m_type</p><h2>Detailed Description</h2> <h3>template&lt;typename _ATraits, typename Metadata&gt;</h3>
<p>struct __gnu_pbds::detail::pat_trie_base::_Leaf&lt; _ATraits, Metadata &gt;&quot;Leaf node for PATRICIA tree.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
