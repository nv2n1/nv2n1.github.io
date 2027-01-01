---
title: "__gnu_cxx::__detail::_Ffit_finder(3)"
name: "__gnu_cxx-__detail-_ffit_finder"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__detail-_ffit_finder/"
description: "__gnu_cxx::__detail::_Ffit_finder< _Tp > – The class which acts as a predicate for applying the first-fit memory allocation policy for the bitmap allocator."
---

<p>__gnu_cxx::__detail::_Ffit_finder&lt; _Tp &gt; – The class which acts as a predicate for applying the first-fit memory allocation policy for the bitmap allocator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bitmap_allocator.h&gt;</code></pre><p>Inherits std::unary_function&lt; std::pair&lt; _Tp, _Tp &gt;, bool &gt;.</p><h3>Public Types</h3><pre><code>typedef std::pair&lt; _Tp, _Tp &gt; argument_type
argument_type is the type of the argument typedef bool result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><pre><code>std::size_t * _M_get () const throw ()
_Counter_type _M_offset () const throw ()
bool operator() (_Block_pair __bp) throw ()</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::__detail::_Ffit_finder&lt; _Tp &gt;&quot;The class which acts as a predicate for applying the first-fit memory allocation policy for the bitmap allocator.</p> <h2>Member Typedef Documentation</h2> <h3>typedef <b>std::pair</b>&lt; _Tp, _Tp &gt; <b>std::unary_function</b>&lt; <b>std::pair</b>&lt; _Tp, _Tp &gt;, bool &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef bool <b>std::unary_function</b>&lt; <b>std::pair</b>&lt; _Tp, _Tp &gt;, bool &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
