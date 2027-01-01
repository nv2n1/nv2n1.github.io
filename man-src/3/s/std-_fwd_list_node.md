---
title: "std::_Fwd_list_node(3)"
name: "std-_fwd_list_node"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_fwd_list_node/"
description: "std::_Fwd_list_node< _Tp > – A helper node class for forward_list. This is just a linked list with uninitialized storage for a data value in each node. There is a sorting utility method."
---

<p>std::_Fwd_list_node&lt; _Tp &gt; – A helper node class for forward_list. This is just a linked list with uninitialized storage for a data value in each node. There is a sorting utility method.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;forward_list.h&gt;</code></pre><p>Inherits std::_Fwd_list_node_base.</p><h3>Public Member Functions</h3><p>void _M_reverse_after () noexcept _Fwd_list_node_base * _M_transfer_after (_Fwd_list_node_base *__begin, _Fwd_list_node_base *__end) noexcept const _Tp * _M_valptr () const noexcept _Tp * _M_valptr () noexcept</p><h3>Public Attributes</h3><p>_Fwd_list_node_base * _M_next __gnu_cxx::__aligned_buffer&lt; _Tp &gt; _M_storage</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::_Fwd_list_node&lt; _Tp &gt;&quot;A helper node class for forward_list. This is just a linked list with uninitialized storage for a data value in each node. There is a sorting utility method.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
