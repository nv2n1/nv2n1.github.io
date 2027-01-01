---
title: "std::bad_cast(3)"
name: "std-bad_cast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-bad_cast/"
description: "std::bad_cast – Thrown during incorrect typecasting."
---

<p>std::bad_cast – Thrown during incorrect typecasting.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;typeinfo&gt;</code></pre><p>Inherits std::exception.</p><p>Inherited by std::bad_any_cast, and std::experimental::fundamentals_v1::bad_any_cast.</p><h3>Public Member Functions</h3><p>virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Thrown during incorrect typecasting.</p>
<p>If you attempt an invalid dynamic_cast expression, an instance of this class (or something derived from this class) is thrown.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::bad_cast::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::bad_any_cast</b>, and <b>std::experimental::fundamentals_v1::bad_any_cast</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
