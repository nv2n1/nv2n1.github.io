---
title: "__gnu_pbds::detail::rb_tree_map(3)"
name: "__gnu_pbds-detail-rb_tree_map"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-rb_tree_map/"
description: "__gnu_pbds::detail::rb_tree_map< Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc > – Red-Black tree."
---

<p>__gnu_pbds::detail::rb_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; – Red-Black tree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rb_tree_.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef Cmp_Fn cmp_fn
typedef std::pair&lt; size_type, size_type &gt; comp_hash
typedef base_type::const_iterator const_iterator
typedef base_type::const_pointer const_pointer
typedef base_type::const_reference const_reference
typedef base_type::const_reverse_iterator const_reverse_iterator
typedef rb_tree_tag container_category
typedef _Alloc::difference_type difference_type
typedef base_type::iterator iterator
typedef base_type::key_const_pointer key_const_pointer
typedef base_type::key_const_reference key_const_reference
typedef base_type::key_pointer key_pointer
typedef base_type::key_reference key_reference
typedef base_type::key_type key_type
typedef base_type::mapped_const_pointer mapped_const_pointer
typedef base_type::mapped_const_reference mapped_const_reference
typedef base_type::mapped_pointer mapped_pointer
typedef base_type::mapped_reference mapped_reference
typedef base_type::mapped_type mapped_type
typedef __nothrowcopy::indicator no_throw_indicator
typedef traits_type::node_const_iterator node_const_iterator
typedef traits_type::node_iterator node_iterator
typedef base_type::node_update node_update
typedef base_type::const_iterator point_const_iterator
typedef base_type::point_iterator point_iterator
typedef base_type::pointer pointer
typedef base_type::reference reference
typedef base_type::reverse_iterator reverse_iterator
typedef _Alloc::size_type size_type
typedef integral_constant&lt; int, Store_Hash &gt; store_extra
typedef stored_data&lt; value_type, size_type, Store_Hash &gt; stored_data_type
typedef base_type::value_type value_type</code></pre><h3>Public Member Functions</h3><p>rb_tree_map (const Cmp_Fn &amp;) rb_tree_map (const Cmp_Fn &amp;, const node_update &amp;) rb_tree_map (const rb_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;) iterator begin () const_iterator begin () const void clear () template&lt;typename It&gt; void copy_from_range (It, It) bool empty () const iterator end () const_iterator end () const iterator erase (iterator) bool erase (key_const_reference) reverse_iterator erase (reverse_iterator) template&lt;typename Pred&gt; size_type erase_if (Pred) point_iterator find (key_const_reference) point_const_iterator find (key_const_reference) const Cmp_Fn &amp; get_cmp_fn () const Cmp_Fn &amp; get_cmp_fn () const std::pair&lt; point_iterator, bool &gt; insert (const_reference) void join (rb_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;) point_iterator lower_bound (key_const_reference) point_const_iterator lower_bound (key_const_reference) const size_type max_size () const node_iterator node_begin () Returns a node_iterator corresponding to the node at the root of the tree. node_const_iterator node_begin () const Returns a const node_iterator corresponding to the node at the root of the tree. node_iterator node_end () Returns a node_iterator corresponding to a node just after a leaf of the tree. node_const_iterator node_end () const Returns a const node_iterator corresponding to a node just after a leaf of the tree. mapped_reference operator[] (key_const_reference r_key) reverse_iterator rbegin () const_reverse_iterator rbegin () const reverse_iterator rend () const_reverse_iterator rend () const size_type size () const void split (key_const_reference, rb_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;) void swap (bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;) void swap (rb_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;) point_iterator upper_bound (key_const_reference) point_const_iterator upper_bound (key_const_reference) const</p><h3>Public Attributes</h3><p>no_throw_indicator m_no_throw_copies_indicator store_extra m_store_extra_indicator</p><h3>Protected Types</h3><pre><code>typedef node_alloc_traits::value_type node
typedef node_alloc_traits::allocator_type node_allocator
typedef traits_type::null_node_update_pointer null_node_update_pointer
typedef types_traits&lt; Key, Mapped, _Alloc, false &gt; traits_base</code></pre><h3>Protected Member Functions</h3><pre><code>void actual_erase_node (node_pointer)
template&lt;typename Node_Update_&gt; void apply_update (node_pointer, Node_Update_ *)
void apply_update (node_pointer, null_node_update_pointer)
std::pair&lt; node_pointer, bool &gt; erase (node_pointer)
node_pointer get_new_node_for_leaf_insert (const_reference, false_type)
node_pointer get_new_node_for_leaf_insert (const_reference, true_type)
void initialize_min_max ()
iterator insert_imp_empty (const_reference)
std::pair&lt; point_iterator, bool &gt; insert_leaf (const_reference)
iterator insert_leaf_new (const_reference, node_pointer, bool)
void join_finish (bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;)
bool join_prep (bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;)
size_type recursive_count (node_pointer) const
void rotate_left (node_pointer)
void rotate_parent (node_pointer)
void rotate_right (node_pointer)
void split_finish (bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;)
bool split_prep (key_const_reference, bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;)
void update_min_max_for_erased_node (node_pointer)
template&lt;typename Node_Update_&gt; void update_to_top (node_pointer, Node_Update_ *)
void update_to_top (node_pointer, null_node_update_pointer)
void value_swap (bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;)</code></pre><h3>Static Protected Member Functions</h3><pre><code>static void clear_imp (node_pointer)</code></pre><h3>Protected Attributes</h3><p>node_pointer m_p_head size_type m_size</p><h3>Static Protected Attributes</h3><p>static node_allocator s_node_allocator</p><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::rb_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;&quot;Red-Black tree.</p>
<p>This implementation uses an idea from the SGI STL (using a <i>header</i> node which is needed for efficient iteration).</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt; bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_iterator __gnu_pbds::detail::bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_begin () [inline], [inherited]</h3>
<p>Returns a node_iterator corresponding to the node at the root of the tree.</p> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt; bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_const_iterator __gnu_pbds::detail::bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_begin () const [inline], [inherited]</h3>
<p>Returns a const node_iterator corresponding to the node at the root of the tree.</p> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt; bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_iterator __gnu_pbds::detail::bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_end () [inline], [inherited]</h3>
<p>Returns a node_iterator corresponding to a node just after a leaf of the tree.</p> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt; bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_const_iterator __gnu_pbds::detail::bin_search_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_end () const [inline], [inherited]</h3>
<p>Returns a const node_iterator corresponding to a node just after a leaf of the tree.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
