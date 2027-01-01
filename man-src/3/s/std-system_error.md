---
title: "std::system_error(3)"
name: "std-system_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-system_error/"
description: "std::system_error – An exception type that includes an error_code value."
---

<p>std::system_error – An exception type that includes an error_code value.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;system_error&gt;</code></pre><p>Inherits std::runtime_error.</p><p>Inherited by std::experimental::filesystem::v1::filesystem_error, and std::filesystem::filesystem_error.</p><h3>Public Member Functions</h3><p>system_error (const system_error &amp;)=default system_error (error_code __ec, const char *__what) system_error (error_code __ec, const string &amp;__what) system_error (error_code __ec=error_code()) system_error (int __v, const error_category &amp;__ecat) system_error (int __v, const error_category &amp;__ecat, const char *__what) system_error (int __v, const error_category &amp;__ecat, const string &amp;__what) const error_code &amp; code () const noexcept system_error &amp; operator= (const system_error &amp;)=default virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>An exception type that includes an error_code value.</p>
<p>Typically used to report errors from the operating system and other low-level APIs.</p>

<p><b>Since</b></p>
<p>C++11</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::runtime_error::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::experimental::filesystem::v1::filesystem_error</b>, and <b>std::filesystem::filesystem_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
