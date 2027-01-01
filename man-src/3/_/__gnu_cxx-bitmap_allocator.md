---
title: "__gnu_cxx::bitmap_allocator(3)"
name: "__gnu_cxx-bitmap_allocator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-bitmap_allocator/"
description: "__gnu_cxx::bitmap_allocator< _Tp > – Bitmap Allocator, primary template."
---

<p>__gnu_cxx::bitmap_allocator&lt; _Tp &gt; – Bitmap Allocator, primary template.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bitmap_allocator.h&gt;</code></pre><p>Inherits __gnu_cxx::free_list.</p><h3>Public Types</h3><pre><code>typedef free_list::__mutex_type __mutex_type
typedef const _Tp * const_pointer
typedef const _Tp &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef _Tp * pointer
typedef std::true_type propagate_on_container_move_assignment
typedef _Tp &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>bitmap_allocator (const bitmap_allocator &amp;) noexcept template&lt;typename _Tp1&gt; bitmap_allocator (const bitmap_allocator&lt; _Tp1 &gt; &amp;) noexcept pointer _M_allocate_single_object () Allocates memory for a single object of size sizeof(_Tp). void _M_deallocate_single_object (pointer __p) throw () Deallocates memory that belongs to a single object of size sizeof(_Tp). const_pointer address (const_reference __r) const noexcept pointer address (reference __r) const noexcept pointer allocate (size_type __n) pointer allocate (size_type __n, typename bitmap_allocator&lt; void &gt;::const_pointer) template&lt;typename _Up, typename... _Args&gt; void construct (_Up *__p, _Args &amp;&amp;... __args) void deallocate (pointer __p, size_type __n) throw () template&lt;typename _Up&gt; void destroy (_Up *__p) size_type max_size () const noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::bitmap_allocator&lt; _Tp &gt;&quot;Bitmap Allocator, primary template.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp&gt; pointer <b>__gnu_cxx::bitmap_allocator</b>&lt; _Tp &gt;::_M_allocate_single_object () [inline]</h3>
<p>Allocates memory for a single object of size sizeof(_Tp).</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_alloc.</i> If memory cannot be allocated.</p>
<p>Complexity: Worst case complexity is O(N), but that is hardly ever hit. If and when this particular case is encountered, the next few cases are guaranteed to have a worst case complexity of O(1)! That's why this function performs very well on average. You can consider this function to have a complexity referred to commonly as: Amortized Constant time.</p> <h3>template&lt;typename _Tp&gt; void <b>__gnu_cxx::bitmap_allocator</b>&lt; _Tp &gt;::_M_deallocate_single_object (pointer __p) [inline]</h3>
<p>Deallocates memory that belongs to a single object of size sizeof(_Tp). Complexity: O(lg(N)), but the worst case is not hit often! This is because containers usually deallocate memory close to each other and this case is handled in O(1) time by the deallocate function.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
