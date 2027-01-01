---
title: "__gnu_parallel::_Lexicographic(3)"
name: "__gnu_parallel-_lexicographic"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_lexicographic/"
description: "__gnu_parallel::_Lexicographic< _T1, _T2, _Compare > – Compare __a pair of types lexicographically, ascending."
---

<p>__gnu_parallel::_Lexicographic&lt; _T1, _T2, _Compare &gt; – Compare __a pair of types lexicographically, ascending.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;multiseq_selection.h&gt;</code></pre><p>Inherits std::binary_function&lt; std::pair&lt; _T1, _T2 &gt;, std::pair&lt; _T1, _T2 &gt;, bool &gt;.</p><h3>Public Types</h3><pre><code>typedef std::pair&lt; _T1, _T2 &gt; first_argument_type
first_argument_type is the type of the first argument typedef bool result_type
result_type is the return type typedef std::pair&lt; _T1, _T2 &gt; second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><p>_Lexicographic (_Compare &amp;__comp) bool operator() (const std::pair&lt; _T1, _T2 &gt; &amp;__p1, const std::pair&lt; _T1, _T2 &gt; &amp;__p2) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _T1, typename _T2, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_Lexicographic&lt; _T1, _T2, _Compare &gt;&quot;Compare __a pair of types lexicographically, ascending.</p> <h2>Member Typedef Documentation</h2> <h3>typedef <b>std::pair</b>&lt; _T1, _T2 &gt; <b>std::binary_function</b>&lt; <b>std::pair</b>&lt; _T1, _T2 &gt;, <b>std::pair</b>&lt; _T1, _T2 &gt;, bool &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>typedef bool <b>std::binary_function</b>&lt; <b>std::pair</b>&lt; _T1, _T2 &gt;, <b>std::pair</b>&lt; _T1, _T2 &gt;, bool &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>typedef <b>std::pair</b>&lt; _T1, _T2 &gt; <b>std::binary_function</b>&lt; <b>std::pair</b>&lt; _T1, _T2 &gt;, <b>std::pair</b>&lt; _T1, _T2 &gt;, bool &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
