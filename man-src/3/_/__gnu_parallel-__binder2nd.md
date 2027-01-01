---
title: "__gnu_parallel::__binder2nd(3)"
name: "__gnu_parallel-__binder2nd"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__binder2nd/"
description: "__gnu_parallel::__binder2nd< _Operation, _FirstArgumentType, _SecondArgumentType, _ResultType > – Similar to std::binder2nd, but giving the argument types explicitly."
---

<p>__gnu_parallel::__binder2nd&lt; _Operation, _FirstArgumentType, _SecondArgumentType, _ResultType &gt; – Similar to std::binder2nd, but giving the argument types explicitly.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;base.h&gt;</code></pre><p>Inherits std::unary_function&lt; _FirstArgumentType, _ResultType &gt;.</p><h3>Public Types</h3><pre><code>typedef _FirstArgumentType argument_type
argument_type is the type of the argument typedef _ResultType result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><p>__binder2nd (const _Operation &amp;__x, const _SecondArgumentType &amp;__y) _ResultType operator() (_FirstArgumentType &amp;__x) _ResultType operator() (const _FirstArgumentType &amp;__x) const</p><h3>Protected Attributes</h3><p>_Operation _M_op _SecondArgumentType _M_value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Operation, typename _FirstArgumentType, typename _SecondArgumentType, typename _ResultType&gt;</h3>
<p>class __gnu_parallel::__binder2nd&lt; _Operation, _FirstArgumentType, _SecondArgumentType, _ResultType &gt;&quot;Similar to std::binder2nd, but giving the argument types explicitly.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _FirstArgumentType <b>std::unary_function</b>&lt; _FirstArgumentType, _ResultType &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef _ResultType <b>std::unary_function</b>&lt; _FirstArgumentType, _ResultType &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
