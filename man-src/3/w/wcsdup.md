---
title: "wcsdup(3)"
name: "wcsdup"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcsdup/"
description: "wcsdup – duplicate a wide-character string"
---

<p>wcsdup – duplicate a wide-character string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wcsdup(const wchar_t *s);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>wcsdup():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcsdup</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3) function. It allocates and returns a new wide-character string whose initial contents is a duplicate of the wide-character string pointed to by <i>s</i>.</p>
<p>Memory for the new wide-character string is obtained with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and should be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>wcsdup</b>() returns a pointer to the new wide-character string. On error, it returns NULL, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory available to allocate duplicate string.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcsdup ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>libc5, glibc 2.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3), <b><a href="/docs/linux/man/3-wcscpy/">wcscpy</a></b>(3)</p>
