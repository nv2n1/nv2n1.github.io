---
title: "std::rel_ops(3)"
name: "std-rel_ops"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-rel_ops/"
description: "std::rel_ops – The generated relational operators are sequestered here."
---

<p>std::rel_ops – The generated relational operators are sequestered here.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>template&lt;class _Tp&gt; bool operator!= (const _Tp &amp;__x, const _Tp &amp;__y) Defines != for arbitrary types, in terms of ==. template&lt;class _Tp&gt; bool operator&lt;= (const _Tp &amp;__x, const _Tp &amp;__y) Defines &lt;= for arbitrary types, in terms of &lt;. template&lt;class _Tp&gt; bool operator&gt; (const _Tp &amp;__x, const _Tp &amp;__y) Defines &gt; for arbitrary types, in terms of &lt;. template&lt;class _Tp&gt; bool operator&gt;= (const _Tp &amp;__x, const _Tp &amp;__y) Defines &gt;= for arbitrary types, in terms of &lt;.</p><h2>Detailed Description</h2>
<p>The generated relational operators are sequestered here.</p> <h2>Function Documentation</h2> <h3>template&lt;class _Tp&gt; bool std::rel_ops::operator!= (const _Tp &amp; __x, const _Tp &amp; __y) [inline]</h3>
<p>Defines != for arbitrary types, in terms of ==.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A thing.
<br/>
<i>__y</i> Another thing.</p>
<p><b>Returns</b></p>
<p>__x != __y</p>
<p>This function uses == to determine its result.</p> <h3>template&lt;class _Tp&gt; bool std::rel_ops::operator&lt;= (const _Tp &amp; __x, const _Tp &amp; __y) [inline]</h3>
<p>Defines &lt;= for arbitrary types, in terms of &lt;.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A thing.
<br/>
<i>__y</i> Another thing.</p>
<p><b>Returns</b></p>
<p>__x &lt;= __y</p>
<p>This function uses &lt; to determine its result.</p> <h3>template&lt;class _Tp&gt; bool std::rel_ops::operator&gt; (const _Tp &amp; __x, const _Tp &amp; __y) [inline]</h3>
<p>Defines &gt; for arbitrary types, in terms of &lt;.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A thing.
<br/>
<i>__y</i> Another thing.</p>
<p><b>Returns</b></p>
<p>__x &gt; __y</p>
<p>This function uses &lt; to determine its result.</p> <h3>template&lt;class _Tp&gt; bool std::rel_ops::operator&gt;= (const _Tp &amp; __x, const _Tp &amp; __y) [inline]</h3>
<p>Defines &gt;= for arbitrary types, in terms of &lt;.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A thing.
<br/>
<i>__y</i> Another thing.</p>
<p><b>Returns</b></p>
<p>__x &gt;= __y</p>
<p>This function uses &lt; to determine its result.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
