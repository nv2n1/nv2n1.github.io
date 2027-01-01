---
title: "std::__detail::_List_node_base(3)"
name: "std-__detail-_list_node_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__detail-_list_node_base/"
description: "std::__detail::_List_node_base – Common part of a node in the list."
---

<p>std::__detail::_List_node_base – Common part of a node in the list.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_list.h&gt;</code></pre><p>Inherited by std::_List_node&lt; _Tp &gt;, and std::__detail::_List_node_header.</p><h3>Public Member Functions</h3><p>void _M_hook (_List_node_base *const __position) noexcept void _M_reverse () noexcept void _M_transfer (_List_node_base *const __first, _List_node_base *const __last) noexcept void _M_unhook () noexcept</p><h3>Static Public Member Functions</h3><p>static void swap (_List_node_base &amp;__x, _List_node_base &amp;__y) noexcept</p><h3>Public Attributes</h3><p>_List_node_base * _M_next _List_node_base * _M_prev</p><h2>Detailed Description</h2>
<p>Common part of a node in the list.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
