---
title: "__gnu_pbds::lu_move_to_front_policy(3)"
name: "__gnu_pbds-lu_move_to_front_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-lu_move_to_front_policy/"
description: "__gnu_pbds::lu_move_to_front_policy< _Alloc >"
---

<p>__gnu_pbds::lu_move_to_front_policy&lt; _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;list_update_policy.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef detail::rebind_traits&lt; _Alloc, metadata_type &gt;::reference metadata_reference
Reference to metadata on which this functor operates. typedef null_type metadata_type
Metadata on which this functor operates.</code></pre><h3>Public Member Functions</h3><p>metadata_type operator() () const Creates a metadata object. bool operator() (metadata_reference r_metadata) const Decides whether a metadata object should be moved to the front of the list.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Alloc = std::allocator&lt;char&gt;&gt;</h3>
<p>class __gnu_pbds::lu_move_to_front_policy&lt; _Alloc &gt;&quot;A list-update policy that unconditionally moves elements to the front of the list. A null type means that each link in a list-based container does not actually need metadata.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Alloc = std::allocator&lt;char&gt;&gt; typedef <b>detail::rebind_traits</b>&lt;_Alloc,<b>metadata_type</b>&gt;::reference <b>__gnu_pbds::lu_move_to_front_policy</b>&lt; _Alloc &gt;::metadata_reference</h3>
<p>Reference to metadata on which this functor operates.</p> <h3>template&lt;typename _Alloc = std::allocator&lt;char&gt;&gt; typedef <b>null_type</b> <b>__gnu_pbds::lu_move_to_front_policy</b>&lt; _Alloc &gt;::metadata_type</h3>
<p>Metadata on which this functor operates.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Alloc = std::allocator&lt;char&gt;&gt; <b>metadata_type</b> <b>__gnu_pbds::lu_move_to_front_policy</b>&lt; _Alloc &gt;::operator() () const [inline]</h3>
<p>Creates a metadata object.</p> <h3>template&lt;typename _Alloc = std::allocator&lt;char&gt;&gt; bool <b>__gnu_pbds::lu_move_to_front_policy</b>&lt; _Alloc &gt;::operator() (<b>metadata_reference</b> r_metadata) const [inline]</h3>
<p>Decides whether a metadata object should be moved to the front of the list.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
