---
title: "std::error_code(3)"
name: "std-error_code"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-error_code/"
description: "std::error_code"
---

<p>std::error_code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;system_error&gt;</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _ErrorCodeEnum, typename = typename enable_if&lt;is_error_code_enum&lt;_ErrorCodeEnum&gt;::value&gt;::type&gt; error_code (_ErrorCodeEnum __e) noexcept error_code (int __v, const error_category &amp;__cat) noexcept void assign (int __v, const error_category &amp;__cat) noexcept const error_category &amp; category () const noexcept void clear () noexcept error_condition default_error_condition () const noexcept string message () const operator bool () const noexcept template&lt;typename _ErrorCodeEnum&gt; enable_if&lt; is_error_code_enum&lt; _ErrorCodeEnum &gt;::value, error_code &amp; &gt;::type operator= (_ErrorCodeEnum __e) noexcept int value () const noexcept</p><h3>Related Symbols</h3><p>(Note that these are not member symbols.) bool operator!= (const error_code &amp;__lhs, const error_code &amp;__rhs) noexcept bool operator!= (const error_code &amp;__lhs, const error_condition &amp;__rhs) noexcept bool operator== (const error_code &amp;__lhs, const error_code &amp;__rhs) noexcept bool operator== (const error_code &amp;__lhs, const error_condition &amp;__rhs) noexcept</p><p>error_code make_error_code (errc __e) noexcept</p><h2>Detailed Description</h2>
<p>Class error_code</p>

<p>This class is a value type storing an integer error number and a category that gives meaning to the error number. Typically this is done close the the point where the error happens, to capture the original error value.</p>

<p>An error_code object can be used to store the original error value emitted by some subsystem, with a category relevant to the subsystem. For example, errors from POSIX library functions can be represented by an errno value and the &quot;generic&quot; category, but errors from an HTTP library might be represented by an HTTP response status code (e.g. 404) and a custom category defined by the library.</p>

<p><b>Since</b></p>
<p>C++11</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
