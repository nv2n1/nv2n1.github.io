---
title: "__gnu_pbds::detail::binary_heap(3)"
name: "__gnu_pbds-detail-binary_heap"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-binary_heap/"
description: "__gnu_pbds::detail::binary_heap< Value_Type, Cmp_Fn, _Alloc >"
---

<p>__gnu_pbds::detail::binary_heap&lt; Value_Type, Cmp_Fn, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;binary_heap_.hpp&gt;</code></pre><p>Inherits .</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef Cmp_Fn cmp_fn
typedef cond_dealtor&lt; value_type, _Alloc &gt; cond_dealtor_t
typedef binary_heap_const_iterator_&lt; value_type, entry, simple_value, _Alloc &gt; const_iterator
typedef __rebind_v::const_pointer const_pointer
typedef __rebind_v::const_reference const_reference
typedef _Alloc::difference_type difference_type
typedef __conditional_type&lt; simple_value, value_type, pointer &gt;::__type entry
typedef rebind_traits&lt; _Alloc, entry &gt;::allocator_type entry_allocator
typedef entry_cmp&lt; Value_Type, Cmp_Fn, _Alloc, is_simple&lt; Value_Type &gt;::value &gt;::type entry_cmp
typedef rebind_traits&lt; _Alloc, entry &gt;::pointer entry_pointer
typedef const_iterator iterator
typedef binary_heap_point_const_iterator_&lt; value_type, entry, simple_value, _Alloc &gt; point_const_iterator
typedef point_const_iterator point_iterator
typedef __rebind_v::pointer pointer
typedef __rebind_v::reference reference
typedef __gnu_pbds::detail::resize_policy&lt; typename _Alloc::size_type &gt; resize_policy
typedef _Alloc::size_type size_type
typedef Value_Type value_type</code></pre><h3>Public Member Functions</h3><p>binary_heap (const binary_heap &amp;) binary_heap (const cmp_fn &amp;) iterator begin () const_iterator begin () const void clear () bool empty () const iterator end () const_iterator end () const void erase (point_iterator) void erase_at (entry_pointer, size_type, false_type) void erase_at (entry_pointer, size_type, true_type) template&lt;typename Pred&gt; size_type erase_if (Pred) Cmp_Fn &amp; get_cmp_fn () const Cmp_Fn &amp; get_cmp_fn () const size_type get_new_size_for_arbitrary (size_type) const size_type get_new_size_for_grow () const size_type get_new_size_for_shrink () const bool grow_needed (size_type) const void join (binary_heap &amp;) size_type max_size () const void modify (point_iterator, const_reference) void notify_arbitrary (size_type) void notify_grow_resize () void notify_shrink_resize () void pop () point_iterator push (const_reference) bool resize_needed_for_grow (size_type) const bool resize_needed_for_shrink (size_type) const bool shrink_needed (size_type) const size_type size () const template&lt;typename Pred&gt; void split (Pred, binary_heap &amp;) void swap (binary_heap &amp;) void swap (resize_policy&lt; _Alloc::size_type &gt; &amp;) const_reference top () const</p><h3>Static Public Attributes</h3><p>static const _Alloc::size_type min_size</p><h3>Protected Member Functions</h3><pre><code>template&lt;typename It&gt; void copy_from_range (It, It)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Value_Type, typename Cmp_Fn, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::binary_heap&lt; Value_Type, Cmp_Fn, _Alloc &gt;&quot;Binary heaps composed of resize and compare policies.</p>

<p>Based on CLRS.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
