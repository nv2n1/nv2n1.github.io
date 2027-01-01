---
title: "std::bad_optional_access(3)"
name: "std-bad_optional_access"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-bad_optional_access/"
description: "std::bad_optional_access – Exception class thrown when a disengaged optional object is dereferenced."
---

<p>std::bad_optional_access – Exception class thrown when a disengaged optional object is dereferenced.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;optional&gt;</code></pre><p>Inherits std::exception.</p><h3>Public Member Functions</h3><p>const char * what () const noexcept override</p><h2>Detailed Description</h2>
<p>Exception class thrown when a disengaged optional object is dereferenced.</p> <h2>Member Function Documentation</h2> <h3>const char * std::bad_optional_access::what () const [inline], [override], [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented from <b>std::exception</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
