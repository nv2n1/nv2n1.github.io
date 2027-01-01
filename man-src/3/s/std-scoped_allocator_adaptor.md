---
title: "std::scoped_allocator_adaptor(3)"
name: "std-scoped_allocator_adaptor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-scoped_allocator_adaptor/"
description: "std::scoped_allocator_adaptor< _OuterAlloc, _InnerAllocs > – An adaptor to recursively pass an allocator to the objects it constructs."
---

<p>std::scoped_allocator_adaptor&lt; _OuterAlloc, _InnerAllocs &gt; – An adaptor to recursively pass an allocator to the objects it constructs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;scoped_allocator&gt;</code></pre><h3>Public Types</h3><pre><code>typedef __traits::const_pointer const_pointer
typedef __traits::const_void_pointer const_void_pointer
typedef __traits::difference_type difference_type
typedef __inner_type::__type inner_allocator_type
typedef __and_&lt; typename__traits::is_always_equal, typenameallocator_traits&lt; _InnerAllocs &gt;::is_always_equal... &gt;::type is_always_equal
typedef _OuterAlloc outer_allocator_type
typedef __traits::pointer pointer
typedef __or_&lt; typename__traits::propagate_on_container_copy_assignment, typenameallocator_traits&lt; _InnerAllocs &gt;::propagate_on_container_copy_assignment... &gt;::type propagate_on_container_copy_assignment
typedef __or_&lt; typename__traits::propagate_on_container_move_assignment, typenameallocator_traits&lt; _InnerAllocs &gt;::propagate_on_container_move_assignment... &gt;::type propagate_on_container_move_assignment
typedef __or_&lt; typename__traits::propagate_on_container_swap, typenameallocator_traits&lt; _InnerAllocs &gt;::propagate_on_container_swap... &gt;::type propagate_on_container_swap
typedef __traits::size_type size_type
typedef __traits::value_type value_type
typedef __traits::void_pointer void_pointer</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _Outer2, typename = _Constructible&lt;_Outer2&gt;&gt; scoped_allocator_adaptor (_Outer2 &amp;&amp;__outer, const _InnerAllocs &amp;... __inner) scoped_allocator_adaptor (const scoped_allocator_adaptor &amp;__other) template&lt;typename _Outer2, typename = _Constructible&lt;const _Outer2&amp;&gt;&gt; scoped_allocator_adaptor (const scoped_allocator_adaptor&lt; _Outer2, _InnerAllocs... &gt; &amp;__other) scoped_allocator_adaptor (scoped_allocator_adaptor &amp;&amp;__other) template&lt;typename _Outer2, typename = _Constructible&lt;_Outer2&gt;&gt; scoped_allocator_adaptor (scoped_allocator_adaptor&lt; _Outer2, _InnerAllocs... &gt; &amp;&amp;__other) pointer allocate (size_type __n) pointer allocate (size_type __n, const_void_pointer __hint) template&lt;typename _Tp, typename... _Args&gt; __not_pair&lt; _Tp &gt;::type construct (_Tp *__p, _Args &amp;&amp;... __args) template&lt;typename _T1, typename _T2&gt; void construct (pair&lt; _T1, _T2 &gt; *__p) template&lt;typename _T1, typename _T2, typename _Up, typename _Vp&gt; void construct (pair&lt; _T1, _T2 &gt; *__p, _Up &amp;&amp;__u, _Vp &amp;&amp;__v) template&lt;typename _T1, typename _T2, typename _Up, typename _Vp&gt; void construct (pair&lt; _T1, _T2 &gt; *__p, const pair&lt; _Up, _Vp &gt; &amp;__x) template&lt;typename _T1, typename _T2, typename _Up, typename _Vp&gt; void construct (pair&lt; _T1, _T2 &gt; *__p, pair&lt; _Up, _Vp &gt; &amp;&amp;__x) template&lt;typename _T1, typename _T2, typename... _Args1, typename... _Args2&gt; void construct (pair&lt; _T1, _T2 &gt; *__p, piecewise_construct_t, tuple&lt; _Args1... &gt; __x, tuple&lt; _Args2... &gt; __y) void deallocate (pointer __p, size_type __n) template&lt;typename _Tp&gt; void destroy (_Tp *__p) const inner_allocator_type &amp; inner_allocator () const noexcept inner_allocator_type &amp; inner_allocator () noexcept size_type max_size () const scoped_allocator_adaptor &amp; operator= (const scoped_allocator_adaptor &amp;)=default scoped_allocator_adaptor &amp; operator= (scoped_allocator_adaptor &amp;&amp;)=default const outer_allocator_type &amp; outer_allocator () const noexcept outer_allocator_type &amp; outer_allocator () noexcept scoped_allocator_adaptor select_on_container_copy_construction () const</p><h3>Friends</h3><p>template&lt;typename...&gt; class __inner_type_impl template&lt;typename _OutA1, typename _OutA2, typename... _InA&gt; bool operator== (const scoped_allocator_adaptor&lt; _OutA1, _InA... &gt; &amp;__a, const scoped_allocator_adaptor&lt; _OutA2, _InA... &gt; &amp;__b) noexcept</p><h3>Related Symbols</h3><p>(Note that these are not member symbols.) template&lt;typename _OutA1, typename _OutA2, typename... _InA&gt; bool operator!= (const scoped_allocator_adaptor&lt; _OutA1, _InA... &gt; &amp;__a, const scoped_allocator_adaptor&lt; _OutA2, _InA... &gt; &amp;__b) noexcept template&lt;typename _OutA1, typename _OutA2, typename... _InA&gt; bool operator== (const scoped_allocator_adaptor&lt; _OutA1, _InA... &gt; &amp;__a, const scoped_allocator_adaptor&lt; _OutA2, _InA... &gt; &amp;__b) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _OuterAlloc, typename... _InnerAllocs&gt;</h3>
<p>class std::scoped_allocator_adaptor&lt; _OuterAlloc, _InnerAllocs &gt;&quot;An adaptor to recursively pass an allocator to the objects it constructs.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
