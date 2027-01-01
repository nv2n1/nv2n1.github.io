---
title: "std::shared_lock(3)"
name: "std-shared_lock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-shared_lock/"
description: "std::shared_lock< _Mutex > – shared_lock"
---

<p>std::shared_lock&lt; _Mutex &gt; – shared_lock</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shared_mutex&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Mutex mutex_type</code></pre><h3>Public Member Functions</h3><pre><code>shared_lock (mutex_type &amp;__m)
shared_lock (mutex_type &amp;__m, adopt_lock_t)
template&lt;typename _Rep, typename _Period&gt; shared_lock (mutex_type &amp;__m, const chrono::duration&lt; _Rep, _Period &gt; &amp;__rel_time)
template&lt;typename _Clock, typename _Duration&gt; shared_lock (mutex_type &amp;__m, const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__abs_time)
shared_lock (mutex_type &amp;__m, defer_lock_t) noexcept
shared_lock (mutex_type &amp;__m, try_to_lock_t)
shared_lock (shared_lock &amp;&amp;__sl) noexcept
shared_lock (shared_lock const &amp;)=delete
void lock ()
mutex_type * mutex () const noexcept
operator bool () const noexcept
shared_lock &amp; operator= (shared_lock &amp;&amp;__sl) noexcept
shared_lock &amp; operator= (shared_lock const &amp;)=delete
bool owns_lock () const noexcept
mutex_type * release () noexcept
void swap (shared_lock &amp;__u) noexcept
bool try_lock ()
template&lt;typename _Rep, typename _Period&gt; bool try_lock_for (const chrono::duration&lt; _Rep, _Period &gt; &amp;__rel_time)
template&lt;typename _Clock, typename _Duration&gt; bool try_lock_until (const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__abs_time)
void unlock ()</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Mutex&gt;</h3>
<p>class std::shared_lock&lt; _Mutex &gt;&quot;shared_lock</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
