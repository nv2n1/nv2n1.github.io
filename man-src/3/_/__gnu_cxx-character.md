---
title: "__gnu_cxx::character(3)"
name: "__gnu_cxx-character"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-character/"
description: "__gnu_cxx::character< _Value, _Int, _St > – A POD class that serves as a character abstraction class."
---

<p>__gnu_cxx::character&lt; _Value, _Int, _St &gt; – A POD class that serves as a character abstraction class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pod_char_traits.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef character&lt; _Value, _Int, _St &gt; char_type
typedef _Int int_type
typedef _St state_type
typedef _Value value_type</code></pre><h3>Static Public Member Functions</h3><pre><code>template&lt;typename V2&gt; static char_type from (const V2 &amp;v)
template&lt;typename V2&gt; static V2 to (const char_type &amp;c)</code></pre><h3>Public Attributes</h3><p>value_type value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Value, typename _Int, typename _St = std::mbstate_t&gt;</h3>
<p>struct __gnu_cxx::character&lt; _Value, _Int, _St &gt;&quot;A POD class that serves as a character abstraction class.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
