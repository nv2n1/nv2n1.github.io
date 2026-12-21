---
title: "_Countof(3)"
name: "_countof"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_countof/"
description: "countof, _Countof – count the number of elements in an array"
---

<p>countof, _Countof – count the number of elements in an array</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdcountof.h&gt;
size_t countof(array);</code></pre><h2>DESCRIPTION</h2>
<p>This operator counts the number of elements in an array.</p>
<p>If the operand is not an array, it produces a compilation error.</p>
<p>There's a keyword, <b>_Countof</b>(), that behaves identically, and can be used without including <i>&lt;stdcountof.h&gt;</i>.</p> <h2>RETURN VALUE</h2>
<p>The number of elements in the array.</p> <h2>STANDARDS</h2>
<p>C2y.</p> <h2>HISTORY</h2>
<p>gcc 16, clang 21, gnulib 202507.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-operator/">operator</a></b>(7)</p>
