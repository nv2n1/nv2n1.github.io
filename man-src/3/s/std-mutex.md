---
title: "std::mutex(3)"
name: "std-mutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-mutex/"
description: "std::mutex – The standard mutex type."
---

<p>std::mutex – The standard mutex type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;std_mutex.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef __native_type * native_handle_type</code></pre><h3>Public Member Functions</h3><pre><code>mutex (const mutex &amp;)=delete
void lock ()
native_handle_type native_handle () noexcept
mutex &amp; operator= (const mutex &amp;)=delete
bool try_lock () noexcept
void unlock ()</code></pre><h2>Detailed Description</h2>
<p>The standard mutex type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
