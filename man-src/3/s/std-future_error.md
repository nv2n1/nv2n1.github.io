---
title: "std::future_error(3)"
name: "std-future_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-future_error/"
description: "std::future_error – Exception type thrown by futures."
---

<p>std::future_error – Exception type thrown by futures.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;future&gt;</code></pre><p>Inherits std::logic_error.</p><h3>Public Member Functions</h3><p>future_error (future_errc __errc) const error_code &amp; code () const noexcept virtual const char * what () const noexcept</p><h3>Friends</h3><pre><code>void __throw_future_error (int)</code></pre><h2>Detailed Description</h2>
<p>Exception type thrown by futures.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::future_error::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::logic_error</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
