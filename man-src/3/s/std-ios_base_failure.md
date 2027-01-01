---
title: "std::ios_base_failure(3)"
name: "std-ios_base_failure"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-ios_base_failure/"
description: "std::ios_base::failure – These are thrown to indicate problems with io."
---

<p>std::ios_base::failure – These are thrown to indicate problems with io.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ios_base.h&gt;</code></pre><p>Inherits std::exception.</p><h3>Public Member Functions</h3><pre><code>failure (const char *__s, const error_code &amp;=error_code{})
failure (const string &amp;__s, const error_code &amp;) noexcept
failure (const string &amp;__str) throw ()
error_code code () const noexcept
virtual const char * what () const throw ()</code></pre><h2>Detailed Description</h2>
<p>These are thrown to indicate problems with io.</p>
<p>27.4.2.1.1 Class ios_base::failure</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::ios_base::failure::what () const [virtual]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented from <b>std::exception</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
