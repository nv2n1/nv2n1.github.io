---
title: "avr_assert(3)"
name: "avr_assert"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avr_assert/"
description: "avr_assert – <assert.h>: Diagnostics"
---

<p>avr_assert – &lt;assert.h&gt;: Diagnostics</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define assert(expression)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;assert.h&gt; 
</pre>
<p>This header file defines a debugging aid.</p>

<p>As there is no standard error output stream available for many applications using this library, the generation of a printable error message is not enabled by default. These messages will only be generated if the application defines the macro</p>

<pre>__ASSERT_USE_STDERR </pre>
<p>before including the &lt;<b>assert.h</b>&gt;<b> header file. By default, only </b><b>abort()</b><b> will be called to halt the application.</b></p> <h2>Macro Definition Documentation</h2> <h3>#define assert( expression)</h3>
<p><b>Parameters</b></p>
<p><i>expression</i> Expression to test for.</p>
<p>The <b>assert()</b> macro tests the given expression and if it is false, the calling process is terminated. A diagnostic message is written to stderr and the function <b>abort()</b> is called, effectively terminating the program.</p>

<p>If expression is true, the <b>assert()</b> macro does nothing.</p>

<p>The <b>assert()</b> macro may be removed at compile time by defining NDEBUG as a macro (e.g., by using the compiler option -DNDEBUG).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
