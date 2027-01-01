---
title: "std::_List_node(3)"
name: "std-_list_node"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_list_node/"
description: "std::_List_node< _Tp > – An actual node in the list."
---

<p>std::_List_node&lt; _Tp &gt; – An actual node in the list.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_list.h&gt;</code></pre><p>Inherits std::__detail::_List_node_base.</p><h3>Public Member Functions</h3><p>void _M_hook (_List_node_base *const __position) noexcept void _M_reverse () noexcept void _M_transfer (_List_node_base *const __first, _List_node_base *const __last) noexcept void _M_unhook () noexcept _Tp * _M_valptr () _Tp const * _M_valptr () const</p><h3>Static Public Member Functions</h3><p>static void swap (_List_node_base &amp;__x, _List_node_base &amp;__y) noexcept</p><h3>Public Attributes</h3><p>_List_node_base * _M_next _List_node_base * _M_prev __gnu_cxx::__aligned_membuf&lt; _Tp &gt; _M_storage</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::_List_node&lt; _Tp &gt;&quot;An actual node in the list.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
