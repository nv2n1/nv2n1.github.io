---
title: "__gnu_cxx::limit_condition(3)"
name: "__gnu_cxx-limit_condition"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-limit_condition/"
description: "__gnu_cxx::limit_condition – Base class for incremental control and throw."
---

<p>__gnu_cxx::limit_condition – Base class for incremental control and throw.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;throw_allocator.h&gt;</code></pre><p>Inherits __gnu_cxx::condition_base.</p><p>Inherited by __gnu_cxx::throw_allocator_base&lt; _Tp, limit_condition &gt;, and __gnu_cxx::throw_value_base&lt; limit_condition &gt;.</p><h3>Classes</h3><p>struct always_adjustor Always enter the condition. struct limit_adjustor Enter the nth condition. struct never_adjustor Never enter the condition.</p><h3>Static Public Member Functions</h3><pre><code>static size_t &amp; count ()
static size_t &amp; limit ()
static void set_limit (const size_t __l)
static void throw_conditionally ()</code></pre><h2>Detailed Description</h2>
<p>Base class for incremental control and throw.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
