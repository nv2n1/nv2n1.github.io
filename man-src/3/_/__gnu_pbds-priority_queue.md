---
title: "__gnu_pbds::priority_queue(3)"
name: "__gnu_pbds-priority_queue"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-priority_queue/"
description: "__gnu_pbds::priority_queue< _Tv, Cmp_Fn, Tag, _Alloc >"
---

<p>__gnu_pbds::priority_queue&lt; _Tv, Cmp_Fn, Tag, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;priority_queue.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef Cmp_Fn cmp_fn
typedef base_type::const_iterator const_iterator
typedef __rebind_va::const_pointer const_pointer
typedef __rebind_va::const_reference const_reference
typedef Tag container_category
typedef allocator_type::difference_type difference_type
typedef base_type::iterator iterator
typedef base_type::point_const_iterator point_const_iterator
typedef base_type::point_iterator point_iterator
typedef __rebind_va::pointer pointer
typedef __rebind_va::reference reference
typedef allocator_type::size_type size_type
typedef _Tv value_type</code></pre><h3>Public Member Functions</h3><pre><code>priority_queue (const cmp_fn &amp;r_cmp_fn)
Constructor taking some policy objects. r_cmp_fn will be copied by the Cmp_Fn object of the container object. priority_queue (const priority_queue &amp;other)
template&lt;typename It&gt; priority_queue (It first_it, It last_it)
Constructor taking __iterators to a range of value_types. The value_types between first_it and last_it will be inserted into the container object. template&lt;typename It&gt; priority_queue (It first_it, It last_it, const cmp_fn &amp;r_cmp_fn)
Constructor taking __iterators to a range of value_types and some policy objects The value_types between first_it and last_it will be inserted into the container object. r_cmp_fn will be copied by the cmp_fn object of the container object. priority_queue &amp; operator= (const priority_queue &amp;other)
void swap (priority_queue &amp;other)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tv, typename Cmp_Fn = std::less&lt;_Tv&gt;, typename Tag = pairing_heap_tag, typename _Alloc = std::allocator&lt;char&gt;&gt;</h3>
<p>class __gnu_pbds::priority_queue&lt; _Tv, Cmp_Fn, Tag, _Alloc &gt;&quot;A priority queue composed of one specific heap policy.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tv</i> Value type.
<br/>
<i>Cmp_Fn</i> Comparison functor.
<br/>
<i>Tag</i> Instantiating data structure type, see container_tag.
<br/>
<i>_Alloc</i> Allocator type.</p>
<p>Base is dispatched at compile time via Tag, from the following choices: binary_heap_tag, binomial_heap_tag, pairing_heap_tag, rc_binomial_heap_tag, thin_heap_tag</p>

<p>Base choices are: detail::binary_heap, detail::binomial_heap, detail::pairing_heap, detail::rc_binomial_heap, detail::thin_heap.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tv, typename Cmp_Fn = std::less&lt;_Tv&gt;, typename Tag = pairing_heap_tag, typename _Alloc = std::allocator&lt;char&gt;&gt; <b>__gnu_pbds::priority_queue</b>&lt; _Tv, Cmp_Fn, Tag, _Alloc &gt;::priority_queue (const cmp_fn &amp; r_cmp_fn) [inline]</h3>
<p>Constructor taking some policy objects. r_cmp_fn will be copied by the Cmp_Fn object of the container object.</p> <h3>template&lt;typename _Tv, typename Cmp_Fn = std::less&lt;_Tv&gt;, typename Tag = pairing_heap_tag, typename _Alloc = std::allocator&lt;char&gt;&gt; template&lt;typename It&gt; <b>__gnu_pbds::priority_queue</b>&lt; _Tv, Cmp_Fn, Tag, _Alloc &gt;::priority_queue (It first_it, It last_it) [inline]</h3>
<p>Constructor taking __iterators to a range of value_types. The value_types between first_it and last_it will be inserted into the container object.</p> <h3>template&lt;typename _Tv, typename Cmp_Fn = std::less&lt;_Tv&gt;, typename Tag = pairing_heap_tag, typename _Alloc = std::allocator&lt;char&gt;&gt; template&lt;typename It&gt; <b>__gnu_pbds::priority_queue</b>&lt; _Tv, Cmp_Fn, Tag, _Alloc &gt;::priority_queue (It first_it, It last_it, const cmp_fn &amp; r_cmp_fn) [inline]</h3>
<p>Constructor taking __iterators to a range of value_types and some policy objects The value_types between first_it and last_it will be inserted into the container object. r_cmp_fn will be copied by the cmp_fn object of the container object.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
