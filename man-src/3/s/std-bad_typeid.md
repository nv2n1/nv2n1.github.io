---
title: "std::bad_typeid(3)"
name: "std-bad_typeid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-bad_typeid/"
description: "std::bad_typeid – Thrown when a NULL pointer in a typeid expression is used."
---

<p>std::bad_typeid – Thrown when a NULL pointer in a typeid expression is used.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;typeinfo&gt;</code></pre><p>Inherits std::exception.</p><h3>Public Member Functions</h3><p>virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Thrown when a NULL pointer in a typeid expression is used.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::bad_typeid::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented from <b>std::exception</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
