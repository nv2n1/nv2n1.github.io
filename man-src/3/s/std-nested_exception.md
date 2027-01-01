---
title: "std::nested_exception(3)"
name: "std-nested_exception"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-nested_exception/"
description: "std::nested_exception – Exception class with exception_ptr data member."
---

<p>std::nested_exception – Exception class with exception_ptr data member.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nested_exception.h&gt;</code></pre><h3>Public Member Functions</h3><p>nested_exception (const nested_exception &amp;) noexcept=default exception_ptr nested_ptr () const noexcept nested_exception &amp; operator= (const nested_exception &amp;) noexcept=default void rethrow_nested () const</p><h2>Detailed Description</h2>
<p>Exception class with exception_ptr data member.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
