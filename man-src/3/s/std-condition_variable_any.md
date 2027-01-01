---
title: "std::::condition_variable_any(3)"
name: "std-condition_variable_any"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-condition_variable_any/"
description: "std::condition_variable_any – condition_variable_any"
---

<p>std::condition_variable_any – condition_variable_any</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;condition_variable&gt;</code></pre><h3>Public Member Functions</h3><pre><code>condition_variable_any (const condition_variable_any &amp;)=delete
void notify_all () noexcept
void notify_one () noexcept
condition_variable_any &amp; operator= (const condition_variable_any &amp;)=delete
template&lt;typename _Lock&gt; void wait (_Lock &amp;__lock)
template&lt;typename _Lock, typename _Predicate&gt; void wait (_Lock &amp;__lock, _Predicate __p)
template&lt;typename _Lock, typename _Rep, typename _Period&gt; cv_status wait_for (_Lock &amp;__lock, const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime)
template&lt;typename _Lock, typename _Rep, typename _Period, typename _Predicate&gt; bool wait_for (_Lock &amp;__lock, const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime, _Predicate __p)
template&lt;typename _Lock, typename _Clock, typename _Duration&gt; cv_status wait_until (_Lock &amp;__lock, const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__atime)
template&lt;typename _Lock, typename _Clock, typename _Duration, typename _Predicate&gt; bool wait_until (_Lock &amp;__lock, const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__atime, _Predicate __p)</code></pre><h2>Detailed Description</h2>
<p>condition_variable_any</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
