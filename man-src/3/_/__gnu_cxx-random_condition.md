---
title: "__gnu_cxx::random_condition(3)"
name: "__gnu_cxx-random_condition"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-random_condition/"
description: "__gnu_cxx::random_condition – Base class for random probability control and throw."
---

<p>__gnu_cxx::random_condition – Base class for random probability control and throw.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;throw_allocator.h&gt;</code></pre><p>Inherits __gnu_cxx::condition_base.</p><p>Inherited by __gnu_cxx::throw_allocator_base&lt; _Tp, random_condition &gt;, and __gnu_cxx::throw_value_base&lt; random_condition &gt;.</p><h3>Classes</h3><p>struct always_adjustor Always enter the condition. struct group_adjustor Group condition. struct never_adjustor Never enter the condition.</p><h3>Public Member Functions</h3><pre><code>void seed (unsigned long __s)</code></pre><h3>Static Public Member Functions</h3><pre><code>static void set_probability (double __p)
static void throw_conditionally ()</code></pre><h2>Detailed Description</h2>
<p>Base class for random probability control and throw.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
