---
title: "std::unary_negate(3)"
name: "std-unary_negate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-unary_negate/"
description: "std::unary_negate< _Predicate > – One of the negation functors."
---

<p>std::unary_negate&lt; _Predicate &gt; – One of the <b>negation functors</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherits std::unary_function&lt; _Predicate::argument_type, bool &gt;.</p><h3>Public Types</h3><pre><code>typedef _Predicate::argument_type argument_type
argument_type is the type of the argument typedef bool result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><p>constexpr unary_negate (const _Predicate &amp;__x) constexpr bool operator() (const typename _Predicate::argument_type &amp;__x) const</p><h3>Protected Attributes</h3><p>_Predicate _M_pred</p><h2>Detailed Description</h2> <h3>template&lt;typename _Predicate&gt;</h3>
<p>class std::unary_negate&lt; _Predicate &gt;&quot;One of the <b>negation functors</b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Predicate::argument_type <b>std::unary_function</b>&lt; _Predicate::argument_type, bool &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef bool <b>std::unary_function</b>&lt; _Predicate::argument_type, bool &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
