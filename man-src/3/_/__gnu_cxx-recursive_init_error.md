---
title: "__gnu_cxx::recursive_init_error(3)"
name: "__gnu_cxx-recursive_init_error"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-recursive_init_error/"
description: "__gnu_cxx::recursive_init_error – Exception thrown by __cxa_guard_acquire."
---

<p>__gnu_cxx::recursive_init_error – Exception thrown by __cxa_guard_acquire.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cxxabi.h&gt;</code></pre><p>Inherits std::exception.</p><h3>Public Member Functions</h3><p>virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Exception thrown by __cxa_guard_acquire.</p>
<p>C++ 2011 6.7 [stmt.dcl]/4: If control re-enters the declaration recursively while the variable is being initialized, the behavior is undefined.</p>

<p>Since we already have a library function to handle locking, we might as well check for this situation and throw an exception. We use the second byte of the guard variable to remember that we're in the middle of an initialization.</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::exception::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented in <b>std::bad_alloc</b>, <b>std::bad_any_cast</b>, <b>std::bad_cast</b>, <b>std::bad_exception</b>, <b>std::bad_function_call</b>, <b>std::bad_optional_access</b>, <b>std::bad_typeid</b>, <b>std::bad_weak_ptr</b>, <b>std::experimental::filesystem::v1::filesystem_error</b>, <b>std::experimental::fundamentals_v1::bad_any_cast</b>, <b>std::filesystem::filesystem_error</b>, <b>std::future_error</b>, <b>std::ios_base::failure</b>, <b>std::logic_error</b>, and <b>std::runtime_error</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
