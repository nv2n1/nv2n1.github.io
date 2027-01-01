---
title: "std::domain_error(3)"
name: "std-domain_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-domain_error/"
description: "std::domain_error"
---

<p>std::domain_error</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdexcept&gt;</code></pre><p>Inherits std::logic_error.</p><h3>Public Member Functions</h3><p>domain_error (const char *) _GLIBCXX_TXN_SAFE domain_error (const domain_error &amp;)=default domain_error (const string &amp;__arg) _GLIBCXX_TXN_SAFE domain_error (domain_error &amp;&amp;)=default domain_error &amp; operator= (const domain_error &amp;)=default domain_error &amp; operator= (domain_error &amp;&amp;)=default virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Thrown by the library, or by you, to report domain errors (domain in the mathematical sense).</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::logic_error::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::future_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
