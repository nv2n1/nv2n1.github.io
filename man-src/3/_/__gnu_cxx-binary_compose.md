---
title: "__gnu_cxx::binary_compose(3)"
name: "__gnu_cxx-binary_compose"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-binary_compose/"
description: "__gnu_cxx::binary_compose< _Operation1, _Operation2, _Operation3 > – An SGI extension ."
---

<p>__gnu_cxx::binary_compose&lt; _Operation1, _Operation2, _Operation3 &gt; – An <b>SGI extension </b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;functional&gt;</code></pre><p>Inherits std::unary_function&lt; _Operation2::argument_type, _Operation1::result_type &gt;.</p><h3>Public Types</h3><pre><code>typedef _Operation2::argument_type argument_type
argument_type is the type of the argument typedef _Operation1::result_type result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><p>binary_compose (const _Operation1 &amp;__x, const _Operation2 &amp;__y, const _Operation3 &amp;__z) _Operation1::result_type operator() (const typename _Operation2::argument_type &amp;__x) const</p><h3>Protected Attributes</h3><p>_Operation1 _M_fn1 _Operation2 _M_fn2 _Operation3 _M_fn3</p><h2>Detailed Description</h2> <h3>template&lt;class _Operation1, class _Operation2, class _Operation3&gt;</h3>
<p>class __gnu_cxx::binary_compose&lt; _Operation1, _Operation2, _Operation3 &gt;&quot;An <b>SGI extension </b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Operation2::argument_type <b>std::unary_function</b>&lt; _Operation2::argument_type, _Operation1::result_type &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef _Operation1::result_type <b>std::unary_function</b>&lt; _Operation2::argument_type, _Operation1::result_type &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
