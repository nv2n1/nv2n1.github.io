---
title: "std::_Fwd_list_node_base(3)"
name: "std-_fwd_list_node_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_fwd_list_node_base/"
description: "std::_Fwd_list_node_base – A helper basic node class for forward_list. This is just a linked list with nothing inside it. There are purely list shuffling utility methods here."
---

<p>std::_Fwd_list_node_base – A helper basic node class for forward_list. This is just a linked list with nothing inside it. There are purely list shuffling utility methods here.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;forward_list.h&gt;</code></pre><p>Inherited by std::_Fwd_list_node&lt; _Tp &gt;.</p><h3>Public Member Functions</h3><p>_Fwd_list_node_base (_Fwd_list_node_base &amp;&amp;__x) noexcept _Fwd_list_node_base (const _Fwd_list_node_base &amp;)=delete void _M_reverse_after () noexcept _Fwd_list_node_base * _M_transfer_after (_Fwd_list_node_base *__begin, _Fwd_list_node_base *__end) noexcept _Fwd_list_node_base &amp; operator= (_Fwd_list_node_base &amp;&amp;__x) noexcept _Fwd_list_node_base &amp; operator= (const _Fwd_list_node_base &amp;)=delete</p><h3>Public Attributes</h3><p>_Fwd_list_node_base * _M_next</p><h2>Detailed Description</h2>
<p>A helper basic node class for forward_list. This is just a linked list with nothing inside it. There are purely list shuffling utility methods here.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
