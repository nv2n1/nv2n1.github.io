---
title: "std::binary_negate(3)"
name: "std-binary_negate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-binary_negate/"
description: "std::binary_negate< _Predicate > – One of the negation functors."
---

<p>std::binary_negate&lt; _Predicate &gt; – One of the <b>negation functors</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherits std::binary_function&lt; _Predicate::first_argument_type, _Predicate::second_argument_type, bool &gt;.</p><h3>Public Types</h3><pre><code>typedef _Predicate::first_argument_type first_argument_type
first_argument_type is the type of the first argument typedef bool result_type
result_type is the return type typedef _Predicate::second_argument_type second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><p>constexpr binary_negate (const _Predicate &amp;__x) constexpr bool operator() (const typename _Predicate::first_argument_type &amp;__x, const typename _Predicate::second_argument_type &amp;__y) const</p><h3>Protected Attributes</h3><p>_Predicate _M_pred</p><h2>Detailed Description</h2> <h3>template&lt;typename _Predicate&gt;</h3>
<p>class std::binary_negate&lt; _Predicate &gt;&quot;One of the <b>negation functors</b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Predicate::first_argument_type <b>std::binary_function</b>&lt; _Predicate::first_argument_type, _Predicate::second_argument_type, bool &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>typedef bool <b>std::binary_function</b>&lt; _Predicate::first_argument_type, _Predicate::second_argument_type, bool &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>typedef _Predicate::second_argument_type <b>std::binary_function</b>&lt; _Predicate::first_argument_type, _Predicate::second_argument_type, bool &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
