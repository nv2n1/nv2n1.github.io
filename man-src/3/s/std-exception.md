---
title: "std::exception(3)"
name: "std-exception"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-exception/"
description: "std::exception – Base class for all library exceptions."
---

<p>std::exception – Base class for all library exceptions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;exception.h&gt;</code></pre><p>Inherited by , , , , __gnu_cxx::forced_error, __gnu_cxx::recursive_init_error, std::bad_alloc, std::bad_cast, std::bad_exception, std::bad_function_call, std::bad_optional_access, and std::bad_typeid.</p><h3>Public Member Functions</h3><p>exception (const exception &amp;)=default exception (exception &amp;&amp;)=default exception &amp; operator= (const exception &amp;)=default exception &amp; operator= (exception &amp;&amp;)=default virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Base class for all library exceptions.</p>
<p>This is the base class for all exceptions thrown by the standard library, and by certain language expressions. You are free to derive your own exception classes, or use a different hierarchy, or to throw non-class data (e.g., fundamental types).</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::exception::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented in <b>std::bad_alloc</b>, <b>std::bad_any_cast</b>, <b>std::bad_cast</b>, <b>std::bad_exception</b>, <b>std::bad_function_call</b>, <b>std::bad_optional_access</b>, <b>std::bad_typeid</b>, <b>std::bad_weak_ptr</b>, <b>std::experimental::filesystem::v1::filesystem_error</b>, <b>std::experimental::fundamentals_v1::bad_any_cast</b>, <b>std::filesystem::filesystem_error</b>, <b>std::future_error</b>, <b>std::ios_base::failure</b>, <b>std::logic_error</b>, and <b>std::runtime_error</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
