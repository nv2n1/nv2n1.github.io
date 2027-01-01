---
title: "__gnu_cxx::throw_value_limit(3)"
name: "__gnu_cxx-throw_value_limit"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-throw_value_limit/"
description: "__gnu_cxx::throw_value_limit – Type throwing via limit condition."
---

<p>__gnu_cxx::throw_value_limit – Type throwing via limit condition.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;throw_allocator.h&gt;</code></pre><p>Inherits __gnu_cxx::throw_value_base&lt; limit_condition &gt;.</p><h3>Public Types</h3><pre><code>typedef throw_value_base&lt; limit_condition &gt; base_type
typedef limit_condition condition_type</code></pre><h3>Public Member Functions</h3><p>throw_value_limit (const std::size_t __i) throw_value_limit (const throw_value_limit &amp;__other) throw_value_limit (throw_value_limit &amp;&amp;)=default throw_value_base &amp; operator++ () throw_value_limit &amp; operator= (const throw_value_limit &amp;__other) throw_value_limit &amp; operator= (throw_value_limit &amp;&amp;)=default</p><h3>Static Public Member Functions</h3><pre><code>static size_t &amp; count ()
static size_t &amp; limit ()
static void set_limit (const size_t __l)
static void throw_conditionally ()</code></pre><h3>Public Attributes</h3><p>std::size_t _M_i</p><h2>Detailed Description</h2>
<p>Type throwing via limit condition.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
