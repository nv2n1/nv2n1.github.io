---
title: "std::bad_exception(3)"
name: "std-bad_exception"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-bad_exception/"
description: "std::bad_exception"
---

<p>std::bad_exception</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;exception&gt;</code></pre><p>Inherits std::exception.</p><h3>Public Member Functions</h3><p>virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>If an exception is thrown which is not listed in a function's exception specification, one of these may be thrown.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::bad_exception::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented from <b>std::exception</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
