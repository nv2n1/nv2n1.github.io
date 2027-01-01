---
title: "__gnu_pbds::detail::pat_trie_base__Inode(3)"
name: "__gnu_pbds-detail-pat_trie_base__inode"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-pat_trie_base__inode/"
description: "__gnu_pbds::detail::pat_trie_base::_Inode< _ATraits, Metadata > – Internal node type, PATRICIA tree."
---

<p>__gnu_pbds::detail::pat_trie_base::_Inode&lt; _ATraits, Metadata &gt; – Internal node type, PATRICIA tree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pat_trie_base.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::pat_trie_base::_Node_base&lt; _ATraits, Metadata &gt;.</p><h3>Classes</h3><p>struct const_iterator Constant child iterator. struct iterator Child iterator.</p><h3>Public Types</h3><pre><code>enum { arr_size }
typedef detail::rebind_traits&lt; _Alloc, node_pointer &gt; __rebind_np
typedef base_type::allocator_type _Alloc
typedef base_type::access_traits access_traits
typedef _Alloc allocator_type
typedef _Node_base&lt; _ATraits, Metadata &gt; base_type
typedef __rebind_np::pointer node_pointer_pointer
typedef __rebind_np::reference node_pointer_reference
typedef _Alloc::size_type size_type
typedef base_type::type_traits type_traits
typedef type_traits::value_type value_type</code></pre><h3>Public Member Functions</h3><pre><code>_Inode (size_type, const a_const_iterator)
node_pointer add_child (node_pointer, a_const_iterator, a_const_iterator, a_const_pointer)
iterator begin ()
const_iterator begin () const
iterator end ()
const_iterator end () const
iterator get_child_it (a_const_iterator, a_const_iterator, a_const_pointer)
node_pointer get_child_node (a_const_iterator, a_const_iterator, a_const_pointer)
node_const_pointer get_child_node (a_const_iterator, a_const_iterator, a_const_pointer) const
size_type get_e_ind () const
node_const_pointer get_join_child (node_const_pointer, a_const_pointer) const
node_pointer get_join_child (node_pointer, a_const_pointer)
node_pointer get_lower_bound_child_node (a_const_iterator, a_const_iterator, size_type, a_const_pointer)
leaf_pointer leftmost_descendant ()
leaf_const_pointer leftmost_descendant () const
a_const_iterator pref_b_it () const
a_const_iterator pref_e_it () const
void remove_child (iterator)
void remove_child (node_pointer)
void replace_child (node_pointer, a_const_iterator, a_const_iterator, a_const_pointer)
leaf_pointer rightmost_descendant ()
leaf_const_pointer rightmost_descendant () const
bool should_be_mine (a_const_iterator, a_const_iterator, size_type, a_const_pointer) const
void update_prefixes (a_const_pointer)</code></pre><h3>Public Attributes</h3><p>node_pointer m_p_parent const node_type m_type</p><h2>Detailed Description</h2> <h3>template&lt;typename _ATraits, typename Metadata&gt;</h3>
<p>struct __gnu_pbds::detail::pat_trie_base::_Inode&lt; _ATraits, Metadata &gt;&quot;Internal node type, PATRICIA tree.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
