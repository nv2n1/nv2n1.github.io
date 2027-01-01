---
title: "__gnu_parallel::__unary_negate(3)"
name: "__gnu_parallel-__unary_negate"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__unary_negate/"
description: "__gnu_parallel::__unary_negate< _Predicate, argument_type > – Similar to std::unary_negate, but giving the argument types explicitly."
---

<p>__gnu_parallel::__unary_negate&lt; _Predicate, argument_type &gt; – Similar to std::unary_negate, but giving the argument types explicitly.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;base.h&gt;</code></pre><p>Inherits std::unary_function&lt; argument_type, bool &gt;.</p><h3>Public Types</h3><pre><code>typedef argument_type argument_type
argument_type is the type of the argument typedef bool result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><pre><code>__unary_negate (const _Predicate &amp;__x)
bool operator() (const argument_type &amp;__x)</code></pre><h3>Protected Attributes</h3><p>_Predicate _M_pred</p><h2>Detailed Description</h2> <h3>template&lt;typename _Predicate, typename <b>argument_type</b>&gt;</h3>
<p>class __gnu_parallel::__unary_negate&lt; _Predicate, argument_type &gt;&quot;Similar to std::unary_negate, but giving the argument types explicitly.</p> <h2>Member Typedef Documentation</h2> <h3>typedef <b>argument_type</b> <b>std::unary_function</b>&lt; <b>argument_type</b>, bool &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef bool <b>std::unary_function</b>&lt; <b>argument_type</b>, bool &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
