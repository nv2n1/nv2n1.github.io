---
title: "std::out_of_range(3)"
name: "std-out_of_range"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-out_of_range/"
description: "std::out_of_range"
---

<p>std::out_of_range</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdexcept&gt;</code></pre><p>Inherits std::logic_error.</p><h3>Public Member Functions</h3><p>out_of_range (const char *) _GLIBCXX_TXN_SAFE out_of_range (const out_of_range &amp;)=default out_of_range (const string &amp;__arg) _GLIBCXX_TXN_SAFE out_of_range (out_of_range &amp;&amp;)=default out_of_range &amp; operator= (const out_of_range &amp;)=default out_of_range &amp; operator= (out_of_range &amp;&amp;)=default virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>This represents an argument whose value is not within the expected range (e.g., boundary checks in basic_string).</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::logic_error::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::future_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
