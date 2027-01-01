---
title: "__gnu_pbds::detail::pat_trie_base__Inode_const_iterator(3)"
name: "__gnu_pbds-detail-pat_trie_base__inode_const_iterator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-pat_trie_base__inode_const_iterator/"
description: "__gnu_pbds::detail::pat_trie_base::_Inode< _ATraits, Metadata >::const_iterator – Constant child iterator."
---

<p>__gnu_pbds::detail::pat_trie_base::_Inode&lt; _ATraits, Metadata &gt;::const_iterator – Constant child iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pat_trie_base.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::detail::pat_trie_base::_Inode&lt; _ATraits, Metadata &gt;::iterator.</p><h3>Public Types</h3><pre><code>typedef _Alloc::difference_type difference_type
typedef std::forward_iterator_tag iterator_category
typedef node_pointer_pointer pointer
typedef node_pointer_reference reference
typedef node_pointer value_type</code></pre><h3>Public Member Functions</h3><p>const_iterator (node_pointer_pointer p_p_cur=0, node_pointer_pointer p_p_end=0) bool operator!= (const const_iterator &amp;other) const node_const_pointer operator* () const const_iterator &amp; operator++ () const_iterator operator++ (int) const node_pointer_pointer operator-&gt; () const bool operator== (const const_iterator &amp;other) const</p><h3>Public Attributes</h3><p>node_pointer_pointer m_p_p_cur node_pointer_pointer m_p_p_end</p><h2>Detailed Description</h2> <h3>template&lt;typename _ATraits, typename Metadata&gt;</h3>
<p>struct __gnu_pbds::detail::pat_trie_base::_Inode&lt; _ATraits, Metadata &gt;::const_iterator&quot;Constant child iterator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
