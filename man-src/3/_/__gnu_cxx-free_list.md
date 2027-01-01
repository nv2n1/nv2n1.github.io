---
title: "__gnu_cxx::free_list(3)"
name: "__gnu_cxx-free_list"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-free_list/"
description: "__gnu_cxx::free_list – The free list class for managing chunks of memory to be given to and returned by the bitmap_allocator."
---

<p>__gnu_cxx::free_list – The free list class for managing chunks of memory to be given to and returned by the bitmap_allocator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bitmap_allocator.h&gt;</code></pre><p>Inherited by __gnu_cxx::bitmap_allocator&lt; _Tp1 &gt; [private], __gnu_cxx::bitmap_allocator&lt; void &gt;, and __gnu_cxx::bitmap_allocator&lt; _Tp &gt; [private].</p><h3>Public Types</h3><pre><code>typedef __mutex __mutex_type
typedef vector_type::iterator iterator
typedef std::size_t * value_type
typedef __detail::__mini_vector&lt; value_type &gt; vector_type</code></pre><h3>Public Member Functions</h3><p>void _M_clear () This function just clears the internal Free List, and gives back all the memory to the OS. std::size_t * _M_get (std::size_t __sz) This function gets a block of memory of the specified size from the free list. void _M_insert (std::size_t *__addr) throw () This function returns the block of memory to the internal free list.</p><h2>Detailed Description</h2>
<p>The free list class for managing chunks of memory to be given to and returned by the bitmap_allocator.</p> <h2>Member Function Documentation</h2> <h3>void __gnu_cxx::free_list::_M_clear ()</h3>
<p>This function just clears the internal Free List, and gives back all the memory to the OS.</p> <h3>std::size_t * __gnu_cxx::free_list::_M_get (std::size_t __sz)</h3>
<p>This function gets a block of memory of the specified size from the free list.</p>
<p><b>Parameters</b></p>
<p><i>__sz</i> The size in bytes of the memory required.</p>
<p><b>Returns</b></p>
<p>A pointer to the new memory block of size at least equal to that requested.</p> <h3>void __gnu_cxx::free_list::_M_insert (std::size_t * __addr) [inline]</h3>
<p>This function returns the block of memory to the internal free list.</p>
<p><b>Parameters</b></p>
<p><i>__addr</i> The pointer to the memory block that was given by a call to the _M_get function.</p>
<p>Referenced by <b>__gnu_cxx::bitmap_allocator&lt; _Tp1 &gt;::_M_deallocate_single_object()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
