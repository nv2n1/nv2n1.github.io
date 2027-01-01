---
title: "std::recursive_mutex(3)"
name: "std-recursive_mutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-recursive_mutex/"
description: "std::recursive_mutex – The standard recursive mutex type."
---

<p>std::recursive_mutex – The standard recursive mutex type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mutex&gt;</code></pre><h3>Public Types</h3><pre><code>typedef __native_type * native_handle_type</code></pre><h3>Public Member Functions</h3><pre><code>recursive_mutex (const recursive_mutex &amp;)=delete
void lock ()
native_handle_type native_handle () noexcept
recursive_mutex &amp; operator= (const recursive_mutex &amp;)=delete
bool try_lock () noexcept
void unlock ()</code></pre><h2>Detailed Description</h2>
<p>The standard recursive mutex type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
