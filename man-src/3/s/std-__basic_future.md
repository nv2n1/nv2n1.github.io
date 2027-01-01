---
title: "std::__basic_future(3)"
name: "std-__basic_future"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__basic_future/"
description: "std::__basic_future< _Res > – Common implementation for future and shared_future."
---

<p>std::__basic_future&lt; _Res &gt; – Common implementation for future and shared_future.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;future&gt;</code></pre><p>Inherits std::__future_base.</p><p>Inherited by std::future&lt; _Res &amp; &gt;, std::shared_future&lt; _Res &amp; &gt;, std::future&lt; _Res &gt;, and std::shared_future&lt; _Res &gt;.</p><h3>Public Types</h3><p>template&lt;typename _Res&gt; using _Ptr A unique_ptr for result objects. using _State_base</p><h3>Public Member Functions</h3><p>__basic_future (const __basic_future &amp;)=delete __basic_future &amp; operator= (const __basic_future &amp;)=delete bool valid () const noexcept void wait () const template&lt;typename _Rep, typename _Period&gt; future_status wait_for (const chrono::duration&lt; _Rep, _Period &gt; &amp;__rel) const template&lt;typename _Clock, typename _Duration&gt; future_status wait_until (const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__abs) const</p><h3>Static Public Member Functions</h3><pre><code>template&lt;typename _Res, typename _Allocator&gt; static _Ptr&lt; _Result_alloc&lt; _Res, _Allocator &gt; &gt; _S_allocate_result (const _Allocator &amp;__a)
template&lt;typename _Res, typename _Tp&gt; static _Ptr&lt; _Result&lt; _Res &gt; &gt; _S_allocate_result (const std::allocator&lt; _Tp &gt; &amp;__a)
template&lt;typename _Res_ptr, typename _BoundFn&gt; static _Task_setter&lt; _Res_ptr, _BoundFn &gt; _S_task_setter (_Res_ptr &amp;__ptr, _BoundFn &amp;__call)</code></pre><h3>Protected Types</h3><pre><code>typedef __future_base::_Result&lt; _Res &gt; &amp; __result_type
typedef shared_ptr&lt; _State_base &gt; __state_type</code></pre><h3>Protected Member Functions</h3><p>__basic_future (const __state_type &amp;__state) __basic_future (const shared_future&lt; _Res &gt; &amp;) noexcept __basic_future (future&lt; _Res &gt; &amp;&amp;) noexcept __basic_future (shared_future&lt; _Res &gt; &amp;&amp;) noexcept __result_type _M_get_result () const Wait for the state to be ready and rethrow any stored exception. void _M_swap (__basic_future &amp;__that) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Res&gt;</h3>
<p>class std::__basic_future&lt; _Res &gt;&quot;Common implementation for future and shared_future.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Res&gt; using <b>std::__future_base::_Ptr</b> [inherited]</h3>
<p>A unique_ptr for result objects.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Res&gt; __result_type <b>std::__basic_future</b>&lt; _Res &gt;::_M_get_result () const [inline], [protected]</h3>
<p>Wait for the state to be ready and rethrow any stored exception.</p>
<p>Referenced by <b>std::future&lt; _Res &gt;::get()</b>, <b>std::future&lt; _Res &amp; &gt;::get()</b>, <b>std::future&lt; void &gt;::get()</b>, <b>std::shared_future&lt; _Res &gt;::get()</b>, and <b>std::shared_future&lt; _Res &amp; &gt;::get()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
