---
title: "std::complex(3)"
name: "std-complex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-complex/"
description: "std::complex< _Tp >"
---

<p>std::complex&lt; _Tp &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Tp value_type
Value typedef.</code></pre><h3>Public Member Functions</h3><pre><code>constexpr complex (const _Tp &amp;__r=_Tp(), const _Tp &amp;__i=_Tp())
Default constructor. First parameter is x, second parameter is y. Unspecified parameters default to 0. constexpr complex (const complex &amp;)=default
template&lt;typename _Up&gt; constexpr complex (const complex&lt; _Up &gt; &amp;__z)
Converting constructor. constexpr complex __rep () const
_GLIBCXX_ABI_TAG_CXX11 constexpr _Tp imag () const
constexpr void imag (_Tp __val)
constexpr complex&lt; _Tp &gt; &amp; operator*= (const _Tp &amp;)
Multiply this complex number by a scalar. template&lt;typename _Up&gt; constexpr complex&lt; _Tp &gt; &amp; operator*= (const complex&lt; _Up &gt; &amp;)
Multiply this complex number by another. constexpr complex&lt; _Tp &gt; &amp; operator+= (const _Tp &amp;__t)
Add a scalar to this complex number. template&lt;typename _Up&gt; constexpr complex&lt; _Tp &gt; &amp; operator+= (const complex&lt; _Up &gt; &amp;)
Add another complex number to this one. constexpr complex&lt; _Tp &gt; &amp; operator-= (const _Tp &amp;__t)
Subtract a scalar from this complex number. template&lt;typename _Up&gt; constexpr complex&lt; _Tp &gt; &amp; operator-= (const complex&lt; _Up &gt; &amp;)
Subtract another complex number from this one. constexpr complex&lt; _Tp &gt; &amp; operator/= (const _Tp &amp;)
Divide this complex number by a scalar. template&lt;typename _Up&gt; constexpr complex&lt; _Tp &gt; &amp; operator/= (const complex&lt; _Up &gt; &amp;)
Divide this complex number by another. constexpr complex&lt; _Tp &gt; &amp; operator= (const _Tp &amp;)
Assign a scalar to this complex number. constexpr complex &amp; operator= (const complex &amp;)=default
template&lt;typename _Up&gt; constexpr complex&lt; _Tp &gt; &amp; operator= (const complex&lt; _Up &gt; &amp;)
Assign another complex number to this one. _GLIBCXX_ABI_TAG_CXX11 constexpr _Tp real () const
constexpr void real (_Tp __val)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class std::complex&lt; _Tp &gt;&quot;Template to represent complex numbers.</p>

<p>Specializations for float, double, and long double are part of the library. Results with any other type are not guaranteed.</p>

<p><b>Parameters</b></p>
<p><i>Tp</i> Type of real and imaginary values.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Tp&gt; typedef _Tp <b>std::complex</b>&lt; _Tp &gt;::value_type</h3>
<p>Value typedef.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp&gt; <b>std::complex</b>&lt; _Tp &gt;::complex (const _Tp &amp; __r = _Tp(), const _Tp &amp; __i = _Tp()) [inline], [constexpr]</h3>
<p>Default constructor. First parameter is x, second parameter is y. Unspecified parameters default to 0.</p>
<p>Referenced by <b>operator*=()</b>, <b>operator+=()</b>, <b>operator-=()</b>, <b>operator/=()</b>, and <b>operator=()</b>.</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Up&gt; <b>std::complex</b>&lt; _Tp &gt;::complex (const complex&lt; _Up &gt; &amp; __z) [inline], [constexpr]</h3>
<p>Converting constructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp&gt; <b>complex</b>&lt; _Tp &gt; &amp; <b>std::complex</b>&lt; _Tp &gt;::operator+= (const _Tp &amp; __t) [inline], [constexpr]</h3>
<p>Add a scalar to this complex number.</p> <h3>template&lt;typename _Tp&gt; <b>complex</b>&lt; _Tp &gt; &amp; <b>std::complex</b>&lt; _Tp &gt;::operator-= (const _Tp &amp; __t) [inline], [constexpr]</h3>
<p>Subtract a scalar from this complex number.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
