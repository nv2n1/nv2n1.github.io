---
title: "std::error_condition(3)"
name: "std-error_condition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-error_condition/"
description: "std::error_condition"
---

<p>std::error_condition</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;system_error&gt;</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _ErrorConditionEnum, typename = typename enable_if&lt;is_error_condition_enum&lt;_ErrorConditionEnum&gt;::value&gt;::type&gt; error_condition (_ErrorConditionEnum __e) noexcept error_condition (int __v, const error_category &amp;__cat) noexcept void assign (int __v, const error_category &amp;__cat) noexcept const error_category &amp; category () const noexcept void clear () noexcept string message () const operator bool () const noexcept template&lt;typename _ErrorConditionEnum&gt; enable_if&lt; is_error_condition_enum&lt; _ErrorConditionEnum &gt;::value, error_condition &amp; &gt;::type operator= (_ErrorConditionEnum __e) noexcept int value () const noexcept</p><h3>Related Symbols</h3><p>(Note that these are not member symbols.) error_condition make_error_condition (errc __e) noexcept Create an error_condition representing a standard errc condition. bool operator!= (const error_condition &amp;__lhs, const error_code &amp;__rhs) noexcept bool operator!= (const error_condition &amp;__lhs, const error_condition &amp;__rhs) noexcept bool operator&lt; (const error_condition &amp;__lhs, const error_condition &amp;__rhs) noexcept Define an ordering for error_condition objects. bool operator== (const error_condition &amp;__lhs, const error_code &amp;__rhs) noexcept bool operator== (const error_condition &amp;__lhs, const error_condition &amp;__rhs) noexcept</p><h2>Detailed Description</h2>
<p>Class error_condition</p>

<p>This class represents error conditions that may be visible at an API boundary. Different error_code values that can occur within a library or module might map to the same error_condition.</p>

<p>An error_condition represents something that the program can test for, and subsequently take appropriate action.</p>

<p><b>Since</b></p>
<p>C++11</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
