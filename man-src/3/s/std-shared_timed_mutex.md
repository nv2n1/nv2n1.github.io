---
title: "std::shared_timed_mutex(3)"
name: "std-shared_timed_mutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-shared_timed_mutex/"
description: "std::shared_timed_mutex – The standard shared timed mutex type."
---

<p>std::shared_timed_mutex – The standard shared timed mutex type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shared_mutex&gt;</code></pre><h3>Public Member Functions</h3><pre><code>shared_timed_mutex (const shared_timed_mutex &amp;)=delete
void lock ()
void lock_shared ()
shared_timed_mutex &amp; operator= (const shared_timed_mutex &amp;)=delete
bool try_lock ()
template&lt;typename _Rep, typename _Period&gt; bool try_lock_for (const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime)
bool try_lock_shared ()
template&lt;typename _Rep, typename _Period&gt; bool try_lock_shared_for (const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime)
template&lt;typename _Clock, typename _Duration&gt; bool try_lock_shared_until (const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__abs_time)
template&lt;typename _Clock, typename _Duration&gt; bool try_lock_until (const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__abs_time)
void unlock ()
void unlock_shared ()</code></pre><h2>Detailed Description</h2>
<p>The standard shared timed mutex type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
