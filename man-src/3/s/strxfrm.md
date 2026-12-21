---
title: "strxfrm(3)"
name: "strxfrm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strxfrm/"
description: "strxfrm – string transform"
---

<p>strxfrm – string transform</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
size_t strxfrm(size_t size;
               char dest[restrict size], const char src[restrict size],
               size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strxfrm</b>() function transforms the <i>src</i> string into a form such that the result of <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3) on two strings that have been transformed with <b>strxfrm</b>() is the same as the result of <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3) on the two strings before their transformation. The first <i>size</i> bytes of the transformed string are placed in <i>dest</i>. The transformation is based on the program's current locale for category <b>LC_COLLATE</b>. (See <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3)).</p> <h2>RETURN VALUE</h2>
<p>The <b>strxfrm</b>() function returns the number of bytes required to store the transformed string in <i>dest</i> excluding the terminating null byte ('\0'). If the value returned is <i>size</i> or more, the contents of <i>dest</i> are indeterminate.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strxfrm ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3), <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3)</p>
