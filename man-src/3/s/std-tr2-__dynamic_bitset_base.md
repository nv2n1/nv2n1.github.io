---
title: "std::tr2::__dynamic_bitset_base(3)"
name: "std-tr2-__dynamic_bitset_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-tr2-__dynamic_bitset_base/"
description: "std::tr2::__dynamic_bitset_base< _WordT, _Alloc >"
---

<p>std::tr2::__dynamic_bitset_base&lt; _WordT, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dynamic_bitset&gt;</code></pre><p>Inherited by std::tr2::dynamic_bitset&lt; _WordT, _Alloc &gt; [private].</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef _WordT block_type
typedef size_t size_type</code></pre><h3>Public Member Functions</h3><p>__dynamic_bitset_base (__dynamic_bitset_base &amp;&amp;__b)=default __dynamic_bitset_base (const __dynamic_bitset_base &amp;)=default __dynamic_bitset_base (const allocator_type &amp;__alloc) __dynamic_bitset_base (size_type __nbits, unsigned long long __val=0ULL, const allocator_type &amp;__alloc=allocator_type()) size_t _M_are_all_aux () const noexcept void _M_clear () noexcept void _M_do_and (const __dynamic_bitset_base &amp;__x) noexcept void _M_do_append_block (block_type __block, size_type __pos) size_t _M_do_count () const noexcept void _M_do_dif (const __dynamic_bitset_base &amp;__x) noexcept size_type _M_do_find_first (size_t __not_found) const size_type _M_do_find_next (size_t __prev, size_t __not_found) const void _M_do_flip () noexcept void _M_do_left_shift (size_t __shift) void _M_do_or (const __dynamic_bitset_base &amp;__x) noexcept void _M_do_reset () noexcept void _M_do_right_shift (size_t __shift) void _M_do_set () noexcept unsigned long long _M_do_to_ullong () const unsigned long _M_do_to_ulong () const void _M_do_xor (const __dynamic_bitset_base &amp;__x) noexcept allocator_type _M_get_allocator () const noexcept block_type _M_getword (size_type __pos) const noexcept block_type &amp; _M_getword (size_type __pos) noexcept block_type _M_hiword () const noexcept block_type &amp; _M_hiword () noexcept bool _M_is_any () const noexcept bool _M_is_equal (const __dynamic_bitset_base &amp;__x) const noexcept bool _M_is_less (const __dynamic_bitset_base &amp;__x) const noexcept bool _M_is_proper_subset_of (const __dynamic_bitset_base &amp;__b) const noexcept bool _M_is_subset_of (const __dynamic_bitset_base &amp;__b) noexcept void _M_resize (size_t __nbits, bool __value) size_type _M_size () const noexcept void _M_swap (__dynamic_bitset_base &amp;__b) noexcept __dynamic_bitset_base &amp; operator= (__dynamic_bitset_base &amp;&amp;)=default __dynamic_bitset_base &amp; operator= (const __dynamic_bitset_base &amp;)=default</p><h3>Static Public Member Functions</h3><p>static block_type _S_maskbit (size_type __pos) noexcept static size_type _S_whichbit (size_type __pos) noexcept static size_type _S_whichbyte (size_type __pos) noexcept static size_type _S_whichword (size_type __pos) noexcept</p><h3>Public Attributes</h3><p>std::vector&lt; block_type, allocator_type &gt; _M_w 0 is the least significant word.</p><h3>Static Public Attributes</h3><p>static const size_type _S_bits_per_block static const size_type npos</p><h2>Detailed Description</h2> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt;</h3>
<p>struct std::tr2::__dynamic_bitset_base&lt; _WordT, _Alloc &gt;&quot;Base class, general case.</p>

<p>See documentation for dynamic_bitset.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>std::vector</b>&lt;block_type, allocator_type&gt; <b>std::tr2::__dynamic_bitset_base</b>&lt; _WordT, _Alloc &gt;::_M_w</h3>
<p>0 is the least significant word.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
