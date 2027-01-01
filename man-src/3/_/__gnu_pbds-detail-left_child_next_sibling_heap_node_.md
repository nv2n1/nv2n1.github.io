---
title: "__gnu_pbds::detail::left_child_next_sibling_heap_node_(3)"
name: "__gnu_pbds-detail-left_child_next_sibling_heap_node_"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-left_child_next_sibling_heap_node_/"
description: "__gnu_pbds::detail::left_child_next_sibling_heap_node_< _Value, _Metadata, _Alloc > – Node."
---

<p>__gnu_pbds::detail::left_child_next_sibling_heap_node_&lt; _Value, _Metadata, _Alloc &gt; – Node.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;node.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Metadata metadata_type
typedef rebind_traits&lt; _Alloc, this_type &gt;::pointer node_pointer
typedef _Alloc::size_type size_type
typedef _Value value_type</code></pre><h3>Public Attributes</h3><p>metadata_type m_metadata node_pointer m_p_l_child node_pointer m_p_next_sibling node_pointer m_p_prev_or_parent value_type m_value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Value, typename _Metadata, typename _Alloc&gt;</h3>
<p>struct __gnu_pbds::detail::left_child_next_sibling_heap_node_&lt; _Value, _Metadata, _Alloc &gt;&quot;Node.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
