---
title: "__gnu_pbds::lu_counter_policy(3)"
name: "__gnu_pbds-lu_counter_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-lu_counter_policy/"
description: "__gnu_pbds::lu_counter_policy< Max_Count, _Alloc >"
---

<p>__gnu_pbds::lu_counter_policy&lt; Max_Count, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;list_update_policy.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::lu_counter_policy_base&lt; Size_Type &gt;.</p><h3>Public Types</h3><pre><code>enum { max_count }
typedef _Alloc allocator_type
typedef detail::rebind_traits&lt; _Alloc, metadata_type &gt;::reference metadata_reference
Reference to metadata on which this functor operates. typedef detail::lu_counter_metadata&lt; size_type &gt; metadata_type
Metadata on which this functor operates. typedef allocator_type::size_type size_type</code></pre><h3>Public Member Functions</h3><p>metadata_type operator() () const Creates a metadata object. bool operator() (metadata_reference r_data) const Decides whether a metadata object should be moved to the front of the list.</p><h3>Private Member Functions</h3><p>template&lt;typename Metadata_Reference&gt; bool operator() (Metadata_Reference r_data, size_type m_max_count) const lu_counter_metadata&lt; size_type &gt; operator() (size_type max_size) const</p><h2>Detailed Description</h2> <h3>template&lt;std::size_t Max_Count = 5, typename _Alloc = std::allocator&lt;char&gt;&gt;</h3>
<p>class __gnu_pbds::lu_counter_policy&lt; Max_Count, _Alloc &gt;&quot;A list-update policy that moves elements to the front of the list based on the counter algorithm.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;std::size_t Max_Count = 5, typename _Alloc = std::allocator&lt;char&gt;&gt; typedef <b>detail::rebind_traits</b>&lt;_Alloc,<b>metadata_type</b>&gt;::reference <b>__gnu_pbds::lu_counter_policy</b>&lt; Max_Count, _Alloc &gt;::metadata_reference</h3>
<p>Reference to metadata on which this functor operates.</p> <h3>template&lt;std::size_t Max_Count = 5, typename _Alloc = std::allocator&lt;char&gt;&gt; typedef <b>detail::lu_counter_metadata</b>&lt;size_type&gt; <b>__gnu_pbds::lu_counter_policy</b>&lt; Max_Count, _Alloc &gt;::metadata_type</h3>
<p>Metadata on which this functor operates.</p> <h2>Member Enumeration Documentation</h2> <h3>template&lt;std::size_t Max_Count = 5, typename _Alloc = std::allocator&lt;char&gt;&gt; anonymous enum</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>max_count </i></b></dt> 
<dd>When some element is accessed this number of times, it will be moved to the front of the list.</dd>
</dl> <h2>Member Function Documentation</h2> <h3>template&lt;std::size_t Max_Count = 5, typename _Alloc = std::allocator&lt;char&gt;&gt; <b>metadata_type</b> <b>__gnu_pbds::lu_counter_policy</b>&lt; Max_Count, _Alloc &gt;::operator() () const [inline]</h3>
<p>Creates a metadata object.</p>
<p>References <b>max_count</b>.</p> <h3>template&lt;std::size_t Max_Count = 5, typename _Alloc = std::allocator&lt;char&gt;&gt; bool <b>__gnu_pbds::lu_counter_policy</b>&lt; Max_Count, _Alloc &gt;::operator() (<b>metadata_reference</b> r_data) const [inline]</h3>
<p>Decides whether a metadata object should be moved to the front of the list.</p>
<p>References <b>max_count</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
