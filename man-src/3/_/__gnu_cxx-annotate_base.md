---
title: "__gnu_cxx::annotate_base(3)"
name: "__gnu_cxx-annotate_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-annotate_base/"
description: "__gnu_cxx::annotate_base – Base class for checking address and label information about allocations. Create a std::map between the allocated address (void*) and a datum for annotations, which are a pair of numbers..."
---

<p>__gnu_cxx::annotate_base – Base class for checking address and label information about allocations. Create a std::map between the allocated address (void*) and a datum for annotations, which are a pair of numbers corresponding to label and allocated size.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;throw_allocator.h&gt;</code></pre><p>Inherited by __gnu_cxx::throw_allocator_base&lt; _Tp, limit_condition &gt;, __gnu_cxx::throw_allocator_base&lt; _Tp, random_condition &gt;, and __gnu_cxx::throw_allocator_base&lt; _Tp, _Cond &gt;.</p><h3>Public Member Functions</h3><pre><code>void check (size_t label)
map_alloc_type::iterator check_allocated (void *p, size_t size)
void check_constructed (size_t label)
map_construct_type::iterator check_constructed (void *p)
void erase (void *p, size_t size)
void erase_construct (void *p)
void insert (void *p, size_t size)
void insert_construct (void *p)</code></pre><h3>Static Public Member Functions</h3><pre><code>static void check ()
static size_t get_label ()
static void set_label (size_t l)</code></pre><h3>Friends</h3><pre><code>std::ostream &amp; operator&lt;&lt; (std::ostream &amp;os, const annotate_base &amp;__b)</code></pre><h2>Detailed Description</h2>
<p>Base class for checking address and label information about allocations. Create a std::map between the allocated address (void*) and a datum for annotations, which are a pair of numbers corresponding to label and allocated size.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
