---
title: "std::thread(3)"
name: "std-thread"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-thread/"
description: "std::thread – thread"
---

<p>std::thread – thread</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;std_thread.h&gt;</code></pre><h3>Classes</h3><p>class id thread::id</p><h3>Public Types</h3><p>template&lt;typename... _Tp&gt; using _Call_wrapper using _State_ptr using native_handle_type</p><h3>Public Member Functions</h3><p>template&lt;typename _Callable, typename... _Args, typename = _Require&lt;__not_same&lt;_Callable&gt;&gt;&gt; thread (_Callable &amp;&amp;__f, _Args &amp;&amp;... __args) thread (const thread &amp;)=delete thread (thread &amp;&amp;__t) noexcept void detach () id get_id () const noexcept void join () bool joinable () const noexcept native_handle_type native_handle () thread &amp; operator= (const thread &amp;)=delete thread &amp; operator= (thread &amp;&amp;__t) noexcept void swap (thread &amp;__t) noexcept</p><h3>Static Public Member Functions</h3><p>static unsigned int hardware_concurrency () noexcept</p><h2>Detailed Description</h2>
<p>thread</p> <h2>Member Function Documentation</h2> <h3>native_handle_type std::thread::native_handle () [inline]</h3>
<p><b>Precondition</b></p>
<p>thread is joinable</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
