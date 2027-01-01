---
title: "std::this_thread(3)"
name: "std-this_thread"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-this_thread/"
description: "std::this_thread – ISO C++ 2011 namespace for interacting with the current thread."
---

<p>std::this_thread – ISO C++ 2011 namespace for interacting with the current thread.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>thread::id get_id () noexcept this_thread::get_id template&lt;typename _Rep, typename _Period&gt; void sleep_for (const chrono::duration&lt; _Rep, _Period &gt; &amp;__rtime) this_thread::sleep_for template&lt;typename _Clock, typename _Duration&gt; void sleep_until (const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__atime) this_thread::sleep_until void yield () noexcept this_thread::yield</p><h2>Detailed Description</h2>
<p>ISO C++ 2011 namespace for interacting with the current thread.</p>
<p>C++11 30.3.2 [thread.thread.this] Namespace this_thread.</p> <h2>Function Documentation</h2> <h3><b>thread::id</b> std::this_thread::get_id () [inline], [noexcept]</h3>
<p>this_thread::get_id</p> <h3>template&lt;typename _Rep, typename _Period&gt; void std::this_thread::sleep_for (const <b>chrono::duration</b>&lt; _Rep, _Period &gt; &amp; __rtime) [inline]</h3>
<p>this_thread::sleep_for</p>
<p>References <b>std::chrono::duration_cast()</b>.</p>
<p>Referenced by <b>sleep_until()</b>.</p> <h3>template&lt;typename _Clock, typename _Duration&gt; void std::this_thread::sleep_until (const <b>chrono::time_point</b>&lt; _Clock, _Duration &gt; &amp; __atime) [inline]</h3>
<p>this_thread::sleep_until</p>
<p>References <b>sleep_for()</b>.</p> <h3>void std::this_thread::yield () [inline], [noexcept]</h3>
<p>this_thread::yield</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
