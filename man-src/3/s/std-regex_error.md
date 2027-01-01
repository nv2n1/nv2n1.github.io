---
title: "std::regex_error(3)"
name: "std-regex_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-regex_error/"
description: "std::regex_error – A regular expression exception class."
---

<p>std::regex_error – A regular expression exception class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex_error.h&gt;</code></pre><p>Inherits std::runtime_error.</p><h3>Public Member Functions</h3><p>regex_error (regex_constants::error_type __ecode) Constructs a regex_error object. regex_constants::error_type code () const noexcept Gets the regex error code. virtual const char * what () const noexcept</p><h3>Friends</h3><pre><code>void __throw_regex_error (regex_constants::error_type __ecode, const char *__what)</code></pre><h2>Detailed Description</h2>
<p>A regular expression exception class.</p>
<p>The regular expression library throws objects of this class on error.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::regex_error::regex_error (<b>regex_constants::error_type</b> __ecode) [explicit]</h3>
<p>Constructs a regex_error object.</p>
<p><b>Parameters</b></p>
<p><i>__ecode</i> the regex error code.</p>
<p>References <b>regex_error()</b>.</p>
<p>Referenced by <b>regex_error()</b>.</p> <h2>Member Function Documentation</h2> <h3><b>regex_constants::error_type</b> std::regex_error::code () const [inline], [noexcept]</h3>
<p>Gets the regex error code.</p>
<p><b>Returns</b></p>
<p>the regex error code.</p>
<p>References <b>code()</b>.</p>
<p>Referenced by <b>code()</b>.</p> <h3>virtual const char * std::runtime_error::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::experimental::filesystem::v1::filesystem_error</b>, and <b>std::filesystem::filesystem_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
