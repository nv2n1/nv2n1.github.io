---
title: "std::bad_weak_ptr(3)"
name: "std-bad_weak_ptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-bad_weak_ptr/"
description: "std::bad_weak_ptr – Exception possibly thrown by shared_ptr."
---

<p>std::bad_weak_ptr – Exception possibly thrown by shared_ptr.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shared_ptr_base.h&gt;</code></pre><p>Inherits std::exception.</p><h3>Public Member Functions</h3><p>virtual char const * what () const noexcept</p><h2>Detailed Description</h2>
<p>Exception possibly thrown by shared_ptr.</p> <h2>Member Function Documentation</h2> <h3>virtual char const * std::bad_weak_ptr::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error.</p>
<p>Reimplemented from <b>std::exception</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
