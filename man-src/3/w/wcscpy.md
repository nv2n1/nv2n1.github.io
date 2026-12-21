---
title: "wcscpy(3)"
name: "wcscpy"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcscpy/"
description: "wcscpy – copy a wide-character string"
---

<p>wcscpy – copy a wide-character string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wcscpy(wchar_t *restrict dest, const wchar_t *restrict src);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcscpy</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3) function. It copies the wide-character string pointed to by <i>src</i>, including the terminating null wide character (L'\0'), to the array pointed to by <i>dest</i>.</p>
<p>The strings may not overlap.</p>
<p>The programmer must ensure that there is room for at least <i>wcslen(src)+1</i> wide characters at <i>dest</i>.</p> <h2>RETURN VALUE</h2>
<p><b>wcscpy</b>() returns <i>dest</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcscpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3), <b><a href="/docs/linux/man/3-wcpcpy/">wcpcpy</a></b>(3), <b><a href="/docs/linux/man/3-wcscat/">wcscat</a></b>(3), <b><a href="/docs/linux/man/3-wcsdup/">wcsdup</a></b>(3), <b><a href="/docs/linux/man/3-wmemcpy/">wmemcpy</a></b>(3)</p>
