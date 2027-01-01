---
title: "std::unique_lock(3)"
name: "std-unique_lock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-unique_lock/"
description: "std::unique_lock< _Mutex > – A movable scoped lock type."
---

<p>std::unique_lock&lt; _Mutex &gt; – A movable scoped lock type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unique_lock.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Mutex mutex_type</code></pre><h3>Public Member Functions</h3><pre><code>unique_lock (const unique_lock &amp;)=delete
unique_lock (mutex_type &amp;__m)
unique_lock (mutex_type &amp;__m, adopt_lock_t) noexcept
template&lt;typename _Rep, typename _Period&gt; unique_lock (mutex_type &amp;__m, const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime)
template&lt;typename _Clock, typename _Duration&gt; unique_lock (mutex_type &amp;__m, const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__atime)
unique_lock (mutex_type &amp;__m, defer_lock_t) noexcept
unique_lock (mutex_type &amp;__m, try_to_lock_t)
unique_lock (unique_lock &amp;&amp;__u) noexcept
void lock ()
mutex_type * mutex () const noexcept
operator bool () const noexcept
unique_lock &amp; operator= (const unique_lock &amp;)=delete
unique_lock &amp; operator= (unique_lock &amp;&amp;__u) noexcept
bool owns_lock () const noexcept
mutex_type * release () noexcept
void swap (unique_lock &amp;__u) noexcept
bool try_lock ()
template&lt;typename _Rep, typename _Period&gt; bool try_lock_for (const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime)
template&lt;typename _Clock, typename _Duration&gt; bool try_lock_until (const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__atime)
void unlock ()</code></pre><h3>Related Symbols</h3><p>(Note that these are not member symbols.) template&lt;typename _Mutex&gt; void swap (unique_lock&lt; _Mutex &gt; &amp;__x, unique_lock&lt; _Mutex &gt; &amp;__y) noexcept Swap overload for unique_lock objects.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Mutex&gt;</h3>
<p>class std::unique_lock&lt; _Mutex &gt;&quot;A movable scoped lock type.</p>
<p>A unique_lock controls mutex ownership within a scope. Ownership of the mutex can be delayed until after construction and can be transferred to another unique_lock by move construction or move assignment. If a mutex lock is owned when the destructor runs ownership will be released.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _Mutex&gt; void swap (unique_lock&lt; _Mutex &gt; &amp; __x, unique_lock&lt; _Mutex &gt; &amp; __y) [related]</h3>
<p>Swap overload for unique_lock objects.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
