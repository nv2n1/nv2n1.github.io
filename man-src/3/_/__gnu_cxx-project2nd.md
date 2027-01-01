---
title: "__gnu_cxx::project2nd(3)"
name: "__gnu_cxx-project2nd"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-project2nd/"
description: "__gnu_cxx::project2nd< _Arg1, _Arg2 > – An SGI extension ."
---

<p>__gnu_cxx::project2nd&lt; _Arg1, _Arg2 &gt; – An <b>SGI extension </b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;functional&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Arg1 first_argument_type
first_argument_type is the type of the first argument typedef _Arg2 result_type
result_type is the return type typedef _Arg2 second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><p>_Arg2 operator() (const _Arg1 &amp;, const _Arg2 &amp;__y) const</p><h2>Detailed Description</h2> <h3>template&lt;class _Arg1, class _Arg2&gt;</h3>
<p>struct __gnu_cxx::project2nd&lt; _Arg1, _Arg2 &gt;&quot;An <b>SGI extension </b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Arg1 <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Arg2 &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>typedef _Arg2 <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Arg2 &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>typedef _Arg2 <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Arg2 &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
