---
title: "std::shared_mutex(3)"
name: "std-shared_mutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-shared_mutex/"
description: "std::shared_mutex – The standard shared mutex type."
---

<p>std::shared_mutex – The standard shared mutex type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shared_mutex&gt;</code></pre><h3>Public Member Functions</h3><pre><code>shared_mutex (const shared_mutex &amp;)=delete
void lock ()
void lock_shared ()
shared_mutex &amp; operator= (const shared_mutex &amp;)=delete
bool try_lock ()
bool try_lock_shared ()
void unlock ()
void unlock_shared ()</code></pre><h3>Related Symbols</h3><p>(Note that these are not member symbols.) template&lt;typename _Mutex&gt; void swap (shared_lock&lt; _Mutex &gt; &amp;__x, shared_lock&lt; _Mutex &gt; &amp;__y) noexcept Swap specialization for shared_lock.</p><h2>Detailed Description</h2>
<p>The standard shared mutex type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
