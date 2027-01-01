---
title: "__gnu_pbds::detail::ov_tree_node_const_it_(3)"
name: "__gnu_pbds-detail-ov_tree_node_const_it_"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-ov_tree_node_const_it_/"
description: "__gnu_pbds::detail::ov_tree_node_const_it_< Value_Type, Metadata_Type, _Alloc > – Const node reference."
---

<p>__gnu_pbds::detail::ov_tree_node_const_it_&lt; Value_Type, Metadata_Type, _Alloc &gt; – Const node reference.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;node_iterators.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::detail::ov_tree_node_it_&lt; Value_Type, Metadata_Type, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef rebind_traits&lt; _Alloc, typenameremove_const&lt; Value_Type &gt;::type &gt;::const_pointer const_reference
typedef trivial_iterator_difference_type difference_type
typedef trivial_iterator_tag iterator_category
typedef rebind_traits&lt; _Alloc, metadata_type &gt;::const_reference metadata_const_reference
typedef Metadata_Type metadata_type
typedef rebind_traits&lt; _Alloc, typenameremove_const&lt; Value_Type &gt;::type &gt;::const_pointer reference
typedef rebind_traits&lt; _Alloc, Value_Type &gt;::const_pointer value_type</code></pre><h3>Public Member Functions</h3><p>ov_tree_node_const_it_ (const_pointer p_nd=0, const_pointer p_begin_nd=0, const_pointer p_end_nd=0, const_metadata_pointer p_metadata=0) this_type get_l_child () const Returns the node iterator associated with the left node. metadata_const_reference get_metadata () const this_type get_r_child () const Returns the node iterator associated with the right node. bool operator!= (const this_type &amp;other) const const_reference operator* () const bool operator== (const this_type &amp;other) const</p><h3>Public Attributes</h3><p>pointer m_p_begin_value pointer m_p_end_value const_metadata_pointer m_p_metadata pointer m_p_value</p><h3>Protected Types</h3><pre><code>typedef rebind_traits&lt; _Alloc, Metadata_Type &gt;::const_pointer const_metadata_pointer
typedef rebind_traits&lt; _Alloc, Value_Type &gt;::const_pointer const_pointer
typedef rebind_traits&lt; _Alloc, Value_Type &gt;::pointer pointer
typedef ov_tree_node_const_it_&lt; Value_Type, Metadata_Type, _Alloc &gt; this_type</code></pre><h3>Static Protected Member Functions</h3><pre><code>template&lt;typename Ptr&gt; static Ptr mid_pointer (Ptr p_begin, Ptr p_end)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Value_Type, typename Metadata_Type, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::ov_tree_node_const_it_&lt; Value_Type, Metadata_Type, _Alloc &gt;&quot;Const node reference.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Value_Type, typename Metadata_Type, typename _Alloc&gt; this_type <b>__gnu_pbds::detail::ov_tree_node_const_it_</b>&lt; Value_Type, Metadata_Type, _Alloc &gt;::get_l_child () const [inline]</h3>
<p>Returns the node iterator associated with the left node.</p> <h3>template&lt;typename Value_Type, typename Metadata_Type, typename _Alloc&gt; this_type <b>__gnu_pbds::detail::ov_tree_node_const_it_</b>&lt; Value_Type, Metadata_Type, _Alloc &gt;::get_r_child () const [inline]</h3>
<p>Returns the node iterator associated with the right node.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
