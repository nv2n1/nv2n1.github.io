---
title: "__gnu_parallel::_EqualFromLess(3)"
name: "__gnu_parallel-_equalfromless"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_equalfromless/"
description: "__gnu_parallel::_EqualFromLess< _T1, _T2, _Compare > – Constructs predicate for equality from strict weak ordering predicate."
---

<p>__gnu_parallel::_EqualFromLess&lt; _T1, _T2, _Compare &gt; – Constructs predicate for equality from strict weak ordering predicate.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;base.h&gt;</code></pre><p>Inherits std::binary_function&lt; _T1, _T2, bool &gt;.</p><h3>Public Types</h3><pre><code>typedef _T1 first_argument_type
first_argument_type is the type of the first argument typedef bool result_type
result_type is the return type typedef _T2 second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><pre><code>_EqualFromLess (_Compare &amp;__comp)
bool operator() (const _T1 &amp;__a, const _T2 &amp;__b)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _T1, typename _T2, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_EqualFromLess&lt; _T1, _T2, _Compare &gt;&quot;Constructs predicate for equality from strict weak ordering predicate.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _T1 <b>std::binary_function</b>&lt; _T1, _T2, bool &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>typedef bool <b>std::binary_function</b>&lt; _T1, _T2, bool &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>typedef _T2 <b>std::binary_function</b>&lt; _T1, _T2, bool &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
