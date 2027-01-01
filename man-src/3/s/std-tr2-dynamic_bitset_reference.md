---
title: "std::tr2::dynamic_bitset_reference(3)"
name: "std-tr2-dynamic_bitset_reference"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-tr2-dynamic_bitset_reference/"
description: "std::tr2::dynamic_bitset< _WordT, _Alloc >::reference"
---

<p>std::tr2::dynamic_bitset&lt; _WordT, _Alloc &gt;::reference</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dynamic_bitset&gt;</code></pre><h3>Public Member Functions</h3><p>reference (dynamic_bitset &amp;__b, size_type __pos) noexcept reference &amp; flip () noexcept operator bool () const noexcept reference &amp; operator= (bool __x) noexcept reference &amp; operator= (const reference &amp;__j) noexcept bool operator~ () const noexcept</p><h3>Friends</h3><p>class dynamic_bitset</p><h2>Detailed Description</h2> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt;</h3>
<p>class std::tr2::dynamic_bitset&lt; _WordT, _Alloc &gt;::reference&quot;This encapsulates the concept of a single bit. An instance of this class is a proxy for an actual bit; this way the individual bit operations are done as faster word-size bitwise instructions.</p>

<p>Most users will never need to use this class directly; conversions to and from bool are automatic and should be transparent. Overloaded operators help to preserve the illusion.</p>

<p>(On a typical system, this &quot;bit %reference&quot; is 64 times the size of an actual bit. Ha.)</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
