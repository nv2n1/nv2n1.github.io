---
title: "__gnu_pbds::detail::pat_trie_base__Node_citer(3)"
name: "__gnu_pbds-detail-pat_trie_base__node_citer"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-pat_trie_base__node_citer/"
description: "__gnu_pbds::detail::pat_trie_base::_Node_citer< Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc > – Node const iterator."
---

<p>__gnu_pbds::detail::pat_trie_base::_Node_citer&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt; – Node const iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pat_trie_base.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::detail::pat_trie_base::_Node_iter&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef value_type const_reference
typedef trivial_iterator_difference_type difference_type
typedef trivial_iterator_tag iterator_category
typedef rebind_traits&lt; _Alloc, metadata_type &gt;::const_reference metadata_const_reference
Const metadata reference type. typedef Node::metadata_type metadata_type
Metadata type. typedef value_type reference
typedef _Alloc::size_type size_type
typedef _CIterator value_type</code></pre><h3>Public Member Functions</h3><p>_Node_citer (node_pointer p_nd=0, a_const_pointer p_traits=0) _Node_citer get_child (size_type i) const Returns a __const node __iterator to the corresponding node's i-th child. metadata_const_reference get_metadata () const Metadata access. size_type num_children () const Returns the number of children in the corresponding node. bool operator!= (const _Node_citer &amp;other) const Compares content (negatively) to a different iterator object. const_reference operator* () const Const access; returns the __const iterator* associated with the current leaf. bool operator== (const _Node_citer &amp;other) const Compares content to a different iterator object. std::pair&lt; a_const_iterator, a_const_iterator &gt; valid_prefix () const Subtree valid prefix.</p><h3>Public Attributes</h3><p>node_pointer m_p_nd a_const_pointer m_p_traits</p><h3>Protected Types</h3><pre><code>typedef Node::a_const_iterator a_const_iterator
typedef Node::a_const_pointer a_const_pointer
typedef rebind_traits&lt; _Alloc, Inode &gt;::const_pointer inode_const_pointer
typedef rebind_traits&lt; _Alloc, Inode &gt;::pointer inode_pointer
typedef rebind_traits&lt; _Alloc, Leaf &gt;::const_pointer leaf_const_pointer
typedef rebind_traits&lt; _Alloc, Leaf &gt;::pointer leaf_pointer
typedef rebind_traits&lt; _Alloc, Node &gt;::pointer node_pointer</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::pat_trie_base::_Node_citer&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;&quot;Node const iterator.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt; typedef <b>rebind_traits</b>&lt;_Alloc,<b>metadata_type</b>&gt;::const_reference <b>__gnu_pbds::detail::pat_trie_base::_Node_citer</b>&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;::metadata_const_reference</h3>
<p>Const metadata reference type.</p> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt; typedef Node::metadata_type <b>__gnu_pbds::detail::pat_trie_base::_Node_citer</b>&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;::metadata_type</h3>
<p>Metadata type.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt; _Node_citer <b>__gnu_pbds::detail::pat_trie_base::_Node_citer</b>&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;::get_child (size_type i) const [inline]</h3>
<p>Returns a __const node __iterator to the corresponding node's i-th child.</p> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt; <b>metadata_const_reference</b> <b>__gnu_pbds::detail::pat_trie_base::_Node_citer</b>&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;::get_metadata () const [inline]</h3>
<p>Metadata access.</p> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt; size_type <b>__gnu_pbds::detail::pat_trie_base::_Node_citer</b>&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;::num_children () const [inline]</h3>
<p>Returns the number of children in the corresponding node.</p>
<p>Referenced by <b>__gnu_pbds::detail::pat_trie_base::_Node_citer&lt; node, leaf, head, inode, const_iterator, iterator, _Alloc &gt;::operator*()</b>.</p> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt; bool <b>__gnu_pbds::detail::pat_trie_base::_Node_citer</b>&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;::operator!= (const _Node_citer&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt; &amp; other) const [inline]</h3>
<p>Compares content (negatively) to a different iterator object.</p> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt; const_reference <b>__gnu_pbds::detail::pat_trie_base::_Node_citer</b>&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;::operator* () const [inline]</h3>
<p>Const access; returns the __const iterator* associated with the current leaf.</p> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt; bool <b>__gnu_pbds::detail::pat_trie_base::_Node_citer</b>&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;::operator== (const _Node_citer&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt; &amp; other) const [inline]</h3>
<p>Compares content to a different iterator object.</p> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, typename _CIterator, typename Iterator, typename _Alloc&gt; <b>std::pair</b>&lt; a_const_iterator, a_const_iterator &gt; <b>__gnu_pbds::detail::pat_trie_base::_Node_citer</b>&lt; Node, Leaf, Head, Inode, _CIterator, Iterator, _Alloc &gt;::valid_prefix () const [inline]</h3>
<p>Subtree valid prefix.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
