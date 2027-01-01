---
title: "__gnu_cxx::__mt_alloc(3)"
name: "__gnu_cxx-__mt_alloc"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__mt_alloc/"
description: "__gnu_cxx::__mt_alloc – This is a fixed size (power of 2) allocator which – when compiled with thread support - will maintain one freelist per size per thread plus a global one. Steps are taken to limit the per..."
---

<p>__gnu_cxx::__mt_alloc&lt; _Tp, _Poolp &gt; – This is a fixed size (power of 2) allocator which - when compiled with thread support - will maintain one freelist per size per thread plus a <i>global</i> one. Steps are taken to limit the per thread freelist sizes (by returning excess back to the <i>global</i> list).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mt_allocator.h&gt;</code></pre><p>Inherits __gnu_cxx::__mt_alloc_base&lt; _Tp &gt;.</p><h3>Public Types</h3><pre><code>typedef _Poolp __policy_type
typedef _Poolp::pool_type __pool_type
typedef const _Tp * const_pointer
typedef const _Tp &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef _Tp * pointer
typedef std::true_type propagate_on_container_move_assignment
typedef _Tp &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>__mt_alloc (const __mt_alloc &amp;) noexcept template&lt;typename _Tp1, typename _Poolp1&gt; __mt_alloc (const __mt_alloc&lt; _Tp1, _Poolp1 &gt; &amp;) noexcept const __pool_base::_Tune _M_get_options () void _M_set_options (__pool_base::_Tune __t) const_pointer address (const_reference __x) const noexcept pointer address (reference __x) const noexcept pointer allocate (size_type __n, const void *=0) template&lt;typename _Up, typename... _Args&gt; void construct (_Up *__p, _Args &amp;&amp;... __args) void deallocate (pointer __p, size_type __n) template&lt;typename _Up&gt; void destroy (_Up *__p) size_type max_size () const noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Poolp = __common_pool_policy&lt;__pool, true &gt;&gt;</h3>
<p>class __gnu_cxx::__mt_alloc&lt; _Tp, _Poolp &gt;&quot;This is a fixed size (power of 2) allocator which - when compiled with thread support - will maintain one freelist per size per thread plus a <i>global</i> one. Steps are taken to limit the per thread freelist sizes (by returning excess back to the <i>global</i> list).</p>
<p>Further details: https://gcc.gnu.org/onlinedocs/libstdc++/manual/mt_allocator.html</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
