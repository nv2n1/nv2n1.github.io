---
title: "std::logic_error(3)"
name: "std-logic_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-logic_error/"
description: "std::logic_error – One of two subclasses of exception."
---

<p>std::logic_error – One of two subclasses of exception.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdexcept&gt;</code></pre><p>Inherits std::exception.</p><p>Inherited by __gnu_pbds::container_error, std::domain_error, std::experimental::fundamentals_v1::bad_optional_access, std::future_error, std::invalid_argument, std::length_error, and std::out_of_range.</p><h3>Public Member Functions</h3><p>logic_error (const char *) _GLIBCXX_TXN_SAFE logic_error (const logic_error &amp;)=default logic_error (const string &amp;__arg) _GLIBCXX_TXN_SAFE logic_error (logic_error &amp;&amp;) noexcept logic_error &amp; operator= (const logic_error &amp;)=default logic_error &amp; operator= (logic_error &amp;&amp;) noexcept virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>One of two subclasses of exception.</p>
<p>Logic errors represent problems in the internal logic of a program; in theory, these are preventable, and even detectable before the program runs (e.g., violations of class invariants).</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::logic_error::logic_error (const <b>string</b> &amp; __arg) [explicit]</h3>
<p>Takes a character string describing the error.</p>
<p>References <b>logic_error()</b>.</p>
<p>Referenced by <b>logic_error()</b>.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::logic_error::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::future_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
