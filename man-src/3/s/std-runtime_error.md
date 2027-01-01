---
title: "std::runtime_error(3)"
name: "std-runtime_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-runtime_error/"
description: "std::runtime_error – One of two subclasses of exception."
---

<p>std::runtime_error – One of two subclasses of exception.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdexcept&gt;</code></pre><p>Inherits std::exception.</p><p>Inherited by std::overflow_error, std::range_error, std::regex_error, std::system_error, and std::underflow_error.</p><h3>Public Member Functions</h3><p>runtime_error (const char *) _GLIBCXX_TXN_SAFE runtime_error (const runtime_error &amp;)=default runtime_error (const string &amp;__arg) _GLIBCXX_TXN_SAFE runtime_error (runtime_error &amp;&amp;) noexcept runtime_error &amp; operator= (const runtime_error &amp;)=default runtime_error &amp; operator= (runtime_error &amp;&amp;) noexcept virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>One of two subclasses of exception.</p>
<p>Runtime errors represent problems outside the scope of a program; they cannot be easily predicted and can generally only be caught as the program executes.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::runtime_error::runtime_error (const <b>string</b> &amp; __arg) [explicit]</h3>
<p>Takes a character string describing the error.</p>
<p>References <b>runtime_error()</b>.</p>
<p>Referenced by <b>runtime_error()</b>.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::runtime_error::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::experimental::filesystem::v1::filesystem_error</b>, and <b>std::filesystem::filesystem_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
