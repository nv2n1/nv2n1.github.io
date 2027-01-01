---
title: "__gnu_pbds::detail::ov_tree_map_cond_dtor(3)"
name: "__gnu_pbds-detail-ov_tree_map_cond_dtor"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-ov_tree_map_cond_dtor/"
description: "__gnu_pbds::detail::ov_tree_map< Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc >::cond_dtor< Size_Type > – Conditional destructor."
---

<p>__gnu_pbds::detail::ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::cond_dtor&lt; Size_Type &gt; – Conditional destructor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ov_tree_map_.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>cond_dtor (value_vector a_vec, iterator &amp;r_last_it, Size_Type total_size)
void set_no_action ()</code></pre><h3>Protected Attributes</h3><p>value_vector m_a_vec const Size_Type m_max_size bool m_no_action iterator &amp; m_r_last_it</p><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt;</h3>
<p>template&lt;typename Size_Type&gt; <br/> class __gnu_pbds::detail::ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::cond_dtor&lt; Size_Type &gt;&quot;Conditional destructor.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
