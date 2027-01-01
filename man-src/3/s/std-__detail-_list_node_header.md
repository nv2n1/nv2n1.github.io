---
title: "std::__detail::_List_node_header(3)"
name: "std-__detail-_list_node_header"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__detail-_list_node_header/"
description: "std::__detail::_List_node_header – The list node header."
---

<p>std::__detail::_List_node_header – The list node header.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_list.h&gt;</code></pre><p>Inherits std::__detail::_List_node_base.</p><h3>Public Member Functions</h3><p>_List_node_header (_List_node_header &amp;&amp;__x) noexcept void _M_hook (_List_node_base *const __position) noexcept void _M_init () noexcept void _M_move_nodes (_List_node_header &amp;&amp;__x) void _M_reverse () noexcept void _M_transfer (_List_node_base *const __first, _List_node_base *const __last) noexcept void _M_unhook () noexcept</p><h3>Static Public Member Functions</h3><p>static void swap (_List_node_base &amp;__x, _List_node_base &amp;__y) noexcept</p><h3>Public Attributes</h3><p>_List_node_base * _M_next _List_node_base * _M_prev</p><h2>Detailed Description</h2>
<p>The list node header.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
