---
title: "strndup(3)"
name: "strndup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strndup/"
description: "strndup – nonstring duplicate-into-string"
---

<p>strndup – nonstring duplicate-into-string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
char *strndup(size_t n;
              const char strn[n], size_t n);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strndup():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>This function duplicates at most <i>n</i> nonnull characters from the array pointed to by <i>strn</i>, followed by a null character, into new memory obtained with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, the <b>strndup</b>() function returns a pointer to the duplicated string. It returns NULL if insufficient memory was available, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strndup ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2008.</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-strndupa/">strndupa</a></b>(3)</p>
