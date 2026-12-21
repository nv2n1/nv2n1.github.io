---

title: "memset(3)"
name: "memset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memset/"
description: "memset – memory set"
---

<p>memset – memory set</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
void *memset(size_t n;
             void a[n], int c, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>memset</b>() function fills the first <i>n</i> bytes of the memory area pointed to by <i>a</i> with the constant byte <i>c</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>memset</b>() function returns a pointer to the memory area <i>a</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memset ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>If the compiler deduces that the operation is unnecessary, it may totally or partially remove the call. To ensure the setting happens regardless of optimizations, use <b>memset_explicit</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-bzero/">bzero</a></b>(3), <b><a href="/docs/linux/man/3-swab/">swab</a></b>(3), <b><a href="/docs/linux/man/3-wmemset/">wmemset</a></b>(3)</p>
