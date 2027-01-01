---
title: "std::__future_base(3)"
name: "std-__future_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__future_base/"
description: "std::__future_base – Base class and enclosing scope."
---

<p>std::__future_base – Base class and enclosing scope.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;future&gt;</code></pre><p>Inherited by std::__basic_future&lt; _Res &amp; &gt;, std::__basic_future&lt; void &gt;, and std::__basic_future&lt; _Res &gt;.</p><h3>Classes</h3><p>struct _Result A result object that has storage for an object of type _Res. struct _Result&lt; _Res &amp; &gt; Partial specialization for reference types. struct _Result&lt; void &gt; Explicit specialization for void. struct _Result_alloc A result object that uses an allocator. struct _Result_base Base class for results.</p><h3>Public Types</h3><p>template&lt;typename _Res&gt; using _Ptr A unique_ptr for result objects. using _State_base</p><h3>Static Public Member Functions</h3><pre><code>template&lt;typename _Res, typename _Allocator&gt; static _Ptr&lt; _Result_alloc&lt; _Res, _Allocator &gt; &gt; _S_allocate_result (const _Allocator &amp;__a)
template&lt;typename _Res, typename _Tp&gt; static _Ptr&lt; _Result&lt; _Res &gt; &gt; _S_allocate_result (const std::allocator&lt; _Tp &gt; &amp;__a)
template&lt;typename _Res_ptr, typename _BoundFn&gt; static _Task_setter&lt; _Res_ptr, _BoundFn &gt; _S_task_setter (_Res_ptr &amp;__ptr, _BoundFn &amp;__call)</code></pre><h2>Detailed Description</h2>
<p>Base class and enclosing scope.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Res&gt; using <b>std::__future_base::_Ptr</b></h3>
<p>A unique_ptr for result objects.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
