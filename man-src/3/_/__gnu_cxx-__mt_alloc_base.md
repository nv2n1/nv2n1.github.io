---
title: "__gnu_cxx::__mt_alloc_base(3)"
name: "__gnu_cxx-__mt_alloc_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__mt_alloc_base/"
description: "__gnu_cxx::__mt_alloc_base< _Tp > – Base class for _Tp dependent member functions."
---

<p>__gnu_cxx::__mt_alloc_base&lt; _Tp &gt; – Base class for _Tp dependent member functions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mt_allocator.h&gt;</code></pre><p>Inherited by __gnu_cxx::__mt_alloc&lt; _Tp1, pol_type &gt;, and __gnu_cxx::__mt_alloc&lt; _Tp, _Poolp &gt;.</p><h3>Public Types</h3><pre><code>typedef const _Tp * const_pointer
typedef const _Tp &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef _Tp * pointer
typedef std::true_type propagate_on_container_move_assignment
typedef _Tp &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>const_pointer address (const_reference __x) const noexcept pointer address (reference __x) const noexcept template&lt;typename _Up, typename... _Args&gt; void construct (_Up *__p, _Args &amp;&amp;... __args) template&lt;typename _Up&gt; void destroy (_Up *__p) size_type max_size () const noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::__mt_alloc_base&lt; _Tp &gt;&quot;Base class for _Tp dependent member functions.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
