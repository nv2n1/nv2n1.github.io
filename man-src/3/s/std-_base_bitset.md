---
title: "std::_Base_bitset(3)"
name: "std-_base_bitset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_base_bitset/"
description: "std::_Base_bitset< _Nw >"
---

<p>std::_Base_bitset&lt; _Nw &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bitset&gt;</code></pre><h3>Public Types</h3><pre><code>typedef unsigned long _WordT</code></pre><h3>Public Member Functions</h3><p>constexpr _Base_bitset (unsigned long long __val) noexcept template&lt;size_t _Nb&gt; bool _M_are_all () const noexcept void _M_do_and (const _Base_bitset&lt; _Nw &gt; &amp;__x) noexcept size_t _M_do_count () const noexcept size_t _M_do_find_first (size_t) const noexcept size_t _M_do_find_next (size_t, size_t) const noexcept void _M_do_flip () noexcept void _M_do_left_shift (size_t __shift) noexcept void _M_do_or (const _Base_bitset&lt; _Nw &gt; &amp;__x) noexcept void _M_do_reset () noexcept void _M_do_right_shift (size_t __shift) noexcept void _M_do_set () noexcept unsigned long long _M_do_to_ullong () const unsigned long _M_do_to_ulong () const void _M_do_xor (const _Base_bitset&lt; _Nw &gt; &amp;__x) noexcept const _WordT * _M_getdata () const noexcept constexpr _WordT _M_getword (size_t __pos) const noexcept _WordT &amp; _M_getword (size_t __pos) noexcept constexpr _WordT _M_hiword () const noexcept _WordT &amp; _M_hiword () noexcept bool _M_is_any () const noexcept bool _M_is_equal (const _Base_bitset&lt; _Nw &gt; &amp;__x) const noexcept</p><h3>Static Public Member Functions</h3><p>static constexpr _WordT _S_maskbit (size_t __pos) noexcept static constexpr size_t _S_whichbit (size_t __pos) noexcept static constexpr size_t _S_whichbyte (size_t __pos) noexcept static constexpr size_t _S_whichword (size_t __pos) noexcept</p><h3>Public Attributes</h3><p>_WordT _M_w [_Nw] 0 is the least significant word.</p><h2>Detailed Description</h2> <h3>template&lt;size_t _Nw&gt;</h3>
<p>struct std::_Base_bitset&lt; _Nw &gt;&quot;Base class, general case. It is a class invariant that _Nw will be nonnegative.</p>

<p>See documentation for bitset.</p> <h2>Member Data Documentation</h2> <h3>template&lt;size_t _Nw&gt; _WordT <b>std::_Base_bitset</b>&lt; _Nw &gt;::_M_w[_Nw]</h3>
<p>0 is the least significant word.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
