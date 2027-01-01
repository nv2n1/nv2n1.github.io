---
title: "std::lock_guard(3)"
name: "std-lock_guard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-lock_guard/"
description: "std::lock_guard< _Mutex > – A simple scoped lock type."
---

<p>std::lock_guard&lt; _Mutex &gt; – A simple scoped lock type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;std_mutex.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Mutex mutex_type</code></pre><h3>Public Member Functions</h3><p>lock_guard (const lock_guard &amp;)=delete lock_guard (mutex_type &amp;__m) lock_guard (mutex_type &amp;__m, adopt_lock_t) noexcept lock_guard &amp; operator= (const lock_guard &amp;)=delete</p><h2>Detailed Description</h2> <h3>template&lt;typename _Mutex&gt;</h3>
<p>class std::lock_guard&lt; _Mutex &gt;&quot;A simple scoped lock type.</p>
<p>A lock_guard controls mutex ownership within a scope, releasing ownership in the destructor.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
