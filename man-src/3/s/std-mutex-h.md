---
title: "std::mutex.h(3)"
name: "std-mutex-h"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-mutex-h/"
description: "std_mutex.h"
---

<p>std_mutex.h</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>struct std::adopt_lock_t Assume the calling thread has already obtained mutex ownership and manage it. struct std::defer_lock_t Do not acquire ownership of the mutex. class std::lock_guard&lt; _Mutex &gt; A simple scoped lock type. class std::mutex The standard mutex type. struct std::try_to_lock_t Try to acquire ownership of the mutex without blocking.</p><h3>Namespaces</h3><p>namespace std ISO C++ entities toplevel namespace is std.</p><h3>Variables</h3><p>constexpr adopt_lock_t std::adopt_lock Tag used to make a scoped lock take ownership of a locked mutex. constexpr defer_lock_t std::defer_lock Tag used to prevent a scoped lock from acquiring ownership of a mutex. constexpr try_to_lock_t std::try_to_lock Tag used to prevent a scoped lock from blocking if a mutex is locked.</p><h2>Detailed Description</h2>
<p>This is an internal header file, included by other library headers. Do not attempt to use it directly. Instead, include &lt;mutex&gt;.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
