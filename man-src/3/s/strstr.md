---
title: "strstr(3)"
name: "strstr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strstr/"
description: "strstr – string search substring"
---

<p>strstr – string search substring</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strstr(const char *haystack, const char *needle);</code></pre><h2>DESCRIPTION</h2>
<p><b>strstr</b>() finds the first occurrence of the substring <i>needle</i> in the string <i>haystack</i>.</p>
<p>The terminating null bytes ('\0') are not compared.</p>
<p>It is equivalent to</p>

<pre>memmem(haystack, strlen(haystack), needle, strlen(needle))
</pre><h2>RETURN VALUE</h2>
<p><b><a href="/docs/linux/man/3-strstr/">strstr</a></b>(3) returns a pointer to the beginning of the located substring, or NULL if the substring is not found.</p>
<p>If <i>needle</i> is the empty string, the return value is always <i>haystack</i> itself.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strstr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strcasestr/">strcasestr</a></b>(3), <b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strpbrk/">strpbrk</a></b>(3), <b><a href="/docs/linux/man/3-strsep/">strsep</a></b>(3), <b><a href="/docs/linux/man/3-strspn/">strspn</a></b>(3), <b><a href="/docs/linux/man/3-wcsstr/">wcsstr</a></b>(3)</p>
