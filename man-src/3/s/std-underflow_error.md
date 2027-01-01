---
title: "std::underflow_error(3)"
name: "std-underflow_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-underflow_error/"
description: "std::underflow_error"
---

<p>std::underflow_error</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdexcept&gt;</code></pre><p>Inherits std::runtime_error.</p><h3>Public Member Functions</h3><p>underflow_error (const char *) _GLIBCXX_TXN_SAFE underflow_error (const string &amp;__arg) _GLIBCXX_TXN_SAFE underflow_error (const underflow_error &amp;)=default underflow_error (underflow_error &amp;&amp;)=default underflow_error &amp; operator= (const underflow_error &amp;)=default underflow_error &amp; operator= (underflow_error &amp;&amp;)=default virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Thrown to indicate arithmetic underflow.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::runtime_error::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::experimental::filesystem::v1::filesystem_error</b>, and <b>std::filesystem::filesystem_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
