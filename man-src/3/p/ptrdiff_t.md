---
title: "ptrdiff_t(3)"
name: "ptrdiff_t"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ptrdiff_t/"
description: "ptrdiff_t – count of elements or array index"
---

<p>ptrdiff_t – count of elements or array index</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
typedef /* ... */  ptrdiff_t;</code></pre><h2>DESCRIPTION</h2>
<p>Used for a count of elements, or an array index. It is the result of subtracting two pointers. It is a signed integer type capable of storing values in the range [<b>PTRDIFF_MIN</b>, <b>PTRDIFF_MAX</b>].</p>
<p>The length modifier for <i>ptrdiff_t</i> for the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and the <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) families of functions is <b>t</b>, resulting commonly in <b>%td</b> or <b>%ti</b> for printing <i>ptrdiff_t</i> values.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C89, SUSv1, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-size_t/">size_t</a></b>(3type)</p>
