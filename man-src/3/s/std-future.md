---
title: "std::future(3)"
name: "std-future"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-future/"
description: "std::future< _Res > – Primary template for future."
---

<p>std::future&lt; _Res &gt; – Primary template for future.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;future&gt;</code></pre><p>Inherits std::__basic_future&lt; _Res &gt;.</p><h3>Public Types</h3><p>template&lt;typename _Res&gt; using _Ptr A unique_ptr for result objects. using _State_base</p><h3>Public Member Functions</h3><p>future (const future &amp;)=delete future (future &amp;&amp;__uf) noexcept Move constructor. _Res get () Retrieving the value. future &amp; operator= (const future &amp;)=delete future &amp; operator= (future &amp;&amp;__fut) noexcept shared_future&lt; _Res &gt; share () noexcept bool valid () const noexcept void wait () const template&lt;typename _Rep, typename _Period&gt; future_status wait_for (const chrono::duration&lt; _Rep, _Period &gt; &amp;__rel) const template&lt;typename _Clock, typename _Duration&gt; future_status wait_until (const chrono::time_point&lt; _Clock, _Duration &gt; &amp;__abs) const</p><h3>Static Public Member Functions</h3><pre><code>template&lt;typename _Res, typename _Allocator&gt; static _Ptr&lt; _Result_alloc&lt; _Res, _Allocator &gt; &gt; _S_allocate_result (const _Allocator &amp;__a)
template&lt;typename _Res, typename _Tp&gt; static _Ptr&lt; _Result&lt; _Res &gt; &gt; _S_allocate_result (const std::allocator&lt; _Tp &gt; &amp;__a)
template&lt;typename _Res_ptr, typename _BoundFn&gt; static _Task_setter&lt; _Res_ptr, _BoundFn &gt; _S_task_setter (_Res_ptr &amp;__ptr, _BoundFn &amp;__call)</code></pre><h3>Protected Types</h3><pre><code>typedef __future_base::_Result&lt; _Res &gt; &amp; __result_type</code></pre><h3>Protected Member Functions</h3><p>__result_type _M_get_result () const Wait for the state to be ready and rethrow any stored exception. void _M_swap (__basic_future &amp;__that) noexcept</p><h3>Friends</h3><p>template&lt;typename _Fn, typename... _Args&gt; future&lt; __async_result_of&lt; _Fn, _Args... &gt; &gt; async (launch, _Fn &amp;&amp;, _Args &amp;&amp;...) template&lt;typename&gt; class packaged_task class promise&lt; _Res &gt;</p><h2>Detailed Description</h2> <h3>template&lt;typename _Res&gt;</h3>
<p>class std::future&lt; _Res &gt;&quot;Primary template for future.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Res&gt; using <b>std::__future_base::_Ptr</b> [inherited]</h3>
<p>A unique_ptr for result objects.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Res&gt; <b>std::future</b>&lt; _Res &gt;::future (future&lt; _Res &gt; &amp;&amp; __uf) [inline], [noexcept]</h3>
<p>Move constructor.</p>
<p>References <b>std::move()</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Res&gt; __result_type <b>std::__basic_future</b>&lt; _Res &gt;::_M_get_result () const [inline], [protected], [inherited]</h3>
<p>Wait for the state to be ready and rethrow any stored exception.</p>
<p>Referenced by <b>std::future&lt; _Res &gt;::get()</b>, <b>std::future&lt; _Res &amp; &gt;::get()</b>, <b>std::future&lt; void &gt;::get()</b>, <b>std::shared_future&lt; _Res &gt;::get()</b>, and <b>std::shared_future&lt; _Res &amp; &gt;::get()</b>.</p> <h3>template&lt;typename _Res&gt; _Res <b>std::future</b>&lt; _Res &gt;::get () [inline]</h3>
<p>Retrieving the value.</p>
<p>References <b>std::__basic_future&lt; _Res &gt;::_M_get_result()</b>, and <b>std::move()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
