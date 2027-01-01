---
title: "std::bad_alloc(3)"
name: "std-bad_alloc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-bad_alloc/"
description: "std::bad_alloc – Exception possibly thrown by new."
---

<p>std::bad_alloc – Exception possibly thrown by new.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;new&gt;</code></pre><p>Inherits std::exception.</p><h3>Public Member Functions</h3><pre><code>bad_alloc (const bad_alloc &amp;)=default
bad_alloc &amp; operator= (const bad_alloc &amp;)=default
virtual const char * what () const throw ()</code></pre><h2>Detailed Description</h2>
<p>Exception possibly thrown by new.</p>
<p>bad_alloc (or classes derived from it) is used to report allocation errors from the throwing forms of new.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::bad_alloc::what () const [virtual]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
