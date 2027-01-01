---
title: "std::thread_id(3)"
name: "std-thread_id"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-thread_id/"
description: "std::thread::id – thread::id"
---

<p>std::thread::id – thread::id</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;std_thread.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>id (native_handle_type __id)</code></pre><h3>Friends</h3><p>struct hash&lt; id &gt; bool operator&lt; (thread::id __x, thread::id __y) template&lt;class _CharT, class _Traits&gt; basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (basic_ostream&lt; _CharT, _Traits &gt; &amp;__out, thread::id __id) bool operator== (thread::id __x, thread::id __y) class thread</p><h2>Detailed Description</h2>
<p>thread::id</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
