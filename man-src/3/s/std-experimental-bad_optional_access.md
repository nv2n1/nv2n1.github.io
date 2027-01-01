---
title: "std::experimental::bad_optional_access(3)"
name: "std-experimental-bad_optional_access"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-experimental-bad_optional_access/"
description: "std::experimental::bad_optional_access – Exception class thrown when a disengaged optional object is dereferenced."
---

<p>std::experimental::bad_optional_access – Exception class thrown when a disengaged optional object is dereferenced.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;optional&gt;</code></pre><p>Inherits std::logic_error.</p><h3>Public Member Functions</h3><p>bad_optional_access (const char *__arg) virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Exception class thrown when a disengaged optional object is dereferenced.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::logic_error::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::future_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
