---
title: "std::condition_variable(3)"
name: "std-condition_variable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-condition_variable/"
description: "std::condition_variable – condition_variable"
---

<p>std::condition_variable – condition_variable</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;condition_variable&gt;</code></pre><h3>Public Types</h3><pre><code>typedef __gthread_cond_t * native_handle_type</code></pre><h3>Public Member Functions</h3><pre><code>condition_variable (const condition_variable &amp;)=delete
native_handle_type native_handle ()
void notify_all () noexcept
void notify_one () noexcept
condition_variable &amp; operator= (const condition_variable &amp;)=delete
void wait (unique_lock&lt; mutex &gt; &amp;__lock) noexcept
template&lt;typename _Predicate&gt; void wait (unique_lock&lt; mutex &gt; &amp;__lock, _Predicate __p)
template&lt;typename _Rep, typename _Period&gt; cv_status wait_for (unique_lock&lt; mutex &gt; &amp;__lock, const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime)
template&lt;typename _Rep, typename _Period, typename _Predicate&gt; bool wait_for (unique_lock&lt; mutex &gt; &amp;__lock, const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime, _Predicate __p)
template&lt;typename _Clock, typename _Duration&gt; cv_status wait_until (unique_lock&lt; mutex &gt; &amp;__lock, const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__atime)
template&lt;typename _Clock, typename _Duration, typename _Predicate&gt; bool wait_until (unique_lock&lt; mutex &gt; &amp;__lock, const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__atime, _Predicate __p)
template&lt;typename _Duration&gt; cv_status wait_until (unique_lock&lt; mutex &gt; &amp;__lock, const chrono::time_point&lt; system_clock, _Duration &gt; &amp;__atime)</code></pre><h2>Detailed Description</h2>
<p>condition_variable</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
