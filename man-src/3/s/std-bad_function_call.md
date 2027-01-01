---
title: "std::bad_function_call(3)"
name: "std-bad_function_call"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-bad_function_call/"
description: "std::bad_function_call – Exception class thrown when class template function's operator() is called with an empty target."
---

<p>std::bad_function_call – Exception class thrown when class template function's operator() is called with an empty target.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;std_function.h&gt;</code></pre><p>Inherits std::exception.</p><h3>Public Member Functions</h3><p>const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Exception class thrown when class template function's operator() is called with an empty target.</p> <h2>Member Function Documentation</h2> <h3>const char * std::bad_function_call::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented from <b>std::exception</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
