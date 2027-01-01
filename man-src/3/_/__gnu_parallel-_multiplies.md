---
title: "__gnu_parallel::_Multiplies(3)"
name: "__gnu_parallel-_multiplies"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_multiplies/"
description: "__gnu_parallel::_Multiplies< _Tp1, _Tp2, _Result > – Similar to std::multiplies, but allows two different types."
---

<p>__gnu_parallel::_Multiplies&lt; _Tp1, _Tp2, _Result &gt; – Similar to std::multiplies, but allows two different types.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;base.h&gt;</code></pre><p>Inherits std::binary_function&lt; _Arg1, _Arg2, _Result &gt;.</p><h3>Public Types</h3><pre><code>typedef _Arg1 first_argument_type
first_argument_type is the type of the first argument typedef _Result result_type
result_type is the return type typedef _Arg2 second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><p>_Result operator() (const _Tp1 &amp;__x, const _Tp2 &amp;__y) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp1, typename _Tp2, typename _Result = __typeof__(*static_cast&lt;_Tp1*&gt;(0)			* *static_cast&lt;_Tp2*&gt;(0))&gt;</h3>
<p>struct __gnu_parallel::_Multiplies&lt; _Tp1, _Tp2, _Result &gt;&quot;Similar to std::multiplies, but allows two different types.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt; typedef _Arg1 <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Result &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt; typedef _Result <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Result &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt; typedef _Arg2 <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Result &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
