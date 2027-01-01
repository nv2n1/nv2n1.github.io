---
title: "std::thread.h(3)"
name: "std-thread-h"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-thread-h/"
description: "std_thread.h"
---

<p>std_thread.h</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>struct std::hash&lt; thread::id &gt; std::hash specialization for thread::id. class std::thread::id thread::id class std::thread thread</p><h3>Namespaces</h3><p>namespace std ISO C++ entities toplevel namespace is std. namespace std::this_thread ISO C++ 2011 namespace for interacting with the current thread.</p><h3>Functions</h3><p>thread::id std::this_thread::get_id () noexcept this_thread::get_id bool std::operator== (thread::id __x, thread::id __y) void std::swap (thread &amp;__x, thread &amp;__y) noexcept void std::this_thread::yield () noexcept this_thread::yield</p><h2>Detailed Description</h2>
<p>This is an internal header file, included by other library headers. Do not attempt to use it directly. Instead, include &lt;thread&gt;.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
