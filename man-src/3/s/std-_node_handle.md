---
title: "std::_Node_handle(3)"
name: "std-_node_handle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_node_handle/"
description: "std::_Node_handle< _Key, _Value, _NodeAlloc > – Node handle type for maps."
---

<p>std::_Node_handle&lt; _Key, _Value, _NodeAlloc &gt; – Node handle type for maps.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;node_handle.h&gt;</code></pre><p>Inherits std::_Node_handle_common&lt; _Value, _NodeAlloc &gt;.</p><h3>Public Types</h3><p>using allocator_type using key_type using mapped_type</p><h3>Public Member Functions</h3><p>_Node_handle (_Node_handle &amp;&amp;) noexcept=default bool empty () const noexcept allocator_type get_allocator () const noexcept key_type &amp; key () const noexcept mapped_type &amp; mapped () const noexcept operator bool () const noexcept _Node_handle &amp; operator= (_Node_handle &amp;&amp;) noexcept=default void swap (_Node_handle &amp;__nh) noexcept</p><h3>Friends</h3><pre><code>template&lt;typename _Key2, typename _Value2, typename _ValueAlloc, typename _ExtractKey, typename _Equal, typename _Hash, typename _RangeHash, typename _Unused, typename _RehashPolicy, typename _Traits&gt; class _Hashtable
template&lt;typename _Key2, typename _Value2, typename _KeyOfValue, typename _Compare, typename _ValueAlloc&gt; class _Rb_tree
void swap (_Node_handle &amp;__x, _Node_handle &amp;__y) noexcept(noexcept(__x.swap(__y)))</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Key, typename _Value, typename _NodeAlloc&gt;</h3>
<p>class std::_Node_handle&lt; _Key, _Value, _NodeAlloc &gt;&quot;Node handle type for maps.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
