---

title: "bzero(3)"
name: "bzero"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bzero/"
description: "bzero – byte-array zero"
---

<p>bzero – byte-array zero</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;strings.h&gt;  // see memory.h(3head)
void bzero(size_t n;
           void a[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>This function writes zeros ('\0') to the memory starting at the location pointed to by <i>a</i>.</p>
<p>It is equivalent to</p>

<pre>memset(a, '\0', n)
</pre><h2>RETURN VALUE</h2>
<p>None.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>bzero ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD.</p>
<p>Marked as LEGACY in POSIX.1-2001. Removed in POSIX.1-2008.</p> <h2>CAVEATS</h2>
<p>If the compiler deduces that the operation is unnecessary, it may totally or partially remove the call. To ensure the zeroing happens regardless of optimizations, use <b><a href="/docs/linux/man/3-explicit_bzero/">explicit_bzero</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bstring/">bstring</a></b>(3), <b>memory.h</b>(3head), <b>explicit_zero</b>(3), <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3)</p>
