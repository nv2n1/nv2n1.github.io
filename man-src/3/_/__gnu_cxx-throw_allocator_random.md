---
title: "__gnu_cxx::throw_allocator_random(3)"
name: "__gnu_cxx-throw_allocator_random"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-throw_allocator_random/"
description: "__gnu_cxx::throw_allocator_random< _Tp > – Allocator throwing via random condition."
---

<p>__gnu_cxx::throw_allocator_random&lt; _Tp &gt; – Allocator throwing via random condition.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;throw_allocator.h&gt;</code></pre><p>Inherits __gnu_cxx::throw_allocator_base&lt; _Tp, random_condition &gt;.</p><h3>Public Types</h3><pre><code>typedef const value_type * const_pointer
typedef const value_type &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef value_type * pointer
typedef std::true_type propagate_on_container_move_assignment
typedef value_type &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><pre><code>throw_allocator_random (const throw_allocator_random &amp;) noexcept
template&lt;typename _Tp1&gt; throw_allocator_random (const throw_allocator_random&lt; _Tp1 &gt; &amp;) noexcept
pointer address (reference __x) const noexcept
pointer allocate (size_type __n, const void *hint=0)
void check (size_type __n)
void check_allocated (pointer __p, size_type __n)
map_alloc_type::iterator check_allocated (void *p, size_t size)
void check_constructed (size_t label)
map_construct_type::iterator check_constructed (void *p)
void construct (_Up *__p, _Args &amp;&amp;... __args)
void deallocate (pointer __p, size_type __n)
void destroy (_Up *__p)
void erase (void *p, size_t size)
void erase_construct (void *p)
void insert (void *p, size_t size)
void insert_construct (void *p)
size_type max_size () const noexcept
throw_allocator_random &amp; operator= (const throw_allocator_random &amp;)=default
void seed (unsigned long __s)</code></pre><h3>Static Public Member Functions</h3><pre><code>static void check ()
static size_t get_label ()
static void set_label (size_t l)
static void set_probability (double __p)
static void throw_conditionally ()</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct __gnu_cxx::throw_allocator_random&lt; _Tp &gt;&quot;Allocator throwing via random condition.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
