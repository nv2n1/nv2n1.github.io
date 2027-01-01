---
title: "std::scoped_lock(3)"
name: "std-scoped_lock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-scoped_lock/"
description: "std::scoped_lock< _MutexTypes > – A scoped lock type for multiple lockable objects."
---

<p>std::scoped_lock&lt; _MutexTypes &gt; – A scoped lock type for multiple lockable objects.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mutex&gt;</code></pre><h3>Public Member Functions</h3><p>scoped_lock (_MutexTypes &amp;... __m) scoped_lock (adopt_lock_t, _MutexTypes &amp;... __m) noexcept scoped_lock (const scoped_lock &amp;)=delete scoped_lock &amp; operator= (const scoped_lock &amp;)=delete</p><h2>Detailed Description</h2> <h3>template&lt;typename... _MutexTypes&gt;</h3>
<p>class std::scoped_lock&lt; _MutexTypes &gt;&quot;A scoped lock type for multiple lockable objects.</p>
<p>A scoped_lock controls mutex ownership within a scope, releasing ownership in the destructor.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
