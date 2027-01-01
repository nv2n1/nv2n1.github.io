---
title: "std::length_error(3)"
name: "std-length_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-length_error/"
description: "std::length_error"
---

<p>std::length_error</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdexcept&gt;</code></pre><p>Inherits std::logic_error.</p><h3>Public Member Functions</h3><p>length_error (const char *) _GLIBCXX_TXN_SAFE length_error (const length_error &amp;)=default length_error (const string &amp;__arg) _GLIBCXX_TXN_SAFE length_error (length_error &amp;&amp;)=default length_error &amp; operator= (const length_error &amp;)=default length_error &amp; operator= (length_error &amp;&amp;)=default virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Thrown when an object is constructed that would exceed its maximum permitted size (e.g., a basic_string instance).</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::logic_error::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::future_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
