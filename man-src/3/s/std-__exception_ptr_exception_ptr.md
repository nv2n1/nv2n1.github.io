---
title: "std::__exception_ptr_exception_ptr(3)"
name: "std-__exception_ptr_exception_ptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__exception_ptr_exception_ptr/"
description: "std::__exception_ptr::exception_ptr – An opaque pointer to an arbitrary exception."
---

<p>std::__exception_ptr::exception_ptr – An opaque pointer to an arbitrary exception.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;exception_ptr.h&gt;</code></pre><h3>Public Member Functions</h3><p>exception_ptr (const exception_ptr &amp;) noexcept exception_ptr (exception_ptr &amp;&amp;__o) noexcept exception_ptr (nullptr_t) noexcept const class std::type_info * __cxa_exception_type () const noexcept operator bool () const noexcept exception_ptr &amp; operator= (const exception_ptr &amp;) noexcept exception_ptr &amp; operator= (exception_ptr &amp;&amp;__o) noexcept void swap (exception_ptr &amp;) noexcept</p><h3>Friends</h3><pre><code>bool operator!= (const exception_ptr &amp;__x, const exception_ptr &amp;__y) noexcept
bool operator== (const exception_ptr &amp;__x, const exception_ptr &amp;__y) noexcept
exception_ptr std::current_exception () noexcept
template&lt;typename _Ex&gt; exception_ptr std::make_exception_ptr (_Ex) noexcept
void std::rethrow_exception (exception_ptr)</code></pre><h3>Related Symbols</h3><pre><code>(Note that these are not member symbols.)
void swap (exception_ptr &amp;__lhs, exception_ptr &amp;__rhs)</code></pre><h2>Detailed Description</h2>
<p>An opaque pointer to an arbitrary exception.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
