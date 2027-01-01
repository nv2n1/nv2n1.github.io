---
title: "__gnu_cxx::throw_value_base(3)"
name: "__gnu_cxx-throw_value_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-throw_value_base/"
description: "__gnu_cxx::throw_value_base< _Cond > – Class with exception generation control. Intended to be used as a value_type in templatized code."
---

<p>__gnu_cxx::throw_value_base&lt; _Cond &gt; – Class with exception generation control. Intended to be used as a value_type in templatized code.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;throw_allocator.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Cond condition_type</code></pre><h3>Public Member Functions</h3><p>throw_value_base (const std::size_t __i) throw_value_base (const throw_value_base &amp;__v) throw_value_base (throw_value_base &amp;&amp;)=default throw_value_base &amp; operator++ () throw_value_base &amp; operator= (const throw_value_base &amp;__v) throw_value_base &amp; operator= (throw_value_base &amp;&amp;)=default</p><h3>Public Attributes</h3><p>std::size_t _M_i</p><h2>Detailed Description</h2> <h3>template&lt;typename _Cond&gt;</h3>
<p>struct __gnu_cxx::throw_value_base&lt; _Cond &gt;&quot;Class with exception generation control. Intended to be used as a value_type in templatized code.</p>
<p>Note: Destructor not allowed to throw.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
