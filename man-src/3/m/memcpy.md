---

title: "memcpy(3)"
name: "memcpy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcpy/"
description: "memcpy – memory copy"
---

<p>memcpy – memory copy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
void *memcpy(size_t n;
             void dest[restrict n], const void src[restrict n],
             size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>memcpy</b>() function copies <i>n</i> bytes from memory area <i>src</i> to memory area <i>dest</i>. The memory areas must not overlap. Use <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3) if the memory areas do overlap.</p> <h2>RETURN VALUE</h2>
<p>The <b>memcpy</b>() function returns a pointer to <i>dest</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memcpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>Failure to observe the requirement that the memory areas do not overlap has been the source of significant bugs. (POSIX and the C standards are explicit that employing <b>memcpy</b>() with overlapping areas produces undefined behavior.) Most notably, in glibc 2.13 a performance optimization of <b>memcpy</b>() on some platforms (including x86-64) included changing the order in which bytes were copied from <i>src</i> to <i>dest</i>.</p>
<p>This change revealed breakages in a number of applications that performed copying with overlapping areas. Under the previous implementation, the order in which the bytes were copied had fortuitously hidden the bug, which was revealed when the copying order was reversed. In glibc 2.14, a versioned symbol was added so that old binaries (i.e., those linked against glibc versions earlier than 2.14) employed a <b>memcpy</b>() implementation that safely handles the overlapping buffers case (by providing an &quot;older&quot; <b>memcpy</b>() implementation that was aliased to <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3)).</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3), <b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3), <b><a href="/docs/linux/man/3-wmemcpy/">wmemcpy</a></b>(3)</p>
