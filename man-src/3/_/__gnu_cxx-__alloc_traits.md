---
title: "__gnu_cxx::__alloc_traits(3)"
name: "__gnu_cxx-__alloc_traits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__alloc_traits/"
description: "__gnu_cxx::__alloc_traits< _Alloc, typename > – Uniform interface to C++98 and C++11 allocators."
---

<p>__gnu_cxx::__alloc_traits&lt; _Alloc, typename &gt; – Uniform interface to C++98 and C++11 allocators.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;alloc_traits.h&gt;</code></pre><p>Inherits std::allocator_traits&lt; _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef std::allocator_traits&lt; _Alloc &gt; _Base_type
typedef _Alloc allocator_type
typedef _Base_type::const_pointer const_pointer
typedef const value_type &amp; const_reference
using const_void_pointer
The allocator's const void pointer type. typedef _Base_type::difference_type difference_type
using is_always_equal
Whether all instances of the allocator type compare equal. typedef _Base_type::pointer pointer
using propagate_on_container_copy_assignment
How the allocator is propagated on copy assignment. using propagate_on_container_move_assignment
How the allocator is propagated on move assignment. using propagate_on_container_swap
How the allocator is propagated on swap. template&lt;typename _Tp&gt; using rebind_alloc
template&lt;typename _Tp&gt; using rebind_traits
typedef value_type &amp; reference
typedef _Base_type::size_type size_type
typedef _Base_type::value_type value_type
using void_pointer
The allocator's void pointer type.</code></pre><h3>Static Public Member Functions</h3><p>static constexpr bool _S_always_equal () static constexpr bool _S_nothrow_move () static constexpr void _S_on_swap (_Alloc &amp;__a, _Alloc &amp;__b) static constexpr bool _S_propagate_on_copy_assign () static constexpr bool _S_propagate_on_move_assign () static constexpr bool _S_propagate_on_swap () static constexpr _Alloc _S_select_on_copy (const _Alloc &amp;__a) static constexpr pointer allocate (_Alloc &amp;__a, size_type __n) Allocate memory. static constexpr pointer allocate (_Alloc &amp;__a, size_type __n, const_void_pointer __hint) Allocate memory. static constexpr pointer allocate (_Alloc &amp;__a, size_type __n) Allocate memory. static constexpr pointer allocate (_Alloc &amp;__a, size_type __n, const_void_pointer __hint) Allocate memory. template&lt;typename _Ptr, typename... _Args&gt; static constexpr std::__enable_if_t&lt; __is_custom_pointer&lt; _Ptr &gt;::value &gt; construct (_Alloc &amp;__a, _Ptr __p, _Args &amp;&amp;... __args) noexcept(noexcept(_Base_type::construct(__a, std::__to_address(__p), std::forward&lt; _Args &gt;(__args)...))) template&lt;typename _Tp, typename... _Args&gt; static constexpr auto construct (_Alloc &amp;__a, _Tp *__p, _Args &amp;&amp;... __args) noexcept(noexcept(_S_construct(__a, __p, std::forward&lt; _Args &gt;(__args)...))) -&gt; decltype(_S_construct(__a, __p, std::forward&lt; _Args &gt;(__args)...)) Construct an object of type _Tp. static constexpr void deallocate (_Alloc &amp;__a, pointer __p, size_type __n) Deallocate memory. static constexpr void deallocate (_Alloc &amp;__a, pointer __p, size_type __n) Deallocate memory. template&lt;typename _Ptr&gt; static constexpr std::__enable_if_t&lt; __is_custom_pointer&lt; _Ptr &gt;::value &gt; destroy (_Alloc &amp;__a, _Ptr __p) noexcept(noexcept(_Base_type::destroy(__a, std::__to_address(__p)))) template&lt;typename _Tp&gt; static constexpr void destroy (_Alloc &amp;__a, _Tp *__p) noexcept(noexcept(_S_destroy(__a, __p, 0))) Destroy an object of type _Tp. static constexpr size_type max_size (const _Alloc &amp;__a) noexcept The maximum supported allocation size. static constexpr _Alloc select_on_container_copy_construction (const _Alloc &amp;__rhs) Obtain an allocator to use when copying a container.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Alloc, typename = typename _Alloc::value_type&gt;</h3>
<p>struct __gnu_cxx::__alloc_traits&lt; _Alloc, typename &gt;&quot;Uniform interface to C++98 and C++11 allocators.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Alloc&gt; using <b>std::allocator_traits</b>&lt; _Alloc &gt;::const_void_pointer [inherited]</h3>
<p>The allocator's const void pointer type. Alloc::const_void_pointer if that type exists, otherwise pointer_traits&lt;pointer&gt;::rebind&lt;const void&gt; </p> <h3>template&lt;typename _Alloc&gt; using <b>std::allocator_traits</b>&lt; _Alloc &gt;::is_always_equal [inherited]</h3>
<p>Whether all instances of the allocator type compare equal. Alloc::is_always_equal if that type exists, otherwise is_empty&lt;Alloc&gt;::type</p> <h3>template&lt;typename _Alloc&gt; using <b>std::allocator_traits</b>&lt; _Alloc &gt;::propagate_on_container_copy_assignment [inherited]</h3>
<p>How the allocator is propagated on copy assignment. Alloc::propagate_on_container_copy_assignment if that type exists, otherwise false_type</p> <h3>template&lt;typename _Alloc&gt; using <b>std::allocator_traits</b>&lt; _Alloc &gt;::propagate_on_container_move_assignment [inherited]</h3>
<p>How the allocator is propagated on move assignment. Alloc::propagate_on_container_move_assignment if that type exists, otherwise false_type</p> <h3>template&lt;typename _Alloc&gt; using <b>std::allocator_traits</b>&lt; _Alloc &gt;::propagate_on_container_swap [inherited]</h3>
<p>How the allocator is propagated on swap. Alloc::propagate_on_container_swap if that type exists, otherwise false_type</p> <h3>template&lt;typename _Alloc&gt; using <b>std::allocator_traits</b>&lt; _Alloc &gt;::void_pointer [inherited]</h3>
<p>The allocator's void pointer type. Alloc::void_pointer if that type exists, otherwise pointer_traits&lt;pointer&gt;::rebind&lt;void&gt; </p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Alloc, typename = typename _Alloc::value_type&gt; constexpr pointer <b>std::allocator_traits</b>&lt; _Alloc &gt;::allocate (_Alloc &amp; __a, size_type __n) [inline], [static], [nodiscard], [constexpr]</h3>
<p>Allocate memory.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator.
<br/>
<i>__n</i> The number of objects to allocate space for.</p>
<p>Calls a.allocate(n)</p> <h3>template&lt;typename _Alloc, typename = typename _Alloc::value_type&gt; constexpr pointer <b>std::allocator_traits</b>&lt; _Alloc &gt;::allocate (_Alloc &amp; __a, size_type __n, <b>const_void_pointer</b> __hint) [inline], [static], [nodiscard], [constexpr]</h3>
<p>Allocate memory.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator.
<br/>
<i>__n</i> The number of objects to allocate space for.
<br/>
<i>__hint</i> Aid to locality.</p>
<p><b>Returns</b></p>
<p>Memory of suitable size and alignment for <i>n</i> objects of type value_type</p>
<p>Returns a.allocate(n, hint) if that expression is well-formed, otherwise returns a.allocate(n)</p> <h3>template&lt;typename _Alloc&gt; constexpr pointer <b>std::allocator_traits</b>&lt; _Alloc &gt;<b>::allocate</b> (_Alloc &amp; __a, <b>size_type</b> __n) [inline], [static], [nodiscard], [constexpr], [inherited]</h3>
<p>Allocate memory.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator.
<br/>
<i>__n</i> The number of objects to allocate space for.</p>
<p>Calls a.allocate(n)</p> <h3>template&lt;typename _Alloc&gt; constexpr pointer <b>std::allocator_traits</b>&lt; _Alloc &gt;<b>::allocate</b> (_Alloc &amp; __a, <b>size_type</b> __n, <b>const_void_pointer</b> __hint) [inline], [static], [nodiscard], [constexpr], [inherited]</h3>
<p>Allocate memory.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator.
<br/>
<i>__n</i> The number of objects to allocate space for.
<br/>
<i>__hint</i> Aid to locality.</p>
<p><b>Returns</b></p>
<p>Memory of suitable size and alignment for <i>n</i> objects of type value_type</p>
<p>Returns a.allocate(n, hint) if that expression is well-formed, otherwise returns a.allocate(n)</p> <h3>template&lt;typename _Alloc, typename = typename _Alloc::value_type&gt; template&lt;typename _Tp, typename... _Args&gt; constexpr auto <b>std::allocator_traits</b>&lt; _Alloc &gt;::construct (_Alloc &amp; __a, _Tp * __p, _Args &amp;&amp;... __args)-&gt;decltype(_S_construct(__a, __p, <b>std::forward</b>&lt; _Args &gt;(__args)...)) [inline], [static], [constexpr], [noexcept]</h3>
<p>Construct an object of type _Tp.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator.
<br/>
<i>__p</i> Pointer to memory of suitable size and alignment for Tp
<br/>
<i>__args</i> Constructor arguments.</p>
<p>Calls __a.construct(__p, std::forward&lt;Args&gt;(__args)...) if that expression is well-formed, otherwise uses placement-new to construct an object of type <i>_Tp</i> at location <i>__p</i> from the arguments <i>__args</i>...</p> <h3>template&lt;typename _Alloc, typename = typename _Alloc::value_type&gt; constexpr void <b>std::allocator_traits</b>&lt; _Alloc &gt;::deallocate (_Alloc &amp; __a, pointer __p, size_type __n) [inline], [static], [constexpr]</h3>
<p>Deallocate memory.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator.
<br/>
<i>__p</i> Pointer to the memory to deallocate.
<br/>
<i>__n</i> The number of objects space was allocated for.</p>
<p>Calls a.deallocate(p, n) </p> <h3>template&lt;typename _Alloc&gt; constexpr void <b>std::allocator_traits</b>&lt; _Alloc &gt;<b>::deallocate</b> (_Alloc &amp; __a, <b>pointer</b> __p, <b>size_type</b> __n) [inline], [static], [constexpr], [inherited]</h3>
<p>Deallocate memory.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator.
<br/>
<i>__p</i> Pointer to the memory to deallocate.
<br/>
<i>__n</i> The number of objects space was allocated for.</p>
<p>Calls a.deallocate(p, n) </p> <h3>template&lt;typename _Alloc, typename = typename _Alloc::value_type&gt; template&lt;typename _Tp&gt; constexpr void <b>std::allocator_traits</b>&lt; _Alloc &gt;::destroy (_Alloc &amp; __a, _Tp * __p) [inline], [static], [constexpr], [noexcept]</h3>
<p>Destroy an object of type <i>_Tp</i>.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator.
<br/>
<i>__p</i> Pointer to the object to destroy</p>
<p>Calls __a.destroy(__p) if that expression is well-formed, otherwise calls __p-&gt;~_Tp()</p> <h3>template&lt;typename _Alloc, typename = typename _Alloc::value_type&gt; constexpr size_type <b>std::allocator_traits</b>&lt; _Alloc &gt;::max_size (const _Alloc &amp; __a) [inline], [static], [constexpr], [noexcept]</h3>
<p>The maximum supported allocation size.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator.</p>
<p><b>Returns</b></p>
<p>__a.max_size() or numeric_limits&lt;size_type&gt;::max()</p>
<p>Returns __a.max_size() if that expression is well-formed, otherwise returns numeric_limits&lt;size_type&gt;::max()</p> <h3>template&lt;typename _Alloc&gt; constexpr _Alloc <b>std::allocator_traits</b>&lt; _Alloc &gt;::select_on_container_copy_construction (const _Alloc &amp; __rhs) [inline], [static], [constexpr], [inherited]</h3>
<p>Obtain an allocator to use when copying a container.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> An allocator.</p>
<p><b>Returns</b></p>
<p>__rhs.select_on_container_copy_construction() or <i>__rhs</i></p>
<p>Returns __rhs.select_on_container_copy_construction() if that expression is well-formed, otherwise returns <i>__rhs</i></p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
