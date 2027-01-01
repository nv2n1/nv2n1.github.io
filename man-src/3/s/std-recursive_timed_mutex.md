---
title: "std::recursive_timed_mutex(3)"
name: "std-recursive_timed_mutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-recursive_timed_mutex/"
description: "std::recursive_timed_mutex – recursive_timed_mutex"
---

<p>std::recursive_timed_mutex – recursive_timed_mutex</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mutex&gt;</code></pre><h3>Public Member Functions</h3><pre><code>recursive_timed_mutex (const recursive_timed_mutex &amp;)=delete
void lock ()
recursive_timed_mutex &amp; operator= (const recursive_timed_mutex &amp;)=delete
bool try_lock ()
template&lt;typename _Rep, typename _Period&gt; bool try_lock_for (const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime)
template&lt;typename _Clock, typename _Duration&gt; bool try_lock_until (const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__atime)
void unlock ()</code></pre><h2>Detailed Description</h2>
<p>recursive_timed_mutex</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
