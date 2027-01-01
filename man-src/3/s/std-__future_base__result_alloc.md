---
title: "std::__future_base__Result_alloc(3)"
name: "std-__future_base__result_alloc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__future_base__result_alloc/"
description: "std::__future_base::_Result_alloc< _Res, _Alloc > – A result object that uses an allocator."
---

<p>std::__future_base::_Result_alloc&lt; _Res, _Alloc &gt; – A result object that uses an allocator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;future&gt;</code></pre><p>Inherits std::__future_base::_Result&lt; _Res &gt;.</p><h3>Public Types</h3><pre><code>using __allocator_type
typedef _Res result_type</code></pre><h3>Public Member Functions</h3><p>_Result_alloc (const _Alloc &amp;__a) void _M_set (_Res &amp;&amp;__res) void _M_set (const _Res &amp;__res) _Res &amp; _M_value () noexcept</p><h3>Public Attributes</h3><p>exception_ptr _M_error</p><h2>Detailed Description</h2> <h3>template&lt;typename _Res, typename _Alloc&gt;</h3>
<p>struct std::__future_base::_Result_alloc&lt; _Res, _Alloc &gt;&quot;A result object that uses an allocator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
