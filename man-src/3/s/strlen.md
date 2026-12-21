---
title: "strlen(3)"
name: "strlen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strlen/"
description: "strlen – string length"
---

<p>strlen – string length</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
size_t strlen(const char *s);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strlen</b>() function calculates the length of the string pointed to by <i>s</i>, excluding the terminating null byte ('\0').</p>
<p>It is equivalent to</p>

<pre>strnul(s) - s
</pre><h2>RETURN VALUE</h2>
<p>The <b>strlen</b>() function returns the number of bytes in the string pointed to by <i>s</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strlen ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b>strnul</b>(3), <b><a href="/docs/linux/man/3-wcslen/">wcslen</a></b>(3)</p>
