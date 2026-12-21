---
title: "wcpcpy(3)"
name: "wcpcpy"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcpcpy/"
description: "wcpcpy – copy a wide-character string, returning a pointer to its end"
---

<p>wcpcpy – copy a wide-character string, returning a pointer to its end</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wcpcpy(wchar_t *restrict dest, const wchar_t *restrict src);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>wcpcpy():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcpcpy</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-stpcpy/">stpcpy</a></b>(3) function. It copies the wide-character string pointed to by <i>src</i>, including the terminating null wide character (L'\0'), to the array pointed to by <i>dest</i>.</p>
<p>The strings may not overlap.</p>
<p>The programmer must ensure that there is room for at least <i>wcslen(src)+1</i> wide characters at <i>dest</i>.</p> <h2>RETURN VALUE</h2>
<p><b>wcpcpy</b>() returns a pointer to the end of the wide-character string <i>dest</i>, that is, a pointer to the terminating null wide character.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcpcpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3), <b><a href="/docs/linux/man/3-wcscpy/">wcscpy</a></b>(3)</p>
