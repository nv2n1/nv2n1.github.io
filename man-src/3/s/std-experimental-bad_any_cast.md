---
title: "std::experimental::bad_any_cast(3)"
name: "std-experimental-bad_any_cast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-experimental-bad_any_cast/"
description: "std::experimental::bad_any_cast – Exception class thrown by a failed any_cast."
---

<p>std::experimental::bad_any_cast – Exception class thrown by a failed any_cast.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;any&gt;</code></pre><p>Inherits std::bad_cast.</p><h3>Public Member Functions</h3><p>virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Exception class thrown by a failed any_cast.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::experimental::bad_any_cast::what () const [inline], [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented from <b>std::bad_cast</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
