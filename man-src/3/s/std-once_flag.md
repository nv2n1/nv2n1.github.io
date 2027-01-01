---
title: "std::once_flag(3)"
name: "std-once_flag"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-once_flag/"
description: "std::once_flag – Flag type used by std::call_once."
---

<p>std::once_flag – Flag type used by std::call_once.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mutex&gt;</code></pre><h3>Public Member Functions</h3><p>once_flag (const once_flag &amp;)=delete Deleted copy constructor. once_flag &amp; operator= (const once_flag &amp;)=delete Deleted assignment operator.</p><h3>Friends</h3><p>template&lt;typename _Callable, typename... _Args&gt; void call_once (once_flag &amp;__once, _Callable &amp;&amp;__f, _Args &amp;&amp;... __args) Invoke a callable and synchronize with other calls using the same flag.</p><h2>Detailed Description</h2>
<p>Flag type used by std::call_once.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::once_flag::once_flag (const once_flag &amp; ) [delete]</h3>
<p>Deleted copy constructor.</p> <h2>Member Function Documentation</h2> <h3>once_flag &amp; std::once_flag::operator= (const once_flag &amp; ) [delete]</h3>
<p>Deleted assignment operator.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _Callable, typename... _Args&gt; void call_once (once_flag &amp; __once, _Callable &amp;&amp; __f, _Args &amp;&amp;... __args) [friend]</h3>
<p>Invoke a callable and synchronize with other calls using the same flag.</p>
<p>References <b>std::__invoke()</b>, and <b>std::forward()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
