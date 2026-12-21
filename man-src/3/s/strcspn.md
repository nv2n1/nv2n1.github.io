---
title: "strcspn(3)"
name: "strcspn"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strcspn/"
description: "strspn, strcspn – string [complementary] span"
---

<p>strspn, strcspn – string [complementary] span</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
size_t strspn(const char *s, const char *accept);
size_t strcspn(const char *s, const char *reject);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>strspn</b>()</dt> 
<dd>The <b>strspn</b>() function calculates the length (in bytes) of the initial segment of <i>s</i> which consists entirely of bytes in <i>accept</i>.</dd> 
<dt><b>strcspn</b>()</dt> 
<dd>The <b>strcspn</b>() function calculates the length of the initial segment of <i>s</i> which consists entirely of bytes not in <i>reject</i>.</dd>
<dd>It is equivalent to</dd> 
 
<dd><pre>(strpbrk(s, reject) ?: strnul(s)) - s
    </pre> </dd></dl> <h2>RETURN VALUE</h2>
<p>The <b>strspn</b>() function returns the number of bytes in the initial segment of <i>s</i> which consist only of bytes from <i>accept</i>.</p>
<p>The <b>strcspn</b>() function returns the number of bytes in the initial segment of <i>s</i> which are not in the string <i>reject</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strspn (), strcspn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strpbrk/">strpbrk</a></b>(3), <b><a href="/docs/linux/man/3-strsep/">strsep</a></b>(3), <b><a href="/docs/linux/man/3-wcsspn/">wcsspn</a></b>(3)</p>
