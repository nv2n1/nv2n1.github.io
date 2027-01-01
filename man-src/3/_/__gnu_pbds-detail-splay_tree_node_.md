---
title: "__gnu_pbds::detail::splay_tree_node_(3)"
name: "__gnu_pbds-detail-splay_tree_node_"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-splay_tree_node_/"
description: "__gnu_pbds::detail::splay_tree_node_< Value_Type, Metadata, _Alloc > – Node for splay tree."
---

<p>__gnu_pbds::detail::splay_tree_node_&lt; Value_Type, Metadata, _Alloc &gt; – Node for splay tree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;node.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef rebind_traits&lt; _Alloc, metadata_type &gt;::const_reference metadata_const_reference
typedef rebind_traits&lt; _Alloc, metadata_type &gt;::reference metadata_reference
typedef Metadata metadata_type
typedef rebind_traits&lt; _Alloc, splay_tree_node_ &gt;::pointer node_pointer
typedef Value_Type value_type</code></pre><h3>Public Member Functions</h3><p>metadata_reference get_metadata () metadata_const_reference get_metadata () const bool special () const</p><h3>Public Attributes</h3><p>metadata_type m_metadata node_pointer m_p_left node_pointer m_p_parent node_pointer m_p_right bool m_special value_type m_value</p><h2>Detailed Description</h2> <h3>template&lt;typename Value_Type, class Metadata, typename _Alloc&gt;</h3>
<p>struct __gnu_pbds::detail::splay_tree_node_&lt; Value_Type, Metadata, _Alloc &gt;&quot;Node for splay tree.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
