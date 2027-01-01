---
title: "__gnu_cxx::throw_value_random(3)"
name: "__gnu_cxx-throw_value_random"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-throw_value_random/"
description: "__gnu_cxx::throw_value_random – Type throwing via random condition."
---

<p>__gnu_cxx::throw_value_random – Type throwing via random condition.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;throw_allocator.h&gt;</code></pre><p>Inherits __gnu_cxx::throw_value_base&lt; random_condition &gt;.</p><h3>Public Types</h3><pre><code>typedef throw_value_base&lt; random_condition &gt; base_type
typedef random_condition condition_type</code></pre><h3>Public Member Functions</h3><pre><code>throw_value_random (const std::size_t __i)
throw_value_random (const throw_value_random &amp;__other)
throw_value_random (throw_value_random &amp;&amp;)=default
throw_value_base &amp; operator++ ()
throw_value_random &amp; operator= (const throw_value_random &amp;__other)
throw_value_random &amp; operator= (throw_value_random &amp;&amp;)=default
void seed (unsigned long __s)</code></pre><h3>Static Public Member Functions</h3><pre><code>static void set_probability (double __p)
static void throw_conditionally ()</code></pre><h3>Public Attributes</h3><p>std::size_t _M_i</p><h2>Detailed Description</h2>
<p>Type throwing via random condition.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
