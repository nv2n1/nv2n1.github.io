---
title: "std::__future_base__Result_base(3)"
name: "std-__future_base__result_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__future_base__result_base/"
description: "std::__future_base::_Result_base – Base class for results."
---

<p>std::__future_base::_Result_base – Base class for results.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;future&gt;</code></pre><p>Inherited by std::__future_base::_Result&lt; _Res &gt; &amp;, std::__future_base::_Result&lt; _Res &amp; &gt;, std::__future_base::_Result&lt; void &gt;, std::__future_base::_Result&lt; _Res &gt;, std::__future_base::_Result&lt; _Res &amp; &gt;, and std::__future_base::_Result&lt; void &gt;.</p><h3>Public Member Functions</h3><p>_Result_base (const _Result_base &amp;)=delete virtual void _M_destroy ()=0 _Result_base &amp; operator= (const _Result_base &amp;)=delete</p><h3>Public Attributes</h3><p>exception_ptr _M_error</p><h2>Detailed Description</h2>
<p>Base class for results.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
