---
title: "wcpncpy(3)"
name: "wcpncpy"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcpncpy/"
description: "wcpncpy – copy a fixed-size string of wide characters, returning a pointer to its end"
---

<p>wcpncpy – copy a fixed-size string of wide characters, returning a pointer to its end</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wchar_t *wcpncpy(size_t n;
                 wchar_t dest[restrict n],
                 const wchar_t *restrict src,
                 size_t n);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>wcpncpy():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wcpncpy</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3) function. It copies at most <i>n</i> wide characters from the wide-character string pointed to by <i>src</i>, including the terminating null wide (L'\0'), to the array pointed to by <i>dest</i>. Exactly <i>n</i> wide characters are written at <i>dest</i>. If the length <i>wcslen(src)</i> is smaller than <i>n</i>, the remaining wide characters in the array pointed to by <i>dest</i> are filled with L'\0' characters. If the length <i>wcslen(src)</i> is greater than or equal to <i>n</i>, the string pointed to by <i>dest</i> will not be L'\0' terminated.</p>
<p>The strings may not overlap.</p>
<p>The programmer must ensure that there is room for at least <i>n</i> wide characters at <i>dest</i>.</p> <h2>RETURN VALUE</h2>
<p><b>wcpncpy</b>() returns a pointer to one past the last non-null wide character written, that is, <i>dest + wcsnlen(src, n)</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wcpncpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3), <b><a href="/docs/linux/man/3-wcsncpy/">wcsncpy</a></b>(3)</p>
