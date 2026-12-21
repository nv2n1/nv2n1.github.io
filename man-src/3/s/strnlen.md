---
title: "strnlen(3)"
name: "strnlen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strnlen/"
description: "strnlen – nonstring length"
---

<p>strnlen – nonstring length</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
size_t strnlen(const char strn[], size_t n);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strnlen():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>This function determines the length of the character sequence contained in the array pointed to by <i>strn</i>.</p>
<p>If <i>strn</i> contains a string, the array can have less than <i>n</i> elements.</p>
<p>It is equivalent to</p>

<pre>(memchr(strn, '\0', n) ?: strn + n) - strn
</pre><h2>RETURN VALUE</h2>
<p>The <b>strnlen</b>() function returns the number of nonnull characters in <i>strn</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strnlen ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2008.</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head)</p>
