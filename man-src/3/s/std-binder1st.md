---
title: "std::binder1st(3)"
name: "std-binder1st"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-binder1st/"
description: "std::binder1st< _Operation > – One of the binder functors."
---

<p>std::binder1st&lt; _Operation &gt; – One of the <b>binder functors</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;binders.h&gt;</code></pre><p>Inherits std::unary_function&lt; _Operation::second_argument_type, _Operation::result_type &gt;.</p><h3>Public Types</h3><pre><code>typedef _Operation::second_argument_type argument_type
argument_type is the type of the argument typedef _Operation::result_type result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><p>binder1st (const _Operation &amp;__x, const typename _Operation::first_argument_type &amp;__y) _Operation::result_type operator() (const typename _Operation::second_argument_type &amp;__x) const _Operation::result_type operator() (typename _Operation::second_argument_type &amp;__x) const</p><h3>Protected Attributes</h3><p>_Operation op _Operation::first_argument_type value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Operation&gt;</h3>
<p>class std::binder1st&lt; _Operation &gt;&quot;One of the <b>binder functors</b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Operation::second_argument_type <b>std::unary_function</b>&lt; _Operation::second_argument_type, _Operation::result_type &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef _Operation::result_type <b>std::unary_function</b>&lt; _Operation::second_argument_type, _Operation::result_type &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
