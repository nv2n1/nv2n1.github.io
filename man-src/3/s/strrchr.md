---
title: "strrchr(3)"
name: "strrchr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strrchr/"
description: "strrchr – string rear-search character"
---

<p>strrchr – string rear-search character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strrchr(const char *s, int c);</code></pre><h2>DESCRIPTION</h2>
<p><b>strrchr</b>() returns a pointer to the last occurrence of the character <i>c</i> in the string <i>s</i>.</p>
<p>It is equivalent to</p>

<pre>memrchr(s, c, strlen(s) + 1)
</pre><h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strrchr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3), <b><a href="/docs/linux/man/3-wcsrchr/">wcsrchr</a></b>(3)</p>
