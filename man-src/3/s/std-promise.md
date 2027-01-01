---
title: "std::promise(3)"
name: "std-promise"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-promise/"
description: "std::promise< _Res > – Primary template for promise."
---

<p>std::promise&lt; _Res &gt; – Primary template for promise.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;future&gt;</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _Allocator&gt; promise (allocator_arg_t, const _Allocator &amp;, promise &amp;&amp;__rhs) template&lt;typename _Allocator&gt; promise (allocator_arg_t, const _Allocator &amp;__a) promise (const promise &amp;)=delete promise (promise &amp;&amp;__rhs) noexcept future&lt; _Res &gt; get_future () promise &amp; operator= (const promise &amp;)=delete promise &amp; operator= (promise &amp;&amp;__rhs) noexcept void set_exception (exception_ptr __p) void set_exception_at_thread_exit (exception_ptr __p) void set_value (_Res &amp;&amp;__r) void set_value (const _Res &amp;__r) void set_value_at_thread_exit (_Res &amp;&amp;__r) void set_value_at_thread_exit (const _Res &amp;__r) void swap (promise &amp;__rhs) noexcept</p><h3>Friends</h3><p>template&lt;typename, typename&gt; struct _State::_Setter</p><h2>Detailed Description</h2> <h3>template&lt;typename _Res&gt;</h3>
<p>class std::promise&lt; _Res &gt;&quot;Primary template for promise.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
