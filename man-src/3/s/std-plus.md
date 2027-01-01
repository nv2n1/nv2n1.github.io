---
title: "std::plus(3)"
name: "std-plus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-plus/"
description: "std::plus< _Tp > – One of the math functors."
---

<p>std::plus&lt; _Tp &gt; – One of the <b>math functors</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherits std::binary_function&lt; _Tp, _Tp, _Tp &gt;.</p><p>Inherited by __gnu_parallel::_Plus&lt; _Tp, _Tp, _Tp &gt;.</p><h3>Public Types</h3><pre><code>typedef _Tp first_argument_type
first_argument_type is the type of the first argument typedef _Tp result_type
result_type is the return type typedef _Tp second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><p>constexpr _Tp operator() (const _Tp &amp;__x, const _Tp &amp;__y) const Returns the sum.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::plus&lt; _Tp &gt;&quot;One of the <b>math functors</b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Tp <b>std::binary_function</b>&lt; _Tp, _Tp, _Tp &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>typedef _Tp <b>std::binary_function</b>&lt; _Tp, _Tp, _Tp &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>typedef _Tp <b>std::binary_function</b>&lt; _Tp, _Tp, _Tp &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp&gt; _Tp <b>std::plus</b>&lt; _Tp &gt;::operator() (const _Tp &amp; __x, const _Tp &amp; __y) const [inline], [constexpr]</h3>
<p>Returns the sum.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
