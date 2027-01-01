---
title: "__gnu_parallel::_Less(3)"
name: "__gnu_parallel-_less"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_less/"
description: "__gnu_parallel::_Less< _T1, _T2 > – Similar to std::less, but allows two different types."
---

<p>__gnu_parallel::_Less&lt; _T1, _T2 &gt; – Similar to std::less, but allows two different types.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;base.h&gt;</code></pre><p>Inherits std::binary_function&lt; _T1, _T2, bool &gt;.</p><h3>Public Types</h3><pre><code>typedef _T1 first_argument_type
first_argument_type is the type of the first argument typedef bool result_type
result_type is the return type typedef _T2 second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><p>bool operator() (const _T1 &amp;__t1, const _T2 &amp;__t2) const bool operator() (const _T2 &amp;__t2, const _T1 &amp;__t1) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _T1, typename _T2&gt;</h3>
<p>struct __gnu_parallel::_Less&lt; _T1, _T2 &gt;&quot;Similar to std::less, but allows two different types.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _T1 <b>std::binary_function</b>&lt; _T1, _T2, bool &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>typedef bool <b>std::binary_function</b>&lt; _T1, _T2, bool &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>typedef _T2 <b>std::binary_function</b>&lt; _T1, _T2, bool &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
