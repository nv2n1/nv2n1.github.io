---
title: "va_list(3)"
name: "va_list"
section: "3"
letter: "v"
url: "/docs/linux/man/3-va_list/"
description: "va_list – variable argument list"
---

<p>va_list – variable argument list</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdarg.h&gt;
typedef /* ... */  va_list;</code></pre><h2>DESCRIPTION</h2>
<p>Used by functions with a varying number of arguments of varying types. The function must declare an object of type <i>va_list</i> which is used by the macros <b><a href="/docs/linux/man/3-va_start/">va_start</a></b>(3), <b><a href="/docs/linux/man/3-va_arg/">va_arg</a></b>(3), <b><a href="/docs/linux/man/3-va_copy/">va_copy</a></b>(3), and <b><a href="/docs/linux/man/3-va_end/">va_end</a></b>(3) to traverse the list of arguments.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C89, SUSv1, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The following headers also provide <i>va_list</i>: <i>&lt;stdio.h&gt;</i> and <i>&lt;wchar.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-va_start/">va_start</a></b>(3), <b><a href="/docs/linux/man/3-va_arg/">va_arg</a></b>(3), <b><a href="/docs/linux/man/3-va_copy/">va_copy</a></b>(3), <b><a href="/docs/linux/man/3-va_end/">va_end</a></b>(3)</p>
