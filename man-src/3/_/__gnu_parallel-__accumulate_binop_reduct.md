---
title: "__gnu_parallel::__accumulate_binop_reduct(3)"
name: "__gnu_parallel-__accumulate_binop_reduct"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__accumulate_binop_reduct/"
description: "__gnu_parallel::__accumulate_binop_reduct< _BinOp > – General reduction, using a binary operator."
---

<p>__gnu_parallel::__accumulate_binop_reduct&lt; _BinOp &gt; – General reduction, using a binary operator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;for_each_selectors.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>__accumulate_binop_reduct (_BinOp &amp;__b)
template&lt;typename _Result, typename _Addend&gt; _Result operator() (const _Result &amp;__x, const _Addend &amp;__y)</code></pre><h3>Public Attributes</h3><p>_BinOp &amp; __binop</p><h2>Detailed Description</h2> <h3>template&lt;typename _BinOp&gt;</h3>
<p>struct __gnu_parallel::__accumulate_binop_reduct&lt; _BinOp &gt;&quot;General reduction, using a binary operator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
