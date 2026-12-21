---
title: "strdup(3)"
name: "strdup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strdup/"
description: "strdup – string duplicate"
---

<p>strdup – string duplicate</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strdup(const char *s);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strdup():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strdup</b>() function returns a pointer to a new string which is a duplicate of the string <i>s</i>. Memory for the new string is obtained with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and can be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, the <b>strdup</b>() function returns a pointer to the duplicated string. It returns NULL if insufficient memory was available, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strdup ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>SVr4, 4.3BSD-Reno, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strdupa/">strdupa</a></b>(3), <b><a href="/docs/linux/man/3-wcsdup/">wcsdup</a></b>(3)</p>
