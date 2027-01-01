---
title: "std::invalid_argument(3)"
name: "std-invalid_argument"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-invalid_argument/"
description: "std::invalid_argument"
---

<p>std::invalid_argument</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdexcept&gt;</code></pre><p>Inherits std::logic_error.</p><h3>Public Member Functions</h3><p>invalid_argument (const char *) _GLIBCXX_TXN_SAFE invalid_argument (const invalid_argument &amp;)=default invalid_argument (const string &amp;__arg) _GLIBCXX_TXN_SAFE invalid_argument (invalid_argument &amp;&amp;)=default invalid_argument &amp; operator= (const invalid_argument &amp;)=default invalid_argument &amp; operator= (invalid_argument &amp;&amp;)=default virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Thrown to report invalid arguments to functions.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::logic_error::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::future_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
